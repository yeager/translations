#!/usr/bin/env python3
"""Run yeager/l10n-lint on EN/SV DDTP batch text without approving anything."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent
LINTER = ROOT / "l10n-lint-kallkod" / "l10n_lint.py"


def paragraphs(text):
    return re.split(r"\n[ \t]*\.[ \t]*\n", text)


def po_line(text):
    return json.dumps(text, ensure_ascii=False)


def semantic_text(text):
    # DDTP wraps English and Swedish independently and prefixes long lines with
    # one space. Those layout differences are not translation errors.
    return " ".join(text.split())


def build_catalog(batch):
    lines = ["msgid \"\"", "msgstr \"\"",
             '"Content-Type: text/plain; charset=UTF-8\\n"',
             '"Language: sv\\n"', ""]
    line_map = {}
    structural = []
    for entry in batch:
        name = entry["package"]
        pairs = [("short", entry["original_short"], entry["candidate_short"])]
        originals = paragraphs(entry["original_long"])
        translations = paragraphs(entry["candidate_long"])
        if len(originals) != len(translations):
            structural.append({"package": name, "rule": "ddtp-paragraph-count",
                               "severity": "error", "source_count": len(originals),
                               "target_count": len(translations)})
            pairs.append(("long", entry["original_long"], entry["candidate_long"]))
        else:
            pairs.extend((f"paragraph-{index}", source, target)
                         for index, (source, target) in enumerate(zip(originals, translations), 1))
        for field, source, target in pairs:
            start = len(lines) + 1
            lines.extend([f"msgctxt {po_line(name + ':' + field)}",
                          f"msgid {po_line(semantic_text(source))}",
                          f"msgstr {po_line(semantic_text(target))}", ""])
            for number in range(start, start + 3):
                line_map[number] = {"package": name, "field": field}
    return "\n".join(lines) + "\n", line_map, structural


def lint_chunk(entries):
    catalog, line_map, structural = build_catalog(entries)
    # /tmp may be a quota-limited RAM filesystem on the workstation.
    scratch = ROOT / ".ddtp-lint-tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ddtp-l10n-lint-", dir=scratch) as temp:
        po = Path(temp) / "sv.po"
        po.write_text(catalog, encoding="utf-8")
        process = subprocess.run([sys.executable, str(LINTER), "--language", "sv",
                                  "--format", "json", str(po)], cwd=temp,
                                 capture_output=True, text=True, timeout=300)
    if process.returncode not in (0, 1, 2):
        raise RuntimeError(f"l10n-lint failed: {process.stderr.strip()}")
    try:
        findings = json.loads(process.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"l10n-lint did not return JSON: {process.stderr.strip()}") from exc
    issues = []
    for issue in findings.get("issues", []):
        mapped = line_map.get(issue.get("line"), {})
        issues.append({**issue, **mapped})
    return findings, issues + structural, len(structural)


def lint(path):
    batch_bytes = path.read_bytes()
    entries = json.loads(batch_bytes)
    if not isinstance(entries, list):
        raise ValueError("batch must be a JSON list")
    # Keep temporary catalogs and linter memory bounded for archive-sized batches.
    # Each finding is mapped while its chunk's line numbers are still valid.
    issues = []
    checked = errors = warnings = 0
    for offset in range(0, len(entries), 500):
        findings, chunk_issues, structural_count = lint_chunk(entries[offset:offset+500])
        issues.extend(chunk_issues)
        checked += findings.get("entries_checked", 0)
        errors += findings.get("errors", 0) + structural_count
        warnings += findings.get("warnings", 0)
    revision = subprocess.check_output(["git", "-C", str(LINTER.parent),
                                        "rev-parse", "HEAD"], text=True).strip()
    version = subprocess.check_output([sys.executable, str(LINTER), "--version"],
                                      text=True).strip()
    return {"batch": path.name, "batch_sha256": hashlib.sha256(batch_bytes).hexdigest(),
            "linter_repo": "https://github.com/yeager/l10n-lint",
            "linter_revision": revision, "linter_version": version, "entries": len(entries),
            "catalog_entries": checked,
            "errors": errors,
            "warnings": warnings,
            "issues": issues,
            "note": "Diagnostic report only; no translation is approved automatically."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batches", nargs="+", type=Path)
    args = parser.parse_args()
    for path in args.batches:
        report = lint(path)
        output = path.with_name(path.stem + "-l10n-lint.json")
        # Readers must never see a partially written report.
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent,
                                         prefix=".ddtp-lint-report-", delete=False) as stream:
            temporary = Path(stream.name)
            try:
                json.dump(report, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            except BaseException:
                temporary.unlink(missing_ok=True)
                raise
        os.replace(temporary, output)
        print(f"{path.name}: {report['errors']} errors, {report['warnings']} warnings -> {output.name}")


if __name__ == "__main__":
    main()
