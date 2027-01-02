#!/usr/bin/env python3
"""Prepare local source-linked corrections for batches 904–905."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
SOURCES = {'helpdev': 'DDTP-archive-yeager-reviewed-904.json',
           'libclang-dev': 'DDTP-archive-yeager-reviewed-905.json'}
REPLACEMENTS = {
    'helpdev': ('inklusive\n Qt-saker.', 'inklusive\n Qt-relaterad information.',
                'Replaced vague Qt-saker with Qt-relaterad information.'),
    'libclang-dev': ('standardbiblioteken och\n huvudfilerna för libclang.',
                    'de förvalda biblioteken och\n headerfilerna för libclang.',
                    'Distinguishes default libclang libraries from standard libraries and clarifies headers.'),
}

def main():
    result = []
    for name, file in SOURCES.items():
        rows = [r for r in json.loads((ROOT / file).read_text()) if r['package'] == name]
        if len(rows) != 1:
            raise ValueError('Ambiguous source: ' + name)
        row = rows[0]
        if sha(row['original_short'], row['original_long']) != row['source_sha256']:
            raise ValueError('Source hash mismatch')
        old, new, note = REPLACEMENTS[name]
        if row['candidate_long'].count(old) != 1:
            raise ValueError('Unexpected translation: ' + name)
        result.append(dict(row, candidate_long=row['candidate_long'].replace(old, new),
                           previous_candidate_sha256=sha(row['candidate_short'], row['candidate_long']),
                           language_checked=True, second_pass_checked=False,
                           independent_account_review=False, local_comparison_passes=0,
                           advisory_only=True, review_note=note, submitted=False, approved=False))
    with (ROOT / 'DDTP-semantic-corrections-0905.json').open('x') as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
