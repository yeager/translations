#!/usr/bin/env python3
"""Align punctuation with the signed source in advisory batch 205."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-205.json').read_text())
    for row in rows:
        name = row['package']
        if name == 'libkf5completion5':
            assert row['original_short'].endswith('.')
            row['candidate_short'] = row['candidate_short'].rstrip('.') + '.'
        elif name == 'libkpathsea6':
            assert ':' in row['original_short']
            row['candidate_short'] = row['candidate_short'].replace('TeX Live –', 'TeX Live:')
        elif name == 'gir1.2-gnomedesktop-3.0':
            assert not row['original_long'].rstrip().endswith('.')
            assert row['candidate_long'].endswith('.')
            row['candidate_long'] = row['candidate_long'][:-1]
    path = ROOT/'DDTP-advisory-source-review-206.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
