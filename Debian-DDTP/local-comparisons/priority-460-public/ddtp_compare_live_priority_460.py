#!/usr/bin/env python3
"""Separate read-only Malin-session comparisons for source-reviewed revisions."""
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha, append
from ddtp_queue_review_corrected import canon, queue_item, count
from ddtp_content_scope import requires_scope_review

ROOT=Path(__file__).resolve().parent
NOTES={
 'python3-minimal':'The Swedish preserves the default Python 3 interpreter, essential modules, boot tasks and exact README path.',
 'sysvinit-utils':'The Swedish preserves the System V utilities, the three named programs, and the scripts formerly in lsb-base.',
 'psmisc':'The Swedish preserves all five utility names, their functions, the example and the /proc path.'}

def main():
 records,rows=current_submitted_index(ROOT)
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 for name,note in NOTES.items():
  row=rows[name]
  if requires_scope_review(row['original_short'],row['original_long']):
   print(name,'scope held',flush=True);continue
  q=queue_item(client,name)
  if not q:
   print(name,'no longer pending',flush=True);time.sleep(15);continue
  page=client.get_review_page(name)
  fields=[('short_orig','original_short'),('long_orig','original_long'),
          ('short_trans','candidate_short'),('long_trans','candidate_long')]
  if page['owner']!='yeager' or any(canon(page[a])!=canon(row[b]) for a,b in fields):
   print(name,'revision differs',flush=True);time.sleep(15);continue
  append(ROOT/'DDTP-postsave-malin-assistant-checks.jsonl',dict(
   package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
   method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
   note=note+' Read-only comparison. No vote cast.',timestamp=time.time()))
  print(name,'comparison recorded; reviews',count(q.get('note')),flush=True)
  time.sleep(15)
if __name__=='__main__':main()
