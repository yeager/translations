#!/usr/bin/env python3
"""Align source punctuation in advisory batch 209."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-209.json').read_text())
    for row in rows:
        name = row['package']
        if name in ('libkf5iconthemes-data', 'libkf5completion-data'):
            assert row['original_short'].endswith('.')
            row['candidate_short'] = row['candidate_short'].rstrip('.') + '.'
        if name in ('libkf5itemviews5', 'libkf5itemviews-data', 'thunar-media-tags-plugin'):
            source = row['original_long'].split('\n .\n')[0].rstrip()
            parts = row['candidate_long'].split('\n .\n')
            assert not source.endswith('.') and parts[0].endswith('.')
            parts[0] = parts[0][:-1]
            row['candidate_long'] = '\n .\n'.join(parts)
    path = ROOT/'DDTP-advisory-source-review-210.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
