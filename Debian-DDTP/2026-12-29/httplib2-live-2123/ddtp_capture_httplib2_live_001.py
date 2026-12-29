#!/usr/bin/env python3
"""Capture the current httplib2 review revision without modifying DDTSS."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,review_count
from ddtp_queue_review_corrected import queue_item,canon
from ddtp_submitted_batch_index import submitted_batch_index

ROOT=Path(__file__).resolve().parent
NAME='python3-httplib2'
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 _,rows=submitted_batch_index(ROOT);prior=rows[NAME]
 q=queue_item(c,NAME);p=c.get_review_page(NAME)
 if (not q or p['owner']!='yeager' or review_count(q.get('note'))!=2
     or canon(p['short_orig'])!=canon(prior['original_short'])
     or canon(p['long_orig'])!=canon(prior['original_long'])
     or 'modulen httplib2 för Python 3' not in p['long_trans']):
  raise ValueError('Live revision differs from assessed revision')
 r=dict(package=NAME,original_short=p['short_orig'],original_long=p['long_orig'],
   source_sha256=sha(p['short_orig'],p['long_orig']),
   candidate_short=p['short_trans'],candidate_long=p['long_trans'],
   advisory_only=True,language_checked=False,second_pass_checked=False)
 out=ROOT/'DDTP-httplib2-live-snapshot-001.json'
 out.write_text(json.dumps([r],ensure_ascii=False,indent=2)+'\n')
 print('Captured',NAME,'candidate',candidate_sha(r))
if __name__=='__main__':main()
