#!/usr/bin/env python3
"""Resolve the inspected Noto font-list hold after exact live verification."""
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon,count
from ddtp_malin_model_worker import package_review_lock,CHECKS
from ddtp_package_flags import flag,blocked_revisions
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
def main():
 _,rows=current_submitted_index(ROOT)
 r=review_quality_rows(ROOT,rows)['fonts-noto-core']
 source=r['source_sha256']; candidate=candidate_sha(r)
 assert source=='e59d6272b582fb20a90b74cc68744ebf0b0fbc9e0fdb8c9da0538417003d57d0'
 assert candidate=='aab300a499f661eb14cf83904ff071455348e43e751bd3dd8e5a5ce11a522757'
 assert sha(r['original_short'],r['original_long'])==source
 assert ('fonts-noto-core',source,candidate) in blocked_revisions()
 assert not structure_issues(r['original_long'],r['candidate_long'])
 lists=[[x.strip() for x in r[k].splitlines() if x.strip().startswith('* ')]
        for k in ('original_long','candidate_long')]
 assert lists[0]==lists[1] and len(lists[0])==192
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Session unavailable')
 with package_review_lock('fonts-noto-core',wait=True) as acquired:
  if not acquired:raise RuntimeError('Package lock unavailable')
  q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='fonts-noto-core'),None)
  if not q or q['reviewed_by_you'] or count(q['note'])!=0:raise ValueError('Queue state changed')
  p=client.get_review_page('fonts-noto-core')
  if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
   or canon(p['long_orig'])!=canon(r['original_long'])
   or canon(p['short_trans'])!=canon(r['candidate_short'])
   or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
  note='Checked the Noto family description, all 192 unchanged font names, fonts-noto-mono dependency, No Tofu naming and U+FFFD explanation against the source.'
  append(CHECKS,dict(package='fonts-noto-core',source_sha256=source,candidate_sha256=candidate,
    method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
    note=note,timestamp=time.time()))
  flag('fonts-noto-core','source_comparison_resolved',note,source,candidate)
 print('Noto live source comparison recorded',flush=True)
if __name__=='__main__':main()
