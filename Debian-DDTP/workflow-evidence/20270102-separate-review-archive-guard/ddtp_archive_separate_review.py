#!/usr/bin/env python3
"""Archive a bound local DDTP review and its tool evidence."""
import argparse
import fcntl
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

from ddtp_publish_reviewed_batches import REPO, git, run, push, sync_archive


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_findings(batch_rows, review, qa, comparison):
    from ddtp_queue_correct_worker import sha, candidate_sha
    expected = {(r["package"], sha(r["original_short"], r["original_long"]), candidate_sha(r))
                for r in batch_rows}
    def identities(rows):
        return {(r.get("package"), r.get("source_sha256"), r.get("candidate_sha256")) for r in rows}
    findings = review.get("rows", [])
    checks = qa.get("rows", [])
    compared = comparison.get("rows", [])
    if (review.get("reviewer") != "separate-agent-malin-role"
            or len(expected) != len(batch_rows)
            or any(len(rows) != len(expected) or identities(rows) != expected
                   for rows in (findings, checks, compared))
            or any(r.get("verdict") != "equivalent" or not r.get("note") for r in findings)
            or any(not r.get("all_five_reports_current") or r.get("lint_errors")
                   or r.get("lint_warnings") for r in checks)
            or any(r.get("finding") != "semantically_equivalent" or not r.get("note")
                   for r in compared)):
        raise ValueError("Incomplete separate review")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    batch, review = args.batch.resolve(), args.review.resolve()
    stem = batch.with_suffix("")
    qa = Path(str(stem) + "-alla-granskningar.json")
    comparison = Path(str(stem) + "-comparison.json")
    r, c, q = (json.loads(p.read_text()) for p in (review, comparison, qa))
    if (r.get("batch_sha256") != digest(batch) or r.get("qa_sha256") != digest(qa)
            or c.get("batch_sha256") != digest(batch) or c.get("qa_sha256") != digest(qa)
            or q.get("batch_sha256") != digest(batch) or not c.get("signed_source_verified")
            or not r.get("signed_source_verified")):
        raise ValueError("Stale review evidence")
    validate_findings(json.loads(batch.read_text()), r, q, c)
    files = [batch, qa, comparison, review]
    for suffix in ("-notes-malin.json", "-l10n-lint.json", "-terminologi.jsonl",
                   "-terminologi.sources.json", ".sprakcheck.jsonl"):
        files.append(Path(str(stem) + suffix))
    if not all(p.is_file() for p in files):
        raise FileNotFoundError("Incomplete QA artifacts")
    rel = Path("Debian-DDTP/local-comparisons") / batch.stem
    with (REPO / ".ddtp-archive-publisher.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sync_archive()
        dest = REPO / rel
        if dest.exists():
            saved = git("show", "origin/main:" + (rel / review.name).as_posix(), check=False)
            if saved.returncode == 0 and saved.stdout.encode() == review.read_bytes():
                print("Already archived", batch.name)
                return
            raise FileExistsError(dest)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "evidence"
            out.mkdir()
            for path in files:
                shutil.copy2(path, out / path.name)
            (out / "README.md").write_text(
                "# Local DDTP review\n\nFive-tool QA and separate local comparison. "
                "Live approval and publication remain unverified.\n")
            (out / "SHA256SUMS").write_text("".join(
                digest(p) + "  " + p.name + "\n" for p in sorted(out.iterdir())))
            run("gitleaks", "dir", out, "--no-banner", "--redact")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(out, dest)
        git("add", "--sparse", rel.as_posix())
        git("commit", "-m", "Archive DDTP independent review evidence for " + batch.stem)
        push()
        print(git("rev-parse", "--short", "HEAD").stdout.strip())


if __name__ == "__main__":
    main()
