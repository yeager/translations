#!/usr/bin/env python3
"""Audit Home Assistant Core row-review evidence without counting inventories or indexes.

Usage:
  python3 audit_core_review_coverage.py --source /path/to/home-assistant/core \
      --tmx /path/to/sv-home-assistant-core-lokalise-verified-canonical.tmx \
      --reports /path/to/translations/Home-Assistant/Lokalise \
      [--output coverage-current.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def flatten(node: object, prefix: str = "") -> dict[str, str]:
    result: dict[str, str] = {}
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{prefix}::{key}" if prefix else key
            result.update(flatten(value, child))
    elif isinstance(node, str):
        result[prefix] = node
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Home Assistant Core source checkout")
    parser.add_argument("--tmx", required=True, type=Path, help="canonical Home Assistant Core TMX")
    parser.add_argument("--reports", required=True, type=Path, help="Home-Assistant/Lokalise report tree")
    parser.add_argument("--output", type=Path, help="optional JSON snapshot path")
    args = parser.parse_args()

    source = args.source.resolve()
    reports = args.reports.resolve()
    tmx_path = args.tmx.resolve()
    sys.path.insert(0, str(source))
    from script.hassfest.translation_data import generate_upload_data

    source_map = flatten(generate_upload_data(source))
    source_keys = set(source_map)
    key_pattern = re.compile(r"(?:common|component)::[A-Za-z0-9_.-]+(?:::[A-Za-z0-9_.-]+)+")
    covered: set[str] = set()
    evidence: dict[str, set[str]] = {}
    review_statuses = {
        "reviewed-no-change",
        "changed-and-read-back",
        "saved-and-read-back",
        "revalidated-prior-review",
        "live-value-revalidated",
        "reference-target-updated-and-read-back",
        "retroactive-correction-saved-and-read-back",
    }

    # Count TMX units only if they have explicit review provenance, not merely because
    # a previously saved translation was imported into memory.
    tmx_root = ET.parse(tmx_path).getroot()
    for unit in tmx_root.iter("tu"):
        props = {item.get("type"): item.text or "" for item in unit.findall("prop")}
        key = props.get("core-source-key") or props.get("lokalise-key")
        if not key and props.get("source", "").startswith(("common::", "component::")):
            key = props["source"]
        if key in source_keys and (props.get("review-history") or props.get("status") in review_statuses):
            covered.add(key)
            evidence.setdefault(key, set()).add("tmx")

    # Exclude machine-generated snapshots, key inventories, QA summaries, and audit
    # outputs. Only row-level review reports and their entry/readback artifacts count.
    excluded = (
        "index", "inventory", "snapshot", "manifest", "qa", "changes-readback",
        "live-readback", "references-readback",
        "audit", "coverage", "reconciliation", "source-and", "reference-owner",
        "tool-assessment", "key-name",
    )
    for path in reports.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".md", ".json"}:
            continue
        relative = path.relative_to(reports)
        name = path.name.lower()
        if any(term in name for term in excluded):
            continue
        if "review" not in name and not any("review" in part.lower() for part in relative.parts[:-1]):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for key in key_pattern.findall(content):
            normalized = key[:-1] if key.endswith(".") and key[:-1] in source_keys else key
            if normalized in source_keys:
                covered.add(normalized)
                evidence.setdefault(normalized, set()).add(str(relative))

    missing = sorted(source_keys - covered)
    result = {
        "source_revision": __import__("subprocess").check_output(
            ["git", "-C", str(source), "rev-parse", "HEAD"], text=True
        ).strip(),
        "source_key_count": len(source_keys),
        "review_traced_key_count": len(source_keys & covered),
        "missing_review_trace_count": len(missing),
        "missing_keys": [{"key": key, "source": source_map[key]} for key in missing],
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"source keys {result['source_key_count']} review traced {result['review_traced_key_count']} "
        f"missing {result['missing_review_trace_count']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
