#!/usr/bin/env python3
"""Resolve two exact source-comparison objections after direct inspection."""
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_package_flags import blocked_revisions, flag
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
NOTES = {
 'libkeyutils1': 'Utilities means verktyg. The text retains kernel key storage, retrieving and retaining authorization and encryption keys, and the wrapper around system calls.',
 'fwupd': 'The source describes a daemon for updating device firmware, GUI, command-line and direct D-Bus access, and multiple technologies. All are present in the Swedish text.',
}

def main():
 _, rows = current_submitted_index(ROOT)
 rows = review_quality_rows(ROOT, rows)
 held = blocked_revisions()
 evidence = []
 for name, note in NOTES.items():
  r = rows[name]
  source, candidate = sha(r['original_short'],r['original_long']), candidate_sha(r)
  if (name,source,candidate) not in held: continue
  assert source == r['source_sha256']
  assert not requires_scope_review(r['original_short'],r['original_long'])
  assert not RISK.search(r['original_short']+' '+r['original_long'])
  assert not structure_issues(r['original_long'],r['candidate_long'])
  evidence.append(dict(package=name,source_sha256=source,candidate_sha256=candidate,
                       method='assistant_source_comparison',note=note,
                       account_approval=False,checked_at=time.time()))
 path = ROOT/'DDTP-source-terms-adjudication-189.json'
 if evidence and not path.exists():
  with path.open('x') as out:
   json.dump(evidence,out,ensure_ascii=False,indent=2);out.write('\n')
 for r in evidence:
  flag(r['package'],'source_comparison_resolved',r['note'],r['source_sha256'],r['candidate_sha256'])
  print(r['package'],'source objection resolved; live approval unverified')

if __name__ == '__main__': main()
