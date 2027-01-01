#!/usr/bin/env python3
"""Read-only verification of exact Swedish DDTP descriptions after review."""

import argparse
import hashlib
import html
import json
import socket
from urllib.error import URLError


def temporary_dns_failure(exc):
    return (isinstance(exc, URLError) and isinstance(exc.reason, socket.gaierror)
            and exc.reason.errno == socket.EAI_AGAIN)
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def normalized_lines(text):
    # DDTP may reflow lines without changing the translated paragraphs.
    text=html.unescape(text).replace("\r\n","\n").strip()
    return [' '.join(part.split()) for part in re.split(r"\n[ \t]*\.[ \t]*\n",text)]


def candidate_hash(entry):
    return hashlib.sha256((entry["candidate_short"] + "\n" +
                           entry["candidate_long"]).encode()).hexdigest()

def difference_kind(short,long,expected_short,expected_long):
    """Describe differences without weakening exact-publication verification."""
    if short is None or long is None:
        return 'no_public_swedish'
    same_long=normalized_lines(long)==normalized_lines(expected_long)
    if short==expected_short:
        return 'match' if same_long else 'long_differs'
    if same_long and short[:1].casefold()==expected_short[:1].casefold() and short[1:]==expected_short[1:]:
        return 'initial_case_only'
    return 'short_differs' if same_long else 'short_and_long_differ'


def archive_saved_keys(journal):
    """Only exact, read-back-confirmed archive submissions count as saved."""
    keys = set()
    if not journal.exists():
        return keys
    for line in journal.read_text(encoding="utf-8").splitlines():
        try:
            row = json.loads(line)
            if (row.get("status") == "saved_verified" and row.get("package")
                    and row.get("description_id") and row.get("source_sha256")
                    and row.get("candidate_sha256")):
                keys.add((row["package"], str(row["description_id"]),
                          row["source_sha256"], row["candidate_sha256"]))
        except (ValueError, TypeError):
            continue
    return keys


def recent_checks(journal):
    """Return the latest check for each exact candidate revision."""
    checks = {}
    if journal.exists():
        for line in journal.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
                if row.get("candidate_sha256"):
                    checks[(row["package"], row.get("description_id"),
                            row["candidate_sha256"])] = row
            except (ValueError, KeyError):
                continue
    return checks


def check_due(previous, now):
    if not previous:
        return True
    if previous.get("status") == "verified":
        return False
    try:
        timestamp = datetime.fromisoformat(previous["timestamp_utc"]).timestamp()
    except (ValueError, KeyError, TypeError):
        return True
    delay = 900 if previous.get("status") == "error" else 3600
    return now - timestamp >= delay


def public_description(package, description_id):
    url = f"https://ddtp.debian.org/ddt.cgi?desc_id={int(description_id)}&language=sv"
    request = urllib.request.Request(url, headers={"User-Agent": "ddtp-sv-verifier/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        body = response.read().decode("utf-8", errors="replace")
    title = re.search(r"<TITLE>(.*?)</TITLE>", body, re.I | re.S)
    if not title or not re.search(
        rf"package:\s*{re.escape(package)}\s*-\s*desc_id:\s*{int(description_id)}\s*-\s*language:\s*sv",
        html.unescape(title.group(1)), re.I):
        raise ValueError("public page has different package, ID, or language")
    match = re.search(r"The sv-translation:\s*<br\s*/?>\s*<pre[^>]*>\s*Description-sv:[ \t]*([^\r\n<]+)\r?\n(.*?)</pre>",
                      body, re.I | re.S)
    if not match:
        return url, None, None
    return url, html.unescape(match.group(1)).strip(), html.unescape(match.group(2))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("batch", type=Path, nargs="?", default=Path(__file__).parent / "DDTP-batch-007-ready.json")
    ap.add_argument("--output", type=Path)
    ap.add_argument("--interval", type=float, default=1.0)
    ap.add_argument("--submitted-only", action="store_true")
    ap.add_argument("--unverified-only", action="store_true",
                    help="Skip verified revisions and defer recent retries")
    args = ap.parse_args()
    if args.interval < 0.5: ap.error("minimum read spacing is 0.5 s")
    entries = json.loads(args.batch.read_text(encoding="utf-8"))
    journal = args.output or args.batch.with_name(args.batch.stem + ".public-verification.jsonl")
    submit_path = args.batch.with_name(args.batch.stem + ".submit-progress.jsonl")
    submitted = set()
    if submit_path.exists():
        for line in submit_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                if row.get("status") == "saved":
                    submitted.add((row.get("package"), row.get("source_sha256")))
    archive_keys = (archive_saved_keys(args.batch.parent / "DDTP-archive-yeager-submissions.jsonl")
                    if args.batch.name.startswith("DDTP-archive-yeager-reviewed-") else set())

    def is_submitted(entry):
        return (entry.get("submitted", False)
                or (entry["package"], entry.get("source_sha256")) in submitted
                or (entry["package"], str(entry.get("description_id")),
                    entry.get("source_sha256"), candidate_hash(entry)) in archive_keys)

    review_counts = {}
    for account in ("malin", "axel", "alma"):
        path = args.batch.with_name(args.batch.stem + f".{account}.reviews.json")
        review_counts[account] = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    checks = recent_checks(journal) if args.unverified_only else {}
    selected = []
    for entry in entries:
        key = (entry["package"], entry.get("description_id"), candidate_hash(entry))
        if args.submitted_only and not is_submitted(entry):
            continue
        if args.unverified_only and not check_due(checks.get(key), time.time()):
            continue
        selected.append(entry)
    with journal.open("a", encoding="utf-8") as out:
        for index, entry in enumerate(selected):
            name, desc_id = entry["package"], entry.get("description_id")
            record = {"timestamp_utc": datetime.now(timezone.utc).isoformat(),
                      "package": name, "description_id": desc_id,
                      "source_sha256": entry.get("source_sha256"),
                      "candidate_sha256": candidate_hash(entry),
                      "submitted": is_submitted(entry),
                      "review_journals": [a for a, data in review_counts.items() if name in data]}
            transient_dns = False
            try:
                if not desc_id: raise ValueError("missing description ID")
                url, short, long = public_description(name, desc_id)
                record["url"] = url
                if short is None:
                    record["status"] = "pending"
                    record["reason"] = "public page has no Swedish description"
                elif difference_kind(short,long,entry["candidate_short"],entry["candidate_long"])!='match':
                    record["status"] = "mismatch"
                    record["reason"] = "public text differs from submitted revision"
                    record["difference_kind"]=difference_kind(short,long,entry["candidate_short"],entry["candidate_long"])
                    record["public_short"]=short
                    record["public_long"]=long
                else:
                    record["status"] = "verified"
                    record["reason"] = "exact ID, short text, and long paragraphs match"
            except Exception as exc:
                transient_dns = temporary_dns_failure(exc)
                record["status"] = "error"
                record["reason"] = type(exc).__name__ + ": " + str(exc)[:180]
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            out.flush()
            print(f"{name}: {record['status']}", flush=True)
            if transient_dns:
                print("Temporary DNS failure; deferring remaining checks to the next run.",
                      flush=True)
                break
            if index + 1 < len(selected): time.sleep(args.interval)


if __name__ == "__main__": main()
