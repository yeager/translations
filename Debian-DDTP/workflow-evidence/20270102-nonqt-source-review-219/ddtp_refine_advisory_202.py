#!/usr/bin/env python3
"""Refine terminology and punctuation in local advisory batch 201."""
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT/'DDTP-advisory-source-review-201.json').read_text())
    for row in rows:
        name = row['package']
        text = row['candidate_long']
        if name == 'python3-typing-extensions':
            row['candidate_short'] = 'Bakåtporterade och experimentella typannoteringar för Python 3'
        elif name == 'libkf5config-data':
            text = text.replace('Det har följande\n funktioner:', 'Det har följande\n funktioner:')
            text, n = re.subn(r'Det består av två\n delar,', 'Det består av två\n delar:', text)
            if n != 1: raise ValueError('Unexpected KConfig introduction')
            text, n = re.subn(r'Centraliserad definition\.', 'Centraliserad definition:', text)
            if n != 1: raise ValueError('Unexpected KConfig list')
        elif name == 'libtbb12':
            row['candidate_short'] = 'Bibliotek för parallellism i C++ – körtidsfiler'
            text, n = re.subn(
                r'\(Observera att paketet på i386-arkitekturen, det vill säga 32-bitars Intel\n'
                r' eller kompatibel maskinvara, endast stöder processorer som är kompatibla med\n'
                r' Pentium 4 eller senare\.\)',
                '(Obs! För i386-arkitekturen, det vill säga 32-bitars Intel eller\n'
                ' kompatibel maskinvara, gäller följande: endast processorer kompatibla\n'
                ' med Pentium 4 eller senare stöds.)', text)
            if n != 1: raise ValueError('Unexpected TBB note')
            text = text.replace('TBB:s körningsfiler', 'TBB:s körtidsfiler')
        lines = []
        for line in text.splitlines():
            if len(line) <= 79:
                lines.append(line)
            else:
                indent = ' ' * (len(line)-len(line.lstrip()))
                lines.extend(textwrap.wrap(line,width=79,subsequent_indent=indent,
                                           break_long_words=False,break_on_hyphens=False))
        row['candidate_long'] = '\n'.join(lines)
    path = ROOT/'DDTP-advisory-source-review-202.json'
    with path.open('x') as out:
        json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)


if __name__ == '__main__':
    main()
