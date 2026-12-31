#!/usr/bin/env python3
"""Check exact public revisions when previously pending items leave DDTSS."""
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_review_corrected import public_exact
from ddtp_queue_correct_worker import candidate_sha,append
ROOT=Path(__file__).resolve().parent

def main():
 records,rows=current_submitted_index(ROOT)
 for name in ('python3-minimal','sysvinit-utils','psmisc'):
  r=rows[name];desc=records[name]['description_id']
  found=public_exact(name,r['original_short'],r['original_long'],
    r['candidate_short'],r['candidate_long'],description_ids=[desc])
  append(ROOT/'DDTP-priority-460-public-readbacks.jsonl',dict(package=name,
   source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
   description_id=desc,status='exact_public_match' if found else 'unverified',
   timestamp=time.time()))
  print(name,'exact public match' if found else 'unverified',flush=True)
  time.sleep(15)
if __name__=='__main__':main()
