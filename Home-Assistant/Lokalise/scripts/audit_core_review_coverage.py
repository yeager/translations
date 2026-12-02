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


def normalize_source(value: str) -> str:
    """Normalize representation-only whitespace and Markdown around source text."""
    value = re.sub(r"<br\s*/?>", " ", value, flags=re.IGNORECASE)
    value = value.replace("\\|", "|").replace("**", "").replace("`", "")
    return " ".join(value.split())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Home Assistant Core source checkout")
    parser.add_argument("--tmx", required=True, type=Path, help="canonical Home Assistant Core TMX")
    parser.add_argument(
        "--reports",
        required=True,
        type=Path,
        help="Home-Assistant or Lokalise report tree; parent-level reports are included",
    )
    parser.add_argument("--output", type=Path, help="optional JSON snapshot path")
    args = parser.parse_args()

    source = args.source.resolve()
    reports = args.reports.resolve()
    # Older review batches were stored directly in Home-Assistant/ before the
    # Lokalise subdirectory was established. Include that parent when callers
    # pass Home-Assistant/Lokalise, otherwise already reviewed keys re-enter
    # the uncovered queue and are reviewed twice.
    report_roots = [reports]
    if reports.name.casefold() == "lokalise" and reports.parent.is_dir():
        report_roots.append(reports.parent)
    report_roots = list(dict.fromkeys(report_roots))
    tmx_path = args.tmx.resolve()
    sys.path.insert(0, str(source))
    from script.hassfest.translation_data import generate_upload_data

    source_map = flatten(generate_upload_data(source))
    source_keys = set(source_map)
    key_reference = re.compile(r"\[%key:([^%]+)%\]")

    def resolved_source(key: str, seen: frozenset[str] = frozenset()) -> str:
        """Resolve current Core key references to the English text users see."""
        raw = source_map.get(key, "")
        if key in seen:
            return raw
        return key_reference.sub(
            lambda match: resolved_source(match.group(1), seen | {key}), raw
        )

    source_equivalents = {
        key: {normalize_source(source_map[key]), normalize_source(resolved_source(key))}
        for key in source_keys
    }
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
        "reference-live-owner-verified",
        "reference-owner-verified",
        "reference-live-verified",
        "verified-existing",
        "existing-value-revalidated",
        "reviewed-no-change",
        "reference verified",
    }

    def has_review_status(row: dict[str, object]) -> bool:
        live = row.get("live")
        legacy_live_readback = (
            row.get("english_match") is True
            and row.get("swedish_match") is True
            and isinstance(live, dict)
            and isinstance(live.get("sv"), str)
            and bool(live.get("sv"))
        )
        return (
            row.get("reviewed") is True
            or row.get("review_status") in review_statuses
            or row.get("status") in review_statuses
            or row.get("decision") in review_statuses
            or row.get("verified") is True
            or legacy_live_readback
            or (
                row.get("previously_reported") is True
                and "live-verified" in str(row.get("verification", ""))
            )
        )

    def row_source_matches(key: str, row: dict[str, object]) -> bool:
        equivalents = source_equivalents[key]
        source_fields = (
            "source_current",
            "source_core",
            "en_current_source_raw",
            "en_current_source_resolved",
            "en",
            "english",
            "source_text",
            "source_lokalise",
            "owner_source",
            "reference_source",
            "source",
            "en",
        )
        for field in source_fields:
            value = row.get(field)
            if isinstance(value, str) and normalize_source(value) in equivalents:
                return True
        return False

    # Count TMX units only if they have explicit review provenance, not merely because
    # a previously saved translation was imported into memory.
    tmx_root = ET.parse(tmx_path).getroot()
    for unit in tmx_root.iter("tu"):
        props = {item.get("type"): item.text or "" for item in unit.findall("prop")}
        key = (
            props.get("core-source-key")
            or props.get("lokalise-key")
            or props.get("source-key")
            or props.get("context")
        )
        if not key and props.get("source", "").startswith(("common::", "component::")):
            key = props["source"]
        english = " ".join(
            (segment.text or "")
            for tuv in unit.findall("tuv")
            if tuv.get("{http://www.w3.org/XML/1998/namespace}lang") == "en"
            for segment in tuv.findall("seg")
        )
        if (
            key in source_keys
            and normalize_source(english) in source_equivalents[key]
            and (props.get("review-history") or props.get("status") in review_statuses)
        ):
            covered.add(key)
            evidence.setdefault(key, set()).add("tmx")

    # Exclude machine-generated snapshots, key inventories, QA summaries, and audit
    # outputs. Only row-level review reports and their entry/readback artifacts count.
    excluded = (
        "index", "inventory", "snapshot", "qa", "changes-readback",
        "live-readback", "references-readback",
        "audit", "coverage", "reconciliation", "source-and", "reference-owner",
        "tool-assessment", "key-name", "current-status", "core-review-status",
        "status", "summary", "overview", "readme", "source-absent", "precheck",
        "candidate-keys", "candidate-120",
    )
    report_paths = sorted(
        {path.resolve() for root in report_roots for path in root.rglob("*") if path.is_file()}
    )
    for path in report_paths:
        if not path.is_file() or path.suffix.lower() not in {".md", ".json"}:
            continue
        try:
            relative = path.relative_to(reports.parent if reports.name.casefold() == "lokalise" else reports)
        except ValueError:
            relative = path
        name = path.name.lower()
        if any(term in name for term in excluded):
            continue
        review_markers = ("review", "granskning", "sparade-andringar", "saved-changes")
        if not any(marker in str(relative).casefold() for marker in review_markers):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        if path.suffix.lower() == ".json":
            try:
                document = json.loads(content)
            except json.JSONDecodeError:
                continue
            stack = [document]
            while stack:
                item = stack.pop()
                if isinstance(item, dict):
                    key = item.get("key") or item.get("full_key")
                    if (
                        isinstance(key, str)
                        and key in source_keys
                        and has_review_status(item)
                        and row_source_matches(key, item)
                    ):
                        covered.add(key)
                        evidence.setdefault(key, set()).add(str(relative))
                    stack.extend(item.values())
                elif isinstance(item, list):
                    stack.extend(item)
            continue

        # A report row must contain both the full key and the current source
        # string. Newer reports often put these on one table line; older Swedish
        # reports use a full-key section heading and put the source in a labeled
        # paragraph below it. Check both formats within a bounded Markdown
        # section so a key mentioned in a summary cannot count by itself.
        for line in content.splitlines():
            keys_on_line = key_pattern.findall(line)
            if not keys_on_line:
                continue
            cells = [normalize_source(cell) for cell in line.strip().strip("|").split("|")]
            for key in keys_on_line:
                normalized = key[:-1] if key.endswith(".") and key[:-1] in source_keys else key
                if normalized in source_keys and any(
                    cell in source_equivalents[normalized] for cell in cells
                ):
                    covered.add(normalized)
                    evidence.setdefault(normalized, set()).add(str(relative))

        sections = re.split(r"(?m)(?=^#{1,6}\s)", content)
        for section in sections:
            section_keys = set(key_pattern.findall(section))
            if not section_keys:
                continue
            normalized_section = normalize_source(section)
            for key in section_keys:
                if key not in source_keys:
                    continue
                if any(source and source in normalized_section for source in source_equivalents[key]):
                    covered.add(key)
                    evidence.setdefault(key, set()).add(str(relative))

    missing = sorted(source_keys - covered)
    result = {
        "source_revision": __import__("subprocess").check_output(
            ["git", "-C", str(source), "rev-parse", "HEAD"], text=True
        ).strip(),
        "report_roots": [str(path) for path in report_roots],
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
