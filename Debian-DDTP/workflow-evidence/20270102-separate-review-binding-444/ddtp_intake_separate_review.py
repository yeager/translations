#!/usr/bin/env python3
"""Bind an existing separate local review to QA and enqueue eligible revisions."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    batch, review = args.batch.resolve(), args.review.resolve()
    qa = batch.with_name(batch.stem + "-alla-granskningar.json")
    report = json.loads(review.read_text())
    if (report.get("batch_sha256") != digest(batch)
            or report.get("qa_sha256") != digest(qa)
            or not report.get("signed_source_verified")
            or report.get("reviewer") != "separate-agent-malin-role"):
        raise ValueError("Review does not match the batch and QA")
    rows = json.loads(batch.read_text())
    findings = report["rows"]
    from ddtp_queue_correct_worker import candidate_sha, sha
    expected = {(r["package"], sha(r["original_short"], r["original_long"]),
                 candidate_sha(r)) for r in rows}
    actual = {(r["package"], r.get("source_sha256"), r.get("candidate_sha256"))
              for r in findings}
    if (len(findings) != len(rows)
            or actual != expected
            or len({r["package"] for r in findings}) != len(rows)
            or any(r.get("verdict") != "equivalent" or not r.get("note")
                   for r in findings)):
        raise ValueError("Incomplete separate review")
    notes = batch.with_name(batch.stem + "-notes-malin.json")
    comparison = batch.with_name(batch.stem + "-comparison.json")
    content = json.dumps({r["package"]: r["note"] for r in findings}, ensure_ascii=False)
    if notes.exists() and notes.read_text() != content:
        raise ValueError("Existing notes differ")
    if not notes.exists():
        notes.write_text(content)
    if not comparison.exists():
        subprocess.run([sys.executable, ROOT / "ddtp_record_local_comparison.py",
                        batch, qa, notes, comparison], check=True)
    existing = json.loads(comparison.read_text())
    if existing.get("batch_sha256") != digest(batch) or existing.get("qa_sha256") != digest(qa):
        raise ValueError("Existing comparison is stale")
    subprocess.run([sys.executable, ROOT / "ddtp_intake_corrected_081.py",
                    "--batch", batch, "--qa", qa, "--comparison", comparison,
                    "--separate-review", review], check=True)
    # Bind an exact pre-existing qa_pending row as well. Later states and
    # unrelated revisions are preserved by the helper's status guard.
    subprocess.run([sys.executable, ROOT / "ddtp_bind_separate_local_review.py",
                    batch, qa, review, comparison, "--apply"], check=True)


if __name__ == "__main__":
    main()
