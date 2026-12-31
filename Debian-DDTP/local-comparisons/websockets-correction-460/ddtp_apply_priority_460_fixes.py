#!/usr/bin/env python3
"""Correct the exact published websockets description after live and QA checks."""
import argparse, fcntl, hashlib, json, re, time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha, append
from ddtp_queue_review_corrected import public_exact, queue_item, canon
from ddtp_send_parallel import validate, form_text_matches
from ddtp_write_gate import paced_write
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-targeted-live-priority-460.json'
LOG=BATCH.with_suffix('.jsonl')
BASE='https://ddtp.debian.org/ddtss/index.cgi/sv'

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--resume-fetched',action='store_true')
 args=ap.parse_args()
 raw=BATCH.read_bytes()
 report=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
 if report['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
 rows=json.loads(raw)
 if len(rows)!=1:raise ValueError('Expected one correction')
 r=rows[0]; n=r['package']; q=report['rows'][0]
 validate(r)
 if (not q['all_five_reports_current'] or q['lint_errors']
     or q['source_sha256']!=r['source_sha256'] or q['candidate_sha256']!=candidate_sha(r)
     or structure_issues(r['original_long'],r['candidate_long'])
     or requires_scope_review(r['original_short'],r['original_long'])
     or RISK.search(r['original_short']+' '+r['original_long'])):raise ValueError('QA or scope mismatch')
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  history=[json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
  resume=bool(args.resume_fetched and history and history[-1].get('status')=='needs_check'
              and history[-1].get('error')=='Fetched form differs'
              and not any(x.get('status') in ('submit_started','saved') for x in history))
  if history and not resume:raise ValueError('Prior attempt requires reconciliation')
  records,old=current_submitted_index(ROOT)
  prior=old[n]; desc=records[n]['description_id']
  if (prior['source_sha256']!=r['source_sha256'] or candidate_sha(prior)!=r['previous_sha256']
      or desc!=r['description_id']):raise ValueError('Prior revision changed')
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
  if not public_exact(n,r['original_short'],r['original_long'],prior['candidate_short'],
                      prior['candidate_long'],description_ids=[desc],read_interval=15):
   raise ValueError('Published revision changed')
  time.sleep(15)
  if queue_item(client,n):raise ValueError('Already pending')
  base=dict(package=n,account='yeager',source_sha256=r['source_sha256'],
            candidate_sha256=candidate_sha(r),description_id=desc)
  if not resume:
   append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   if not resume:
    status,body=paced_write(client._request,BASE+'/fetch',data={'package':str(desc),'force':'yes'})
    client._check_error(body)
    if status!=200 or f'Fetched {n} successfully' not in body:raise ValueError('Fetch uncertain')
    time.sleep(10)
   status,body=client._request(f'{BASE}/translate/{n}')
   client._check_error(body)
   fid=re.search(r'<li><tt># Description-id:\s*(\d+)</tt></li>',body)
   es=re.search(r'<h5>Short description</h5>.*?Untranslated:.*?<tt>(.*?)</tt>',body,re.S)
   el=re.search(r'<pre\s+id="ddtss-english-long"[^>]*>(.*?)</pre>',body,re.S)
   parsed=client._parse_translate_page(body,n)
   actual=canon(parsed['long_trans']); expected=canon(prior['candidate_long'])
   if actual in (expected+('<trans>',),expected+('<trans>','<trans>')):actual=expected
   if (status!=200 or not fid or int(fid[1])!=desc or not es or not el
       or not form_text_matches(es[1],r['original_short'])
       or not form_text_matches(el[1],r['original_long'])
       or canon(parsed['short_trans'])!=canon(prior['candidate_short']) or actual!=expected):
    raise ValueError('Fetched form differs')
   append(LOG,dict(base,status='submit_started',timestamp=time.time()))
   status,body=paced_write(client._request,f'{BASE}/translate/{n}',data={
     'short':r['candidate_short'],'long':r['candidate_long'],'comment':'',
     'submit':'Submit','_charset_':'UTF-8'},multipart=True)
   client._check_error(body)
   if status!=200:raise ValueError('Submit uncertain')
   time.sleep(10)
   page=client.get_review_page(n)
   if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
       or canon(page['long_orig'])!=canon(r['original_long'])
       or canon(page['short_trans'])!=canon(r['candidate_short'])
       or canon(page['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Readback differs')
   append(LOG,dict(base,status='saved',owner_after='yeager',timestamp=time.time()))
   print(n,'saved and read back',flush=True)
  except Exception as exc:
   append(LOG,dict(base,status='needs_check',error=str(exc)[:200],timestamp=time.time()))
   raise

if __name__=='__main__':main()
