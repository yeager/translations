#!/usr/bin/env python3
"""Document source-confirmed false positives without granting approval."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
CHECKS = {
    'libxss-dev': ('https://gitlab.freedesktop.org/xorg/lib/libXScrnSaver',
                    'The source and translation both retain the exact module URL.'),
    'libxxf86vm-dev': ('http://www.X.org',
                        'The source explicitly uses HTTP, and the translation preserves it.'),
}

def main():
    rows = {r['package']: r for r in json.loads(
        (ROOT/'DDTP-header-repair-proposals.json').read_text())}
    comparisons = {(r['package'],r['candidate_sha256']):r for r in map(json.loads,
        (ROOT/'DDTP-header-repair-comparisons.jsonl').read_text().splitlines())}
    results = []
    for name, (literal, note) in CHECKS.items():
        row = rows[name]
        if (sha(row['original_short'],row['original_long']) != row['source_sha256']
            or literal not in row['original_long'] or literal not in row['candidate_long']):
            raise ValueError('Source literal changed: ' + name)
        key = (name,candidate_sha(row))
        comparison = comparisons[key]
        if comparison['status'] != 'needs_check':
            continue
        results.append(dict(package=name,source_sha256=row['source_sha256'],
            candidate_sha256=key[1],status='source_literal_confirmed',
            note=note,advisory_only=True,approved=False))
    write_json(ROOT/'DDTP-header-false-positive-resolution.json',results)
    print('Source literals confirmed:',len(results))

if __name__ == '__main__':
    main()
