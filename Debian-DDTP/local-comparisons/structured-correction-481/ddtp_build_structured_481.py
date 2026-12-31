#!/usr/bin/env python3
"""Correct the list-only paragraph in the KDE configuration draft."""
import json
from pathlib import Path
from ddtp_build_structured_480 import DRAFTS
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

def main():
 row=next(r for r in signed_rows(Path.cwd()) if r['package']=='libkf5config-data')
 draft=build(row,DRAFTS['libkf5config-data'])
 with Path('DDTP-review-workbench-fallback-list-reviewed-481.json').open('x') as f:
  json.dump([draft],f,ensure_ascii=False,indent=2);f.write('\n')
 draft.update(candidate_short=draft['local_short'],candidate_long=draft['structured_candidate_long'])
 with Path('DDTP-structured-reviewed-481.json').open('x') as f:
  json.dump([draft],f,ensure_ascii=False,indent=2);f.write('\n')
if __name__=='__main__':main()
