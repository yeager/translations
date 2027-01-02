#!/usr/bin/env python3
"""Stage corrected 0910 drafts using exact local source comparisons only."""
import hashlib
import json
from pathlib import Path

from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_semantic_hold import semantic_hold
from ddtp_workbench_semantic_stage import stage

ROOT = Path(__file__).resolve().parent
DRAFTS = ROOT / 'DDTP-semantic-corrections-0910-v2.json'
COMPARISON = ROOT / 'DDTP-local-independent-comparison-0910-v2.json'
ORIGINAL = ROOT / 'DDTP-archive-yeager-reviewed-910.json'


def main():
    raw = DRAFTS.read_bytes()
    comparison = json.loads(COMPARISON.read_text())
    if hashlib.sha256(raw).hexdigest() != comparison['input_sha256']:
        raise ValueError('Comparison input changed')
    originals = {r['package']: r for r in json.loads(ORIGINAL.read_text())}
    v1 = {r['package']: r for r in json.loads((ROOT / 'DDTP-semantic-corrections-0910.json').read_text())}
    drafts = json.loads(raw)
    checks = {r['package']: r for r in comparison['rows']}
    if len(drafts) != len(checks) or {r['package'] for r in drafts} != set(checks):
        raise ValueError('Comparison set differs')
    accepted = []
    for row in drafts:
        name = row['package']
        old = originals[name]
        check = checks[name]
        if (sha(row['original_short'], row['original_long']) != row['source_sha256']
                or row['source_sha256'] != old['source_sha256']
                or row['previous_candidate_sha256'] != candidate_sha(old)
                or row['supersedes_candidate_sha256'] != candidate_sha(v1[name])
                or not semantic_hold(v1[name])
                or check['source_sha256'] != row['source_sha256']
                or check['candidate_sha256'] != candidate_sha(row)
                or check['comparison'] != 'assistant_source_comparison'
                or check['finding'] != 'semantically_equivalent'
                or not check['note'].strip()
                or not semantic_hold(old)
                or semantic_hold(row)):
            raise ValueError(f'{name}: comparison or hold identity differs')
        entry = dict(package=name, source_sha256=row['source_sha256'],
                     candidate_sha256=candidate_sha(row), item=row,
                     status='local_assistant_compared', protocol=None,
                     independent_account_review=False, manual_note=check['note'],
                     compared_at=comparison['timestamp'])
        accepted.append((row, entry))
    for row, _ in accepted:
        old = originals[row['package']]
        flag(row['package'], 'manual_hold', semantic_hold(old),
             old['source_sha256'], candidate_sha(old))
    stage(accepted)


if __name__ == '__main__':
    main()
