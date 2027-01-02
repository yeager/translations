#!/usr/bin/env python3
"""Send one reviewed DDTP batch, safely alongside the review worker.

Usage: python3 ddtp_send_parallel.py batch.json --dry-run
       python3 ddtp_send_parallel.py batch.json
Reads the password interactively; writes only a separate progress journal.
"""

import argparse
import getpass
import hashlib
import html
import json
import os
import re
import sys
import urllib.request
import urllib.parse
import time
from pathlib import Path

from ddtp_write_gate import paced_write, paced_submit_review

sys.path.insert(0, str(Path(__file__).parent / "ddtp-translate-kallkod" / "src"))
import ddtp_translate.ddtss_client as dc


def digest(short, long):
    return hashlib.sha256((short + "\n" + long).encode("utf-8")).hexdigest()


def source_form_matches(actual, expected):
    """Allow DDTSS edit forms to trim outer whitespace and normalize line endings."""
    return actual.replace("\r\n", "\n").strip() == expected.replace("\r\n", "\n").strip()


def normalized(text):
    return "\n".join(line.strip() for line in text.replace("\r\n", "\n").strip().splitlines())


def form_text_matches(encoded_form_text, source_text):
    """Compare escaped text from a form with plain source without dropping URLs."""
    return " ".join(html.unescape(encoded_form_text).split()) == " ".join(source_text.split())


def validate(entry):
    required = ("package", "original_short", "original_long", "source_sha256",
                "candidate_short", "candidate_long")
    missing = [key for key in required if not entry.get(key)]
    if missing:
        raise ValueError(f"{entry.get('package', '?')}: missing {', '.join(missing)}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9+.-]*", entry["package"]):
        raise ValueError("Invalid package name")
    if not entry.get("language_checked"):
        raise ValueError(f"{entry['package']}: local language review missing")
    if digest(entry["original_short"], entry["original_long"]) != entry["source_sha256"]:
        raise ValueError(f"{entry['package']}: source hash mismatches batch")
    from ddtp_surface_language import untranslated_parts, technical_false_friends
    if technical_false_friends(entry):
        raise ValueError(f"{entry['package']}: technical terminology requires review")
    if untranslated_parts(entry):
        raise ValueError(f"{entry['package']}: untranslated prose requires review")
    from ddtp_structure_gate import architecture_issues
    if architecture_issues(entry["original_short"] + "\n" + entry["original_long"],
                           entry["candidate_short"] + "\n" + entry["candidate_long"]):
        raise ValueError(f"{entry['package']}: architecture identifiers require review")
    if len(entry["candidate_short"]) > 80 or "\n" in entry["candidate_short"]:
        raise ValueError(f"{entry['package']}: invalid short description")
    for line in entry["candidate_long"].splitlines():
        if len(line) > 80:
            # A source URL must remain intact. Allow only an unchanged URL
            # occupying its own line, never overlong prose.
            url = line.strip()
            if not (re.fullmatch(r"https?://[^\s]+", url)
                    and url in entry["original_long"].split()):
                raise ValueError(f"{entry['package']}: overlong text line")
    separator = r"\n[ \t]*\.[ \t]*\n"
    if len(re.split(separator, entry["candidate_long"])) != len(re.split(separator, entry["original_long"])):
        raise ValueError(f"{entry['package']}: paragraph structure differs")


def journal_path(batch):
    return batch.with_name(batch.stem + ".submit-progress.jsonl")


def load_done(journal):
    done = set()
    if journal.exists():
        for line in journal.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                if record["status"] == "saved":
                    done.add((record["package"], record["source_sha256"]))
    return done


def append(journal, record):
    with journal.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def current_source(client, package):
    page = client.get_review_page(package)
    return page, digest(page["short_orig"], page["long_orig"])


class DescriptionUnavailable(RuntimeError):
    """The DDTP package index currently has no description ID."""

    
