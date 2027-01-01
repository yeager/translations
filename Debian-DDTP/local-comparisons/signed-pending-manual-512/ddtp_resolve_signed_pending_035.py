#!/usr/bin/env python3
"""Record assistant source comparisons for five inspected live revisions."""
import json,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import candidate_sha,sha,append
from ddtp_malin_model_worker import package_review_lock,CHECKS
from ddtp_package_flags import flag,blocked_revisions
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
NOTES={
 'libkf5notifications5':'The Swedish names the notification framework, user feedback and persistent events, matching the source.',
 'aptitude':'The terminal package manager, mutt-style matching, dselect-style persistence, changelogs, command mode and final humorous claims are all retained.',
 'libkf6unitconversion6':'The Swedish describes a library that converts values between measurement units, matching the source.',
 'libkf5newstuff5':'The Swedish retains support for downloading application resources from the network and sharing additional application data.',
 'libkf5parts5':'The short description identifies a document-oriented plugin system and the long description retains the user-interface components.',
}
def main():
 pre={r['package']:r for r in json.loads((ROOT/'DDTP-signed-fixes-035-live-preflight.json').read_text())}
 _,rows=current_submitted_index(ROOT)
 quality=review_quality_rows(ROOT,rows)
 for name,note in NOTES.items():
  row=quality.get(name);p=pre.get(name,{})
  if not row or p.get('owner')!='yeager' or not p.get('source_matches'):continue
  source=row['source_sha256'];candidate=candidate_sha(row)
  if (candidate!=p.get('live_candidate_sha256') or sha(row['original_short'],row['original_long'])!=source
      or requires_scope_review(row['original_short'],row['original_long'])
      or RISK.search(row['original_short']+' '+row['original_long'])
      or structure_issues(row['original_long'],row['candidate_long'])):continue
  with package_review_lock(name,wait=True) as acquired:
   if not acquired:continue
   append(CHECKS,dict(package=name,source_sha256=source,candidate_sha256=candidate,
       method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
       note=note,timestamp=time.time()))
   flag(name,'source_comparison_resolved','Assistant checked the complete exact source and Swedish text. '+note,source,candidate)
   print(name,'source comparison recorded',flush=True)
if __name__=='__main__':main()
