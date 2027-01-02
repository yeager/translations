#!/usr/bin/env python3
"""Correct the GNU ddrescue name and clarify the recovery utility description."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent

def main():
    rows = json.loads((ROOT / 'DDTP-archive-yeager-reviewed-910.json').read_text())
    row, = [r for r in rows if r['package'] == 'ddrutility']
    if sha(row['original_short'], row['original_long']) != row['source_sha256']:
        raise ValueError('Source hash mismatch')
    if row['candidate_long'].count('gnuddrescue') != 1:
        raise ValueError('Unexpected translation')
    long = row['candidate_long'].replace('gnuddrescue', 'GNU ddrescue')
    long = long.replace('LINUX-baserade', 'Linux-baserade')
    corrected = dict(row, candidate_long=long,
        previous_candidate_sha256=sha(row['candidate_short'], row['candidate_long']),
        language_checked=True, second_pass_checked=False, independent_account_review=False,
        local_comparison_passes=0, advisory_only=True, submitted=False, approved=False,
        review_note='Corrected GNU ddrescue product name and Linux capitalization.')
    with (ROOT / 'DDTP-semantic-corrections-0910.json').open('x') as out:
        json.dump([corrected], out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
