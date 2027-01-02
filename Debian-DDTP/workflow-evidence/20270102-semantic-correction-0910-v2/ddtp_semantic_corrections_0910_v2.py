#!/usr/bin/env python3
"""Restore the specific NTFS utility in the ddrutility translation."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent

def main():
    row, = json.loads((ROOT / 'DDTP-semantic-corrections-0910.json').read_text())
    old = 'hitta filer som hör till skadade sektorer på NTFS'
    new = 'använda ett särskilt NTFS-verktyg för att hitta\n filer som hör till skadade sektorer'
    if row['candidate_long'].count(old) != 1:
        raise ValueError('Unexpected translation')
    row['supersedes_candidate_sha256'] = candidate_sha(row)
    row['candidate_long'] = row['candidate_long'].replace(old, new)
    row['review_note'] = 'Corrected GNU ddrescue and Linux names and restored the special NTFS utility.'
    row['second_pass_checked'] = False
    with (ROOT / 'DDTP-semantic-corrections-0910-v2.json').open('x') as out:
        json.dump([row], out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
