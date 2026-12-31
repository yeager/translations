#!/usr/bin/env python3
"""Resolve two inspected false-positive source holds after a fresh Malin-session read."""
import hashlib,json,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_package_flags import blocked_revisions,flag
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
NOTES={
 'seatd':('The source describes a minimal seat and user management daemon. '
          'The Swedish preserves both kinds of management. Lättviktig describes '
          'a lightweight implementation, and fristående preserves standalone.'),
 'gvfs':('The Swedish preserves userspace, separate mount processes and D-Bus, '
         'the GIO module for GIO applications, and exposing mounts to non-GIO '
         'applications through FUSE. The model rationale was unrecognized.'),
}
def main():
 _,rows=current_submitted_index(ROOT);rows=review_quality_rows(ROOT,rows)
 blocked=blocked_revisions()
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 verified=[]
 for n,note in NOTES.items():
  r=rows[n];source=r['source_sha256'];candidate=candidate_sha(r)
  if ((n,source,candidate) not in blocked or sha(r['original_short'],r['original_long'])!=source
      or requires_scope_review(r['original_short'],r['original_long'])
      or RISK.search(r['original_short']+' '+r['original_long'])
      or structure_issues(r['original_long'],r['candidate_long'])):continue
  page=client.get_review_page(n)
  fields=(('short_orig','original_short'),('long_orig','original_long'),
          ('short_trans','candidate_short'),('long_trans','candidate_long'))
  if page['owner']!='yeager' or any(canon(page[a])!=canon(r[b]) for a,b in fields):
   print(n,'live revision changed; deferred',flush=True);continue
  evidence=dict(package=n,source_sha256=source,candidate_sha256=candidate,
   method='assistant_manual_source_comparison',account_session='malin',
   status='equivalent',note=note,timestamp=time.time())
  append(ROOT/'DDTP-postsave-malin-assistant-checks.jsonl',evidence)
  flag(n,'source_comparison_resolved',note,source,candidate)
  verified.append(evidence)
  print(n,'source comparison resolved; no vote',flush=True)
  time.sleep(10)
 (ROOT/'DDTP-source-hold-resolution-034.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