def verify_description(entry, delay=0, with_publication=False):
    package = entry["package"]
    if delay:
        time.sleep(delay)
    query = urllib.parse.urlencode({"package": package})
    with urllib.request.urlopen(f"https://ddtp.debian.org/ddt.cgi?{query}", timeout=30) as r:
        listing = r.read().decode("utf-8", "replace")
    ids = list(dict.fromkeys(re.findall(r'ddt\.cgi\?desc_id=(\d+)', listing)))
    if not ids:
        raise DescriptionUnavailable(f"{package}: DDTP package page has no description ID; no active Forky description matches source and ID")
    if entry.get("description_id"):
        ids = [str(entry["description_id"])] if str(entry["description_id"]) in ids else []
    for desc_id in ids:
        if delay:
            time.sleep(delay)
        with urllib.request.urlopen(f"https://ddtp.debian.org/ddt.cgi?desc_id={desc_id}", timeout=30) as r:
            body = r.read().decode("utf-8", "replace")
        if "This Description was in forky" not in body and "This Description is in forky" not in body:
            continue
        pre = re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>', body, re.S)
        if not pre:
            continue
        short = html.unescape(re.sub(r'<[^>]+>', '', pre.group(1)))
        long = html.unescape(re.sub(r'<[^>]+>', '', pre.group(2)))
        if normalized(short) == normalized(entry["original_short"]) and normalized(long) == normalized(entry["original_long"]):
            published=bool(re.search(r'This Description is translated to\s*<a[^>]*>sv</a>',body))
            return (int(desc_id),published) if with_publication else int(desc_id)
    raise RuntimeError(f"{package}: no active Forky description matches source and ID")


def get_review_or_none(client, package):
    try:
        return client.get_review_page(package)
    except dc.DDTSSNotFoundError:
        return None
    except dc.DDTSSError as exc:
        if "no longer available for review" in str(exc).lower():
            return None
        raise


def published_in_swedish(desc_id):
    with urllib.request.urlopen(f"https://ddtp.debian.org/ddt.cgi?desc_id={desc_id}", timeout=30) as r:
        body = r.read().decode("utf-8", "replace")
    return bool(re.search(r'This Description is translated to\s*<a[^>]*>sv</a>', body))


class FetchConflict(RuntimeError):
    """DDTSS refused the fetch before any translation POST was attempted."""

class FetchUnavailable(RuntimeError):
    """A transient fetch failure before any translation POST was attempted."""

class FetchPending(RuntimeError):
    """The server is still fetching this package. No translation POST was sent."""

def wait_for_translation_form(client, url, status, body):
    """Observe an existing asynchronous fetch without issuing another fetch."""
    def pending(text):
        # A fetching page may omit the optional "please wait" suffix.
        # A real translation form takes precedence over text in its contents.
        return ('fetching package' in text.lower()
                and not ('name="short"' in text and 'name="long"' in text))
    for _ in range(3):
        if not pending(body):
            return status, body
        time.sleep(8)
        status, body = client._request(url)
    if pending(body):
        raise FetchPending('Translation form still fetching; defer this package')
    return status, body


def submit_new(client, entry, desc_id):
    from ddtp_outbound_hold_gate import require_unheld
    require_unheld(entry)
    from ddtp_content_scope import requires_scope_review
    if requires_scope_review(entry.get("original_short"), entry.get("original_long")):
        raise ValueError("Description requires scope review")
    package = entry["package"]
    base = "https://ddtp.debian.org/ddtss/index.cgi/sv"
    form_url=f"{base}/translate/{package}"
    status, body = client._request(form_url)
    if status in (502, 503, 504):
        raise FetchUnavailable(f"{package}: fetch HTTP {status}")
    if status not in (200, 404):
        raise RuntimeError(f"{package}: translation form HTTP {status}")
    if 'name="short"' not in body or 'name="long"' not in body:
        status, body = paced_write(client._request, f"{base}/fetch?package={desc_id}")
        if status in (502, 503, 504):
            raise FetchUnavailable(f"{package}: fetch HTTP {status}")
        if "all descriptions" in body.lower() and "already fetched by others" in body.lower():
            raise FetchConflict(f"{package}: description already fetched by others")
        client._check_error(body)
        if status != 200:
            raise RuntimeError(f"{package}: fetch HTTP {status}")
        status, body = client._request(form_url)
        status, body = wait_for_translation_form(client, form_url, status, body)
    client._check_error(body)
    if status != 200 or 'name="short"' not in body or 'name="long"' not in body:
        raise RuntimeError(f"{package}: translation form unavailable")
    form_id = re.search(r'<li><tt># Description-id:\s*(\d+)</tt></li>', body)
    short_en = re.search(r'<h5>Short description</h5>.*?Untranslated:.*?<tt>(.*?)</tt>', body, re.S)
    long_en = re.search(r'<pre\s+id="ddtss-english-long"[^>]*>(.*?)</pre>', body, re.S)
    if not form_id or int(form_id.group(1)) != desc_id:
        raise RuntimeError(f"{package}: translation form ID differs from {desc_id}")
    if (not short_en or not long_en
            or not form_text_matches(short_en.group(1), entry["original_short"])
            or not form_text_matches(long_en.group(1), entry["original_long"])):
        raise RuntimeError(f"{package}: English text on translation form differs")
    data = {"short": entry["candidate_short"], "long": entry["candidate_long"],
            "comment": "", "submit": "Submit", "_charset_": "UTF-8"}
    require_unheld(entry)
    status, body = paced_write(client._request, f"{base}/translate/{package}", data=data, multipart=True)
    client._check_error(body)
    if status != 200:
        raise RuntimeError(f"{package}: submit HTTP {status}")


