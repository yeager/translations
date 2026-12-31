#!/usr/bin/env python3
"""Capture current, owned DDTSS revisions for local source comparison."""
import argparse
import json
import os
import socket
import sqlite3
import time
from pathlib import Path
from ddtp_submitted_batch_index import submitted_batch_index
from ddtp_queue_correct_worker import dc,candidate_sha,sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_batch_ids import valid_batch
from ddtp_send_parallel import source_form_matches
from ddtp_completion_audit import key,records

ROOT=Path(__file__).resolve().parent
PROV=ROOT/'.ddtp-review-provenance/2026-12-27'

def save(path,rows):
 tmp=path.with_suffix('.tmp')
 tmp.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 tmp.replace(path)

def capture():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--batch',required=True)
 ap.add_argument('--limit',type=int,default=10)
 a=ap.parse_args()
 if not valid_batch(a.batch):ap.error('invalid batch identifier')
 if not 1<=a.limit<=20:ap.error('limit must be 1..20')
 out=PROV/f'live-candidates-{a.batch}.json'
 if out.exists():raise SystemExit('Output exists; preserve the captured revision')
 saved,rows=submitted_batch_index(ROOT)
 reviewed={key(r) for r in records(ROOT/'DDTP-separate-malin-reviews.jsonl')
           if r.get('status') in ('reviewed','published')}
 excluded={r['package'] for r in records(ROOT/'DDTP-live-observed-reviews.jsonl')}
 for p in [PROV/'next-live-candidates.json',PROV/'legacy-live-review-drafts.json',*PROV.glob('live-candidates-*.json')]:
  if p.exists():excluded.update(r['package'] for r in json.loads(p.read_text()))
 # Avoid re-reading revisions already compared locally. This is an intake
 # optimization only and never constitutes an independent account review.
 from ddtp_capture_scheduler import locally_compared_revisions
 compared=locally_compared_revisions()
 audit_path=ROOT/'.ddtp-live-review-audit.sqlite3'
 if audit_path.exists():
  with sqlite3.connect(f'file:{audit_path}?mode=ro',uri=True) as db:
   for name,raw in db.execute('SELECT package,data FROM audit WHERE checked >= ?', (time.time()-86400,)):
    try:
     r=json.loads(raw)
     if (name,sha(r['original_short'],r['original_long']),candidate_sha(r)) in compared:
      excluded.add(name)
    except (KeyError,TypeError,ValueError):
     continue
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Account session unavailable')
 queue=client.get_package_statuses()['pending_review']
 names={r['package'] for r in queue if not r['reviewed_by_you']}
 candidates=sorted((r for n,r in rows.items() if n in names and n not in excluded
   and key(saved[n]) not in reviewed
   and not requires_scope_review(r['original_short'],r['original_long'])
   and not RISK.search(r['original_short']+' '+r['original_long'])),key=lambda r:r['popcon_rank'])
 captured=[];errors=0
 for r in candidates[:a.limit]:
  time.sleep(15)
  try:
   socket.getaddrinfo('ddtp.debian.org',443)
   p=client.get_review_page(r['package'])
   if (p['owner']!='yeager'
       or not source_form_matches(p['short_orig'],r['original_short'])
       or not source_form_matches(p['long_orig'],r['original_long'])):
    print(r['package'],'source or owner differs',flush=True);continue
   x=dict(r,candidate_short=p['short_trans'],candidate_long=p['long_trans'])
   x['live_candidate_sha256']=candidate_sha(x);x['live_readback_at']=time.time()
   captured.append(x);save(out,captured);errors=0
   print(r['package'],'captured',flush=True)
  except (OSError,ValueError,dc.DDTSSError) as exc:
   errors+=1
   print(r['package'],'read failed',str(exc)[:120],flush=True)
   if errors>=2:
    print('Repeated network failures; remaining candidates deferred',flush=True);break
 if not out.exists():save(out,[])
 print('Captured',len(captured),flush=True)

def main():
 import fcntl
 with (ROOT / '.ddtp-live-capture.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:
   print('Another live capture is running',flush=True);return
  capture()

if __name__=='__main__':main()
