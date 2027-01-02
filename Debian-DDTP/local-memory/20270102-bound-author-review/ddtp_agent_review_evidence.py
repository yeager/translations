#!/usr/bin/env python3
"""Verify a separately produced local agent review against its exact batch."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_hash(short, long):
    return hashlib.sha256((short + '\n' + long).encode()).hexdigest()


def verified_finding(filename, report_hash, item, source, candidate, root=ROOT):
    if not filename or Path(filename).name != filename:
        return None
    try:
        path = root / filename
        if digest(path) != report_hash:
            return None
        report = json.loads(path.read_text())
        batch_name = report['batch']
        if (report.get('reviewer') != 'separate-agent-malin-role'
                or report.get('scope') not in ('local only',
                    'local only; no DDTSS action',
                    'local only; no DDTSS account votes or publication asserted')
                or Path(batch_name).name != batch_name):
            return None
        batch = root / batch_name
        if digest(batch) != report['batch_sha256']:
            return None
        row = next(r for r in json.loads(batch.read_text()) if r['package'] == item['package'])
        finding = next(r for r in report['rows'] if r['package'] == item['package'])
        if (text_hash(row['original_short'], row['original_long']) != source
                or text_hash(row['candidate_short'], row['candidate_long']) != candidate
                or text_hash(item['original_short'], item['original_long']) != source
                or text_hash(item['candidate_short'], item['candidate_long']) != candidate
                or finding.get('source_sha256') != source
                or finding.get('candidate_sha256') != candidate
                or finding.get('verdict') not in ('equivalent', 'incorrect', 'uncertain')
                or not isinstance(finding.get('note'), str) or not finding['note'].strip()):
            return None
        return finding
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return None


def verified_pass(entry, root=ROOT):
    separate = entry.get('separate_local_comparison') or {}
    if separate.get('method') != 'separate_local_agent':
        return False
    finding = verified_finding(separate.get('report'), separate.get('report_sha256'),
                               entry.get('item') or {}, entry.get('source_sha256'),
                               entry.get('candidate_sha256'), root)
    return bool(finding and finding['verdict'] == 'equivalent'
                and separate.get('passed') is True)
