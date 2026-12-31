#!/usr/bin/env python3
"""Guarded owner correction; no review votes are cast."""
import argparse,fcntl,hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_send_parallel import verify_description,submit_new,source_form_matches,validate
from ddtp_server_format import format_equivalent
from ddtp_verify_public import public_description,difference_kind
from ddtp_queue_review_corrected import public_exact
from ddtp_structure_gate import structure_issues
from ddtp_write_gate import paced_write
root=Path(__file__).resolve().parent
batch=root/'DDTP-codex-xinerama-006.json'
log=root/'DDTP-codex-xinerama-006-submissions.jsonl'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--submit',action='store_true');args=p.parse_args()
 with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  raw=batch.read_bytes();r=json.loads(raw)[0]
  old=json.loads((root/'DDTP-xinerama-public-corrections.json').read_text())[0]
  proof=json.loads((root/'DDTP-codex-xinerama-006-evidence.json').read_text())[0]
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  q=qa['rows'][0]
  validate(r)
  assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
  assert q['all_five_reports_current'] and not q['lint_errors']
  assert q['candidate_sha256']==candidate_sha(r)==proof['candidate_sha256']
  assert sha(r['original_short'],r['original_long'])==proof['source_sha256']
  assert not structure_issues(r['original_long'],r['candidate_long'])
  assert candidate_sha(old)==proof['previous_candidate_sha256']
  history=[json.loads(l) for l in (root/'DDTP-xinerama-public-submissions.jsonl').read_text().splitlines()]
  assert any(x['status']=='saved_verified' and x['candidate_sha256']==candidate_sha(old) for x in history)
  if log.exists() and log.stat().st_size:raise RuntimeError('Prior attempt requires reconciliation')
  desc,published=verify_description(r,delay=10,with_publication=True)
  assert published and desc==76396
  time.sleep(10)
  _,s,l=public_description(r['package'],desc)
  if difference_kind(s or '',l or '',r['candidate_short'],r['candidate_long'])=='match':
   print('Already public');return
  assert difference_kind(s or '',l or '',old['candidate_short'],old['candidate_long'])=='match'
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  assert client.is_logged_in('yeager')
  time.sleep(10)
  statuses=client.get_package_statuses()
  assert r['package'] not in statuses['pending_translation']
  assert not any(x['package']==r['package'] for x in statuses['pending_review'])
  assert batch.read_bytes()==raw
  if not args.submit:print('Preflight verified');return
  base=dict(package=r['package'],description_id=desc,source_sha256=proof['source_sha256'],
            candidate_sha256=candidate_sha(r),account='yeager')
  append(log,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   status,body=paced_write(client._request,'https://ddtp.debian.org/ddtss/index.cgi/sv/fetch',
                           data={'package':str(desc),'force':'yes'})
   client._check_error(body)
   if status!=200 or 'Fetched' not in body or 'forreview/'+r['package'] in body:
    raise RuntimeError('Force fetch unavailable')
   submit_new(client,r,desc)
   time.sleep(2)
   page=client.get_review_page(r['package'])
   assert page['owner']=='yeager'
   assert source_form_matches(page['short_orig'],r['original_short'])
   assert source_form_matches(page['long_orig'],r['original_long'])
   assert format_equivalent(page['short_trans'],page['long_trans'],r['candidate_short'],r['candidate_long'])
  except Exception as exc:
   append(log,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
   raise
  append(log,dict(base,status='saved_verified',timestamp=time.time()))
  print('Saved and read back',r['package'])
if __name__=='__main__':main()
