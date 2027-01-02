#!/usr/bin/env python3
"""Archive signed/public alternatives without treating them as our submissions."""
import fcntl
import hashlib
import json
import shutil
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from ddtp_build_debian_fallback import INDEX
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_publish_reviewed_batches import REPO, ROOT, git, run, sync_archive, push
from ddtp_queue_correct_worker import candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_signed_published_sources import signed_pairs
from ddtp_verify_public import public_description, difference_kind

TOOLS = {"svlang", "hunspell-sv", "swedish-tm", "l10n-lint", "swedish-foss-terminology"}
TARGETS = {
    "libkeyutils1": "Both versions describe key retention, filesystem use, and the wrapper library.",
    "python3-minimal": "Both versions describe the interpreter, essential modules, boot tasks and README path.",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    pairs = signed_pairs()  # Verifies the signed indexes before reading them.
    release = digest(INDEX / "InRelease")
    folder = ROOT / ".ddtp-signed-qa" / release
    records, submitted = current_submitted_index(ROOT)
    evidence = []
    for name, note in TARGETS.items():
        live = submitted[name]
        signed = pairs[live["description_md5"]]
        assert signed["package"] == name
        assert all(canon(signed[k]) == canon(live[k]) for k in ("original_short", "original_long"))
        assert candidate_sha(signed) != candidate_sha(live)
        desc = records[name]["description_id"]
        url, short, long = public_description(name, desc)
        if difference_kind(short, long, signed["candidate_short"], signed["candidate_long"]) != "match":
            raise ValueError(f"{name}: public text differs from signed text")
        found = None
        for path in sorted(folder.glob("*-alla-granskningar.json")):
            report = json.loads(path.read_text())
            batch = folder / report["batch"]
            if not batch.is_file() or digest(batch) != report["batch_sha256"]:
                continue
            row = next((r for r in report["rows"] if r["package"] == name
                        and r["source_sha256"] == signed["source_sha256"]
                        and r["candidate_sha256"] == candidate_sha(signed)), None)
            if not row or not row["all_five_reports_current"] or row["lint_errors"]:
                continue
            if not TOOLS.issubset(report["tools"]):
                raise ValueError("Incomplete tool list")
            stem = path.name.removesuffix("-alla-granskningar.json")
            files = [folder / (stem + s) for s in
                     (".sprakcheck.jsonl", "-terminologi.jsonl", "-l10n-lint.json")]
            if not all(p.is_file() for p in files):
                raise ValueError("Missing tool outputs")
            raw_rows = {}
            for f in files[:2]:
                items = [json.loads(line) for line in f.read_text().splitlines() if line.strip()]
                raw_rows[f.name] = [x for x in items if x.get("package") == name
                    and x.get("source_sha256") == signed["source_sha256"]
                    and x.get("candidate_sha256") == candidate_sha(signed)]
                if not raw_rows[f.name]:
                    raise ValueError("Missing revision-specific tool output")
            lint = json.loads(files[2].read_text())
            if lint.get("batch_sha256") != report["batch_sha256"]:
                raise ValueError("Stale lint output")
            found = dict(report=path.name, report_sha256=digest(path),
                         batch_sha256=report["batch_sha256"], tools=report["tools"],
                         linter_revision=report["linter_revision"], result=row,
                         raw_rows=raw_rows, lint_issues=[i for i in lint["issues"] if i.get("package")==name],
                         tool_file_sha256={f.name:digest(f) for f in files})
            break
        if not found:
            raise ValueError(f"{name}: no matching five-tool report")
        evidence.append(dict(package=name, description_id=desc,
            description_md5=live["description_md5"], release_sha256=release,
            submitted_source_sha256=live["source_sha256"],
            signed_source_sha256=signed["source_sha256"],
            submitted_candidate_sha256=candidate_sha(live),
            signed_candidate_sha256=candidate_sha(signed),
            original_short=signed["original_short"], original_long=signed["original_long"],
            signed_short=signed["candidate_short"], signed_long=signed["candidate_long"],
            submitted_short=live["candidate_short"], submitted_long=live["candidate_long"],
            public_url=url, public_matches_signed=True, public_matches_submitted=False,
            checked_at=datetime.now(timezone.utc).isoformat(), assessment="equivalent",
            note=note, tool_evidence=found))
        time.sleep(10)
    audit = dict(release_sha256=release, scope="Public signed alternatives; no DDTSS writes or exact submitted-candidate approvals claimed",
                 rows=evidence)
    output = ROOT / f"DDTP-signed-public-alternates-{release[:12]}.json"
    output.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    rel = Path("Debian-DDTP/signed-public-alternates") / release[:12]
    with (REPO / ".ddtp-archive-publisher.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sync_archive()
        if git("cat-file", "-e", "HEAD:" + rel.as_posix(), check=False).returncode == 0:
            print("Already archived")
            return
        with tempfile.TemporaryDirectory() as tmp:
            folder_out = Path(tmp) / "audit"
            folder_out.mkdir()
            shutil.copy2(output, folder_out / output.name)
            (folder_out / "README.md").write_text(
                "# Signed public alternatives\n\nPublic Swedish text matches the signed release, "
                "and differs from our submitted wording. The checks apply to the signed wording. "
                "No account review or exact submitted-text approval is inferred.\n")
            (folder_out / "manifest.sha256").write_text("".join(
                digest(p) + "  " + p.name + "\n" for p in sorted(folder_out.iterdir())))
            run("gitleaks", "dir", folder_out, "--no-banner", "--redact")
            (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(folder_out, REPO / rel)
        git("add", "--sparse", rel.as_posix())
        git("commit", "-m", "Archive DDTP public readbacks signed alternatives " + release[:12])
        push()
        print("Archived", len(evidence), git("rev-parse", "--short", "HEAD").stdout.strip())


if __name__ == "__main__":
    main()
