#!/usr/bin/env python3
"""Capture current owner text without changing DDTSS or claiming a new submission."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT=Path(__file__).resolve().parent
NAMES=('libx11-dev','libsm-dev','libxrandr-dev','libxtst-dev')

def main():
 batch=ROOT/'DDTP-x11-existing-owner-readbacks-166.json'
 log=batch.with_suffix('.jsonl')
 if batch.exists() or log.exists(): raise ValueError('Readback batch already exists')
 records,rows=current_submitted_index(ROOT)
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'): raise ValueError('Session unavailable')
 output=[]; receipts=[]
 for name in NAMES:
  old=rows[name]; prior=records[name]
  page=client.get_review_page(name)
  if (page['owner']!='yeager' or not prior.get('description_id')
      or canon(page['short_orig'])!=canon(old['original_short'])
      or canon(page['long_orig'])!=canon(old['original_long'])):
   print(name,'source or ownership differs',flush=True)
   time.sleep(10);continue
  row=dict(old,description_id=prior['description_id'],candidate_short=page['short_trans'],
           candidate_long=page['long_trans'],previous_sha256=candidate_sha(old),
           review_note='Source comparison of X11 interface, development headers and references.')
  validate(row)
  if structure_issues(row['original_long'],row['candidate_long']) or issues(row):
   print(name,'language checks require review',flush=True)
   time.sleep(10);continue
  if candidate_sha(row)!=candidate_sha(old):
   output.append(row)
   receipts.append(dict(package=name,status='existing_owner_live_readback',
       account='yeager',owner_after='yeager',description_id=prior['description_id'],
       source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
       previous_candidate_sha256=candidate_sha(old),timestamp=time.time()))
  print(name,'captured',flush=True)
  time.sleep(10)
 batch.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
 log.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in receipts))
if __name__=='__main__':main()
