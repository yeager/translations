"""Generate review leads; these checks do not establish semantic accuracy."""
import collections
import hashlib
import json
import re
from pathlib import Path

import polib

source = polib.pofile("website-posts-en.po")
target = polib.pofile("website-posts-sv.po")
assert len(source) == len(target)
issues = collections.defaultdict(list)
neg_en = re.compile(r"\b(not|never|cannot|can.t|doesn.t|don.t|isn.t|won.t)\b", re.I)
neg_sv = re.compile(r"\b(inte|ej|aldrig|utan|ingen|inget|inga|varken|saknas|omöjlig\w*|neka\w*)\b", re.I)
duplicates = collections.defaultdict(list)
for i, (a, b) in enumerate(zip(source, target)):
    assert a.msgid == b.msgid and a.msgctxt == b.msgctxt
    if not b.msgstr:
        issues["untranslated"].append(i)
        continue
    if len(a.msgid) > 150:
        ratio = len(b.msgstr) / len(a.msgid)
        if ratio < .65 or ratio > 1.55:
            issues["length_outliers"].append(i)
    if len(a.msgid) > 80 and neg_en.search(a.msgid) and not neg_sv.search(b.msgstr):
        issues["possible_negation_change"].append(i)
    if len(b.msgstr) > 60:
        duplicates[b.msgstr].append(i)
for ids in duplicates.values():
    if len(ids) > 1 and len({source[i].msgid for i in ids}) > 1:
        issues["same_target_different_source"].append(ids)
lint = json.loads(Path("website-posts-sv-lint.json").read_text())
report = {
    "source_sha256": hashlib.sha256(Path("website-posts-en.po").read_bytes()).hexdigest(),
    "target_sha256": hashlib.sha256(Path("website-posts-sv.po").read_bytes()).hexdigest(),
    "total": len(target),
    "translated": len(target.translated_entries()),
    "lint_errors": lint["errors"],
    "lint_warnings": lint["warnings"],
    "lint_issue_counts": dict(collections.Counter(
        x["severity"] + ":" + x["rule"] for x in lint["issues"]
    )),
    "review_leads": dict(issues),
    "limitations": [
        "Heuristics can miss semantic errors and flag correct translations.",
        "Targeted language review was performed; full independent review is unverified.",
        "Weblate publication was not verified. The latest public API check returned HTTP 429."
    ]
}
Path("website-posts-sv-review-audit.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n"
)
print({k: len(v) for k, v in issues.items()})
