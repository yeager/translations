#!/usr/bin/env python3
"""Record the separately inspected portal translation after live identity checks."""
from pathlib import Path
import time
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon,count
from ddtp_malin_model_worker import package_review_lock,CHECKS
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
def main():
 _,rows=current_submitted_index(ROOT)
 r=review_quality_rows(ROOT,rows)['libsdl2-2.0-0']
 source=r['source_sha256']; candidate=candidate_sha(r)
 assert sha(r['original_short'],r['original_long'])==source
 assert not structure_issues(r['original_long'],r['candidate_long'])
 # Pin the exact text that was separately inspected.
 assert candidate=='ead0c087c45e7c5132dcb067cccdb6b6e3b2dacc9ec398094ad1b70589a3b3f5'
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Session unavailable')
 with package_review_lock('libsdl2-2.0-0',wait=True) as acquired:
  if not acquired:raise RuntimeError('Package lock unavailable')
  q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='libsdl2-2.0-0'),None)
  if not q or q['reviewed_by_you'] or count(q['note'])!=0:raise ValueError('Queue state changed')
  page=client.get_review_page('libsdl2-2.0-0')
  if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
   or canon(page['long_orig'])!=canon(r['original_long'])
   or canon(page['short_trans'])!=canon(r['candidate_short'])
   or canon(page['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
  append(CHECKS,dict(package='libsdl2-2.0-0',source_sha256=source,candidate_sha256=candidate,
   method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
   note='Compared SDL 2 and SDL 3 compatibility, framebuffer, audio, input and the sdl2-compat replacement. The advice for new code is retained.',
   timestamp=time.time()))
 print('Exact live source comparison recorded',flush=True)
if __name__=='__main__':main()
