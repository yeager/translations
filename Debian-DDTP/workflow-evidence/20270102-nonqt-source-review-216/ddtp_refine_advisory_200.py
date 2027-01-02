#!/usr/bin/env python3
"""Align final punctuation in the advisory batch with its English source."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = {'system-config-printer-common', 'libkf6pty-data'}


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-199.json').read_text())
    changed = set()
    for row in rows:
        if row['package'] not in NAMES:
            continue
        if row['original_long'].rstrip()[-1] in '.!?':
            raise ValueError('Source punctuation changed')
        text = row['candidate_long'].rstrip()
        if not text.endswith('.'):
            raise ValueError('Expected final period')
        row['candidate_long'] = text[:-1]
        changed.add(row['package'])
    if changed != NAMES:
        raise ValueError('Missing expected package')
    path = ROOT/'DDTP-advisory-source-review-200.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
