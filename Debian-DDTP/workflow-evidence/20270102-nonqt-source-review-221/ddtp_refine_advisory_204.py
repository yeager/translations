#!/usr/bin/env python3
"""Align source punctuation in local advisory batch 203."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-203.json').read_text())
    row = next(r for r in rows if r['package'] == 'libgpod4t64')
    source = row['original_long'].split('\n .\n')[0].rstrip()
    parts = row['candidate_long'].split('\n .\n')
    if source.endswith(('.', '!', '?')) or not parts[0].endswith('.'):
        raise ValueError('Unexpected paragraph punctuation')
    parts[0] = parts[0][:-1]
    row['candidate_long'] = '\n .\n'.join(parts)
    path = ROOT/'DDTP-advisory-source-review-204.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
