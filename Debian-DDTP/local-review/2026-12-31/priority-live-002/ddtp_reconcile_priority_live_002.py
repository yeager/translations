#!/usr/bin/env python3
"""Read back an uncertain owner correction without replaying it."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,append
from ddtp_queue_review_corrected import canon
ROOT=Path(__file__).resolve().parent
def main():
 rows=json.loads((ROOT/'DDTP-priority-live-proposals-002.json').read_text())
 row=next(r for r in rows if r['package']=='ipp-usb')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 for attempt in range(3):
  try:
   if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
   queue={r['package'] for r in client.get_package_statuses()['pending_review']}
   if row['package'] not in queue:status='not_in_review_queue'
   else:
    p=client.get_review_page(row['package'])
    h=sha(p['short_trans'],p['long_trans'])
    if (p['owner']!='yeager' or sha(p['short_orig'],p['long_orig'])!=row['source_sha256']):
     status='revision_changed'
    elif h==row['candidate_sha256']:status='saved_verified'
    elif h==row['previous_sha256']:status='old_revision_present'
    else:status='revision_changed'
   rec=dict(package=row['package'],source_sha256=row['source_sha256'],
            candidate_sha256=row['candidate_sha256'],status=status,timestamp=time.time())
   append(ROOT/'DDTP-priority-live-reconciliation-002.jsonl',rec)
   print(status,flush=True);return
  except Exception as exc:
   print('Read deferred',type(exc).__name__,flush=True)
   if attempt<2:time.sleep(15)
 raise RuntimeError('Read-back unavailable; do not retry write')
if __name__=='__main__':main()
