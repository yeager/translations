#!/usr/bin/env python3
"""Resolve only exact false-positive suspended-compound style holds."""
import argparse
import json
from pathlib import Path
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
REASON = 'mellanslag efter bindestreck'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    active = {}
    for line in (ROOT/'DDTP-package-needs-check.jsonl').read_text().splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        key = (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
        if r.get('stage') in ('manual_hold','source_comparison'):
            active.setdefault(key, set()).add((r['stage'],r.get('reason')))
        elif r.get('stage') == 'source_comparison_resolved':
            active.pop(key,None)
    wanted = {k for k,v in active.items() if v == {('manual_hold',REASON)}}
    rows = {}
    for path in ROOT.glob('DDTP-archive-yeager-reviewed-*.json'):
        if not path.stem.rsplit('-',1)[-1].isdigit():
            continue
        try:
            batch = json.loads(path.read_text())
        except (ValueError,OSError):
            continue
        for row in batch:
            key = (row.get('package'),row.get('source_sha256'),candidate_sha(row))
            if key in wanted:
                rows[key] = row
    resolved = []
    for key, row in sorted(rows.items()):
        if issues(row):
            continue
        resolved.append(dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
                             reason='False positive for Swedish suspended compounds.',
                             semantic_approval=False))
        if args.apply:
            flag(key[0],'source_comparison_resolved',
                 'Only suspended-compound style false positive resolved; semantic review unchanged.',
                 key[1],key[2])
    write_json(ROOT/'DDTP-suspended-hyphen-resolutions.json',resolved)
    print('Exact style holds resolved' if args.apply else 'Eligible exact style holds',len(resolved))

if __name__ == '__main__':
    main()
