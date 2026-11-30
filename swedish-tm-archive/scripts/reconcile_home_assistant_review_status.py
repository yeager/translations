#!/usr/bin/env python3
"""Reconcile live Home Assistant exports with exact, documented review records.

An old Lokalise snapshot can make already-reviewed translations look changed
after a later review pass. This script restores review status only when a
documented record matches the live key ID, English source, and Swedish target,
and the record carries an explicit review/readback status.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = next(
    (parent for parent in Path(__file__).resolve().parents if (parent / "translations" / "Home-Assistant").is_dir()),
    ROOT.parent.parent,
)
DEFAULT_REVIEW_ROOTS = (ROOT / "Home-Assistant", WORKSPACE / "translations" / "Home-Assistant")
APPROVED_STATUSES = {
    "saved-and-read-back",
    "verified-existing",
    "reference-target-updated-and-read-back",
    "reference-updated-and-read-back-from-lokalise",
    "revalidated-prior-review",
    "revalidated-current-core-and-prior-review",
    "saved-and-read-back; shared reference target synchronized",
    "reviewed-unchanged",
    "reviewed-no-change",
    "retroactive-correction-saved-and-read-back",
    "retroactively-saved-and-read-back",
    "reconciled-exact-prior-review",
    "source-match-read-and-verified",
}


def text_value(value):
    if isinstance(value, list):
        return "\n".join(str(item) for item in value)
    return value if isinstance(value, str) else None


def record_values(row):
    source = next((row.get(name) for name in (
        "en", "source", "en_current_source_resolved", "en_current_source_raw"
    ) if row.get(name) is not None), None)
    target = next((row.get(name) for name in (
        "readback", "after", "final_sv", "sv", "proposed_sv"
    ) if row.get(name) is not None), None)
    status = row.get("status") or row.get("review_status")
    key_id = row.get("key_id", row.get("keyId"))
    return str(key_id) if key_id is not None else None, text_value(source), text_value(target), status


def collect_review_records(roots):
    indexed = {}
    seen_roots = set()
    for root in roots:
        root = root.resolve()
        if root in seen_roots or not root.exists():
            continue
        seen_roots.add(root)
        for path in root.rglob("*.json"):
            try:
                document = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            stack = [document]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    key_id, source, target, status = record_values(node)
                    if key_id and source is not None and target is not None and status in APPROVED_STATUSES:
                        record = (source, target, status, path.name)
                        if record not in indexed.setdefault(key_id, []):
                            indexed[key_id].append(record)
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
    return indexed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Live Core JSONL snapshot")
    parser.add_argument(
        "reports", nargs="*", type=Path,
        help="Additional review directories; the canonical swedish-tm and translations HA archives are always included",
    )
    args = parser.parse_args()
    indexed = collect_review_records([*DEFAULT_REVIEW_ROOTS, *args.reports])
    rows = [json.loads(line) for line in args.snapshot.read_text(encoding="utf-8").splitlines() if line.strip()]
    reconciled = []
    for row in rows:
        if row.get("review_status") != "needs-review-live-change":
            continue
        key_id = str(row.get("unit", ""))
        source = text_value(row.get("source"))
        target = text_value(row.get("target"))
        match = next((item for item in indexed.get(key_id, []) if item[0] == source and item[1] == target), None)
        if match:
            row["review_status"] = "reconciled-exact-prior-review"
            row["note"] = (
                "Live source and target exactly match a documented review/readback record "
                f"({match[3]}, status {match[2]})."
            )
            reconciled.append(key_id)
    args.snapshot.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )
    pending = sum(row.get("review_status") == "needs-review-live-change" for row in rows)
    print(json.dumps({"rows": len(rows), "reconciled": len(reconciled), "pending_review": pending}, indent=2))


if __name__ == "__main__":
    main()
