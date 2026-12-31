#!/usr/bin/env python3
"""Correct only the exact, still-pending Yeager-owned libtwolame0 revision."""
import argparse,fcntl,hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append
from ddtp_server_format import format_equivalent
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_send_parallel import validate

ROOT=Path(__file__).resolve().parent
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--submit',action='store_true');args=ap.parse_args()
 batch=ROOT/'DDTP-popcon-owner-correction-002.json';raw=batch.read_bytes()
 r,=json.loads(raw)
 old=next(x for x in json.loads((ROOT/'DDTP-popcon-live-focus-002.json').read_text()) if x['package']==r['package'])
 qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert r['package']=='libtwolame0' and qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
 assert qa['all_five_reports_current']==1 and not qa['lint_errors']
 assert sha(r['original_short'],r['original_long'])==r['source_sha256']==old['source_sha256']
 assert candidate_sha(old)==r['previous_candidate_sha256']
 assert candidate_sha(r)==qa['rows'][0]['candidate_sha256']
 assert not structure_issues(r['original_long'],r['candidate_long']) and not issues(r)
 validate(r)
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  log=ROOT/'DDTP-popcon-owner-correction-002-submissions.jsonl'
  if log.exists() and log.stat().st_size:raise RuntimeError('Reconcile prior attempt first')
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  c=dc.DDTSSClient('sv')
  if not c.is_logged_in('yeager'):raise RuntimeError('Owner session unavailable')
  page=c.get_review_page(r['package'])
  assert page['owner']=='yeager'
  assert sha(page['short_orig'],page['long_orig'])==r['source_sha256']
  assert format_equivalent(page['short_trans'],page['long_trans'],old['candidate_short'],old['candidate_long'])
  assert batch.read_bytes()==raw
  if not args.submit:print('Preflight passed');return
  base=dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r))
  append(log,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(c,'yeager',dict(r,translation_sha256=sha(page['short_trans'],page['long_trans'])),
                      owner_edit=True,expected_owner='yeager')
   append(log,dict(result,status='saved_verified',timestamp=time.time()))
  except Exception as exc:
   append(log,dict(base,status='needs_check',error=type(exc).__name__,timestamp=time.time()))
   raise
  print('Saved and read back',r['package'])
if __name__=='__main__':main()