def require_five_tool_gate(entry, source_hint=None):
    """Require a current five-tool QA manifest for every ready batch."""
    root = Path(__file__).parent
    hinted = Path(source_hint).name if source_hint else None
    hint_match = re.fullmatch(r"DDTP-batch-(\d+)-ready\.json", hinted or "")
    strict = bool(hint_match and int(hint_match.group(1)) >= 7)
    candidates = [root / hinted] if strict else sorted(root.glob("DDTP-batch-*-ready.json"))
    for batch in candidates:
        match = re.fullmatch(r"DDTP-batch-(\d+)-ready\.json", batch.name)
        if not match or int(match.group(1)) < 7:
            continue
        if not batch.exists():
            raise ValueError(f"{entry['package']}: required ready batch missing")
        raw = batch.read_bytes()
        items = json.loads(raw)
        matched_item = next((item for item in items
                             if item.get("package") == entry["package"]
                             and item.get("description_id") == entry.get("description_id")
                             and item.get("source_sha256") == entry.get("source_sha256")), None)
        if matched_item is None:
            continue
        if (matched_item.get("third_pass_checked") is False
                or matched_item.get("fourth_pass_checked") is False):
            raise ValueError(f"{entry['package']}: a review pass was invalidated by revision")
        manifest_path = batch.with_name(batch.stem + "-alla-granskningar.json")
        if not manifest_path.exists():
            raise ValueError(f"{entry['package']}: five-tool report missing")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        candidate_sha = hashlib.sha256((entry["candidate_short"] + "\n" +
                                        entry["candidate_long"]).encode()).hexdigest()
        row = next((row for row in manifest.get("rows", [])
                    if row["package"] == entry["package"] and
                    row["description_id"] == entry.get("description_id")), None)
        if (manifest.get("batch_sha256") != hashlib.sha256(raw).hexdigest()
                or not row or row.get("candidate_sha256") != candidate_sha
                or row.get("source_sha256") != entry.get("source_sha256")
                or not row.get("all_five_reports_current") or row.get("lint_errors")):
            raise ValueError(f"{entry['package']}: five-tool report is stale or has errors")
        return
    if strict:
        raise ValueError(f"{entry['package']}: no matching entry in required ready batch")


def process_entry(client, entry, source_hint=None):
    from ddtp_outbound_hold_gate import require_unheld
    require_unheld(entry)
    from ddtp_content_scope import requires_scope_review
    if requires_scope_review(entry.get('original_short'),entry.get('original_long')):
        raise ValueError('Description requires scope review')
    validate(entry)
    require_five_tool_gate(entry, source_hint)
    from ddtp_review_gate import review_allowed
    if not review_allowed(entry, "malin", Path(source_hint).name if source_hint else None):
        raise ValueError(f"{entry['package']}: current separate language pass missing")
    if not entry.get("description_id") or not re.fullmatch(r"[0-9a-f]{32}", entry.get("description_md5", "")):
        raise ValueError(f"{entry['package']}: verified description ID or MD5 missing")
    if not entry.get("second_pass_checked") or not entry.get("live_source_checked"):
        raise ValueError(f"{entry['package']}: separate review or live source check missing")
    package = entry["package"]
    desc_id = verify_description(entry)
    pending = {item["package"] for item in client.get_package_statuses()["pending_review"]}
    page = get_review_or_none(client, package) if package in pending else None
    if page:
        source_hash = digest(page["short_orig"], page["long_orig"])
        if source_hash != entry["source_sha256"]:
            return {"package": package, "description_id": desc_id, "status": "skipped_source_changed"}
        same = (normalized(page["short_trans"]) == normalized(entry["candidate_short"])
                and normalized(page["long_trans"]) == normalized(entry["candidate_long"]))
        if page["owner"] != "yeager":
            return {"package": package, "description_id": desc_id, "status": "skipped_other_owner"}
        if not same:
            require_unheld(entry)
            paced_submit_review(client, package, "changes",
                        short=entry["candidate_short"], long=entry["candidate_long"])
    else:
        if published_in_swedish(desc_id):
            return {"package": package, "description_id": desc_id, "status": "skipped_published"}
        submit_new(client, entry, desc_id)
        source_hash = entry["source_sha256"]
    saved = client.get_review_page(package)
    if (saved["owner"] != "yeager"
            or digest(saved["short_orig"], saved["long_orig"]) != source_hash
            or normalized(saved["short_trans"]) != normalized(entry["candidate_short"])
            or normalized(saved["long_trans"]) != normalized(entry["candidate_long"])):
        raise RuntimeError(f"{package}: saved text differs")
    return {"package": package, "description_id": desc_id,
            "source_sha256": source_hash, "status": "saved"}


