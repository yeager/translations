#!/usr/bin/env python3
"""Ingest and archive newly staged, independently reviewed local DDTP batches."""
import fcntl
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from ddtp_publish_reviewed_batches import REPO, git

ROOT = Path(__file__).resolve().parent
STATE = ROOT / ".ddtp-separate-review-processing.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def eligible_batch_name(name):
    match = re.fullmatch(r"DDTP-parent-reviewed-(\d{3,})(?:-v[2-9]\d*)?\.json", name)
    return bool(match and int(match[1]) >= 420)


def main():
    with (ROOT / ".ddtp-separate-review-processing.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        state = json.loads(STATE.read_text()) if STATE.exists() else {}
        processed = 0
        for review in sorted(ROOT.glob("malin-independent-*.json")):
            if processed >= 2:
                break
            try:
                report = json.loads(review.read_text())
                name = report.get("batch", "")
                # A corrected revision supersedes a flagged original only after
                # the replacement's bound review has been processed.
                original = re.fullmatch(r"malin-independent-(\d{3,})\.json", review.name)
                if original and any(
                    key.startswith("malin-independent-" + original[1] + "-v")
                    for key in state
                ):
                    continue
                # Earlier batches were handled before this worker was installed.
                if not eligible_batch_name(name):
                    continue
                identity = digest(review)
                if state.get(review.name) == identity:
                    continue
                batch = ROOT / name
                subprocess.run([sys.executable, ROOT / "ddtp_intake_separate_review.py",
                                batch, review], check=True, timeout=600)
                rel = "Debian-DDTP/local-comparisons/" + batch.stem
                archived = git("show", "origin/main:" + rel + "/" + review.name, check=False)
                if archived.returncode or hashlib.sha256(archived.stdout.encode()).hexdigest() != identity:
                    subprocess.run([sys.executable, ROOT / "ddtp_archive_separate_review.py",
                                    batch, review], check=True, timeout=900)
                state[review.name] = identity
                temporary = STATE.with_suffix(".tmp")
                temporary.write_text(json.dumps(state, indent=2) + "\n")
                temporary.replace(STATE)
                processed += 1
                print("Processed", name, flush=True)
            except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
                print("Held", review.name, str(error)[:300], flush=True)


if __name__ == "__main__":
    main()
