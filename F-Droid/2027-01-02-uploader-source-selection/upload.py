"""Fill only empty Swedish Weblate PO entries after language activation."""
import json
import email.utils
import os
import time
from pathlib import Path
from urllib.parse import urlparse
import polib
import requests

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "state.json"
BASE = "https://hosted.weblate.org"
SLUGS = ("website-docs", "website-pages", "website-posts")
SHARED_COOLDOWN = ROOT.parent / "peach-submission-staging-20261230/cooldown.json"
TASK_POLLS = 20
FIRST_RUN = 1798798500  # 2027-01-01 11:15 CET

def key(e):
    return (e.msgctxt, e.msgid, e.msgid_plural)

def index(po):
    result = {}
    for e in po:
        if e.obsolete or not e.msgid:
            continue
        if key(e) in result:
            raise ValueError("Duplicate PO key")
        result[key(e)] = e
    return result

def value(e):
    return dict(e.msgstr_plural) if e.msgid_plural else e.msgstr

def merge(target, live):
    """Preserve existing translations and metadata. Refuse changed source keys."""
    t, l = index(target), index(live)
    if t.keys() != l.keys():
        raise ValueError("Source keys differ")
    planned, conflicts = {}, 0
    for k, dst in l.items():
        src = t[k]
        if not src.translated():
            raise ValueError("Target has untranslated or fuzzy entries")
        old, new = value(dst), value(src)
        if old == new and dst.translated():
            continue
        if (any(old.values()) if isinstance(old, dict) else bool(old)):
            conflicts += 1
            continue
        if dst.msgid_plural:
            dst.msgstr_plural = dict(src.msgstr_plural)
        else:
            dst.msgstr = src.msgstr
        dst.flags = [f for f in dst.flags if f != "fuzzy"]
        planned[k] = new
    return live, planned, conflicts

def select_target(slug, live):
    """Select a complete draft only when its source keys match the live file."""
    paths = [ROOT / (slug + ".sv.po")]
    alternate = ROOT / (slug + ".source-aligned.sv.po")
    if alternate.exists():
        paths.append(alternate)
    live_keys = index(live).keys()
    for path in paths:
        target = polib.pofile(str(path))
        if index(target).keys() == live_keys:
            return target
    raise ValueError("Source keys differ from all reviewed drafts")

def save(state):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(STATE)

def retry_delay(header):
    try:
        return max(60, float(header))
    except (ValueError, TypeError):
        try:
            return max(60, email.utils.parsedate_to_datetime(header).timestamp() - time.time())
        except (ValueError, TypeError, AttributeError):
            return 3600

def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    if state.get("status") == "verified":
        return 0
    if time.time() < max(FIRST_RUN, state.get("not_before", 0)):
        return 75
    if SHARED_COOLDOWN.exists() and time.time() < json.loads(SHARED_COOLDOWN.read_text()).get("until", 0):
        return 75
    token = Path.home() / ".config/weblate/hosted.token"
    if token.stat().st_mode & 0o077:
        raise SystemExit("Credential permissions are too broad")
    session = requests.Session()
    session.headers["Authorization"] = "Token " + token.read_text().strip()

    def request(method, url, **kwargs):
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "hosted.weblate.org" or not parsed.path.startswith("/api/"):
            raise ValueError("Unexpected API URL")
        r = session.request(method, url, timeout=90, **kwargs)
        if r.status_code == 429 or r.status_code >= 500:
            state["not_before"] = time.time() + retry_delay(r.headers.get("Retry-After"))
            if r.status_code == 429:
                previous = json.loads(SHARED_COOLDOWN.read_text()).get("until", 0) if SHARED_COOLDOWN.exists() else 0
                SHARED_COOLDOWN.parent.mkdir(parents=True, exist_ok=True)
                tmp = SHARED_COOLDOWN.with_suffix(".tmp")
                tmp.write_text(json.dumps({"until": max(previous, state["not_before"]), "basis": "Weblate HTTP 429"}) + "\n")
                tmp.replace(SHARED_COOLDOWN)
            state["status"] = "backoff"
            save(state)
            raise SystemExit(75)
        return r

    def parse(r):
        r.raise_for_status()
        return polib.pofile(r.content.decode("utf-8-sig"))

    records = state.setdefault("components", {})
    try:
        for slug in SLUGS:
            rec = records.setdefault(slug, {})
            if rec.get("status") == "verified":
                continue
            task = rec.get("task_url")
            if task:
                for _ in range(TASK_POLLS):
                    response = request("GET", task)
                    response.raise_for_status()
                    if response.json().get("completed"):
                        rec.pop("task_url", None)
                        rec["status"] = "awaiting-readback"
                        save(state)
                        break
                    time.sleep(5)
                else:
                    rec["status"] = "pending-readback"
                    save(state)
                    continue
            url = f"{BASE}/api/translations/f-droid/{slug}/sv/file/"
            response = request("GET", url)
            if response.status_code == 404:
                rec["status"] = "language-not-created"
                save(state)
                continue
            if response.status_code in (401, 403):
                rec["status"] = "permission-denied"
                save(state)
                continue
            try:
                live = parse(response)
                target = select_target(slug, live)
                merged, planned, conflicts = merge(target, live)
            except ValueError as exc:
                rec.update(status="source-or-target-mismatch", detail=str(exc))
                save(state)
                continue
            if planned:
                rec.update(status="uploading", planned=len(planned), conflicts=conflicts)
                save(state)
                result = request("POST", url, data={"method": "translate", "conflicts": "ignore"},
                                 files={"file": (slug + ".sv.po", str(merged).encode("utf-8"), "text/x-gettext-translation")})
                if result.status_code in (401, 403):
                    rec["status"] = "permission-denied"
                    save(state)
                    continue
                result.raise_for_status()
                if result.status_code == 202:
                    task = result.json().get("task_url", "")
                    parsed = urlparse(task)
                    if parsed.scheme != "https" or parsed.netloc != "hosted.weblate.org" or not parsed.path.startswith("/api/tasks/"):
                        raise ValueError("Unexpected task URL")
                    rec["task_url"] = task
                    save(state)
                    for _ in range(TASK_POLLS):
                        response = request("GET", task)
                        response.raise_for_status()
                        if response.json().get("completed"):
                            rec.pop("task_url", None)
                            save(state)
                            break
                        time.sleep(5)
                    else:
                        rec["status"] = "pending-readback"
                        save(state)
                        continue
            reread = index(parse(request("GET", url)))
            expected = index(target)
            if reread.keys() != expected.keys():
                rec["status"] = "readback-source-mismatch"
            elif any(value(reread[k]) != v or not reread[k].translated() for k, v in planned.items()):
                rec["status"] = "readback-mismatch"
            elif conflicts or any(value(reread[k]) != value(e) or not reread[k].translated()
                                  for k, e in expected.items()):
                rec.update(status="existing-translations-preserved", conflicts=conflicts)
            else:
                rec.update(status="verified", filled=len(planned))
            save(state)
    except requests.RequestException:
        state["status"] = "network-error"
        state["not_before"] = time.time() + 3600
        save(state)
        return 75
    state["status"] = "verified" if all(records.get(s, {}).get("status") == "verified" for s in SLUGS) else "pending"
    save(state)
    return 0 if state["status"] == "verified" else 75

if __name__ == "__main__":
    raise SystemExit(main())
