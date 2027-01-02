#!/usr/bin/env python3
"""Correct the worst-case cost wording in the local 912 batch."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
REPLACEMENTS = {
    'libghc-unordered-containers-dev': (
        'antingen ett värsta fall eller en\n amorterad kostnad',
        'kostnaden i värsta fall eller en\n amorterad kostnad',
        'Restored the worst-case cost interpretation.'),
}
def main():
    rows = json.loads((ROOT / 'DDTP-archive-yeager-reviewed-912.json').read_text())
    output = []
    for row in rows:
        if row['package'] not in REPLACEMENTS:
            continue
        if sha(row['original_short'], row['original_long']) != row['source_sha256']:
            raise ValueError('Source hash mismatch')
        old, new, note = REPLACEMENTS[row['package']]
        if old == new or row['candidate_long'].count(old) != 1:
            raise ValueError('Unexpected translation: ' + row['package'])
        output.append(dict(row, candidate_long=row['candidate_long'].replace(old, new),
            previous_candidate_sha256=sha(row['candidate_short'], row['candidate_long']),
            language_checked=True, second_pass_checked=False, independent_account_review=False,
            local_comparison_passes=0, advisory_only=True, review_note=note,
            submitted=False, approved=False))
    if len(output) != len(REPLACEMENTS):
        raise ValueError('Missing source')
    with (ROOT / 'DDTP-semantic-corrections-0912.json').open('x') as out:
        json.dump(output, out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
