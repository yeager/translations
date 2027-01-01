#!/usr/bin/env python3
"""Clarify the Swedish wording of the Evolution plugins short description."""
import json
from pathlib import Path
from ddtp_build_structured_486 import DRAFTS
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

def main():
 row=next(r for r in signed_rows(Path.cwd()) if r['package']=='evolution-plugins')
 config=dict(DRAFTS['evolution-plugins'],short='Insticksprogram som ingår som standard i Evolution')
 draft=build(row,config)
 with Path('DDTP-review-workbench-fallback-list-reviewed-488.json').open('x') as f:
  json.dump([draft],f,ensure_ascii=False,indent=2);f.write('\n')
 draft.update(candidate_short=draft['local_short'],candidate_long=draft['structured_candidate_long'])
 with Path('DDTP-structured-reviewed-488.json').open('x') as f:
  json.dump([draft],f,ensure_ascii=False,indent=2);f.write('\n')
if __name__=='__main__':main()
