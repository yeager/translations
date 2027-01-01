#!/usr/bin/env python3
"""List prioritized held revisions for source inspection, without posting."""
from pathlib import Path
from ddtp_queue_correct_worker import dc,candidate_sha,sha
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_package_flags import blocked_revisions
from ddtp_queue_review_corrected import count
from ddtp_popcon_rank import package_rank
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
def candidates():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 queue={r['package']:r for r in client.get_package_statuses()['pending_review']}
 _,rows=current_submitted_index(ROOT);rows=review_quality_rows(ROOT,rows)
 blocked=blocked_revisions()
 result=[]
 for n,r in rows.items():
  q=queue.get(n)
  if (not q or q['reviewed_by_you'] or count(q['note'])!=0 or
      (n,r['source_sha256'],candidate_sha(r)) not in blocked or
      sha(r['original_short'],r['original_long'])!=r['source_sha256'] or
      requires_scope_review(r['original_short'],r['original_long']) or
      RISK.search(r['original_short']+' '+r['original_long']) or
      structure_issues(r['original_long'],r['candidate_long'])):continue
  result.append(r)
 return sorted(result,key=lambda r:(package_rank(r),r['package']))
if __name__=='__main__':
 rows=candidates()
 for r in rows[:12]:
  print('\n',r['package'],package_rank(r),'\nEN',r['original_short'],r['original_long'],
        '\nSV',r['candidate_short'],r['candidate_long'])
 print('Total held',len(rows))