def dashboard_post(base, path, payload):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(base.rstrip("/") + path, data=body,
                                     headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def journal_dashboard_save(entry, result, batch_hint=None):
    """Record a verified DDTSS save where the review worker expects it."""
    root = Path(__file__).parent
    candidates = ([batch_hint] if batch_hint else
                  sorted(root.glob("DDTP-batch-*-ready.json")))
    matches = []
    for batch in candidates:
        if not batch or not batch.exists():
            continue
        items = json.loads(batch.read_text(encoding="utf-8"))
        if any(item.get("package") == entry["package"]
               and item.get("source_sha256") == entry.get("source_sha256")
               and item.get("description_id") == result.get("description_id")
               for item in items):
            matches.append(batch)
    if not matches:
        raise RuntimeError(f"{entry['package']}: no matching ready batch for submit journal")
    for batch in matches:
        journal = journal_path(batch)
        if (entry["package"], entry["source_sha256"]) not in load_done(journal):
            append(journal, result)


def run_dashboard(client, base, limit, batch_hint=None):
    for _ in range(limit):
        claimed = dashboard_post(base, "/api/jobs/claim",
                                 {"stage": "submit", "worker": "yeager", "lease_seconds": 900})
        job = claimed.get("job")
        if not job:
            print("No queued submit jobs", flush=True)
            return
        entry = job["payload"]
        try:
            result = process_entry(client, entry, job.get("source") or batch_hint)
            if result["status"] == "saved":
                journal_dashboard_save(entry, result, batch_hint)
            state = ("done" if result["status"] in {"saved", "skipped_published"}
                     else "needs_check")
        except (ValueError, RuntimeError, dc.DDTSSError) as exc:
            state = "needs_check"
            result = {"package": job["package"], "error": str(exc)}
        except Exception as exc:
            state = "failed"
            result = {"package": job["package"], "error": f"{type(exc).__name__}: {exc}"}
        dashboard_post(base, f"/api/jobs/{job['id']}/complete",
                       {"lease_token": job["lease_token"], "state": state, "result": result})
        print(f"{job['package']}: {state} {result}", flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path, nargs="?")
    parser.add_argument("--dashboard-url", help="claim queued submit jobs from local dashboard")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=500)
    args = parser.parse_args(argv)
    if not 1 <= args.limit <= 500:
        parser.error("limit must be 1..500")
    if not args.batch and not args.dashboard_url:
        parser.error("provide batch or --dashboard-url")
    entries = []
    if args.batch:
        entries = json.loads(args.batch.read_text(encoding="utf-8"))
        if not isinstance(entries, list) or len(entries) > 500:
            parser.error("batch must be a list of at most 500 entries")
        for entry in entries:
            validate(entry)
    if args.dry_run:
        if args.dashboard_url:
            parser.error("dashboard mode claims jobs; dry-run requires a batch")
        print(f"Validated {len(entries)} entries; no DDTSS write")
        return
    dc._XDG = Path.home() / ".config" / "ddtp-translate" / "accounts" / "yeager"
    client = dc.DDTSSClient("sv")
    if not client.is_logged_in("yeager"):
        password = getpass.getpass("DDTSS password for yeager: ")
        paced_write(client.login, "yeager", password)
        del password
    if args.dashboard_url:
        run_dashboard(client, args.dashboard_url, args.limit, args.batch)
        return
    journal = journal_path(args.batch)
    done = load_done(journal)
    count = 0
    for entry in entries:
        if count >= args.limit:
            break
        key = (entry["package"], entry["source_sha256"])
        if key in done:
            continue
        result = process_entry(client, entry, args.batch)
        append(journal, result)
        if result["status"] != "saved":
            continue
        count += 1
        print(f"saved {count}: {entry['package']}", flush=True)


if __name__ == "__main__":
    main()
