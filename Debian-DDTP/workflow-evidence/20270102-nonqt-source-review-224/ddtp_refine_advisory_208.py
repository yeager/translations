#!/usr/bin/env python3
"""Refine wording and punctuation in local advisory batch 207."""
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-207.json').read_text())
    for row in rows:
        text = row['candidate_long']
        if row['package'] == 'plasma-workspace-data':
            text, n = re.subn(r'gemensamma KCM-modulernas\s+inställningsvyer',
                              'gemensamma inställningsvyer för KCM-moduler', text)
            if n != 1: raise ValueError('Unexpected KCM wording')
        elif row['package'] == 'python3-setproctitle':
            text, n = re.subn(r'huvudprocess förgrenas\. Genom att',
                              'huvudprocess förgrenas: genom att', text)
            if n != 1: raise ValueError('Unexpected process wording')
        lines = []
        for line in text.splitlines():
            lines.extend(textwrap.wrap(line,width=79,subsequent_indent=' ' *
                         (len(line)-len(line.lstrip())),break_long_words=False,
                         break_on_hyphens=False) if len(line)>79 else [line])
        row['candidate_long'] = '\n'.join(lines)
    path = ROOT/'DDTP-advisory-source-review-208.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
