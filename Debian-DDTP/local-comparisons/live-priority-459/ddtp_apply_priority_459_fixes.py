#!/usr/bin/env python3
"""Apply exact owner corrections for the priority-459 findings."""
import fcntl, hashlib, json, time, signal
import ddtp_network_backoff as network
from pathlib import Path
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_package_flags import flag

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-targeted-live-priority-459.json'
LOG=BATCH.with_suffix('.jsonl')
def main():
 if network.waiting():
  print('Nätverksväntan',flush=True);return
 raw=BATCH.read_bytes()
 report=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
 if report['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
 checks={r['package']:r for r in report['rows']}
 rows=json.loads(raw)
 for r in rows:
  validate(r);q=checks[r['package']]
  if (not q['all_five_reports_current'] or q['lint_errors']
      or q['source_sha256']!=r['source_sha256'] or q['candidate_sha256']!=candidate_sha(r)
      or structure_issues(r['original_long'],r['candidate_long'])
      or requires_scope_review(r['original_short'],r['original_long'])
      or RISK.search(r['original_short']+' '+r['original_long'])
      or r['translation_sha256']!=r['previous_sha256']):
   raise ValueError('QA or scope mismatch')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  def lock_timeout(signum,frame):
   raise TimeoutError('Insändningslåset är upptaget')
  previous_handler=signal.signal(signal.SIGALRM,lock_timeout)
  try:
   signal.alarm(900)
   fcntl.flock(lock,fcntl.LOCK_EX)
  except TimeoutError:
   print('Insändningslåset är upptaget; försök senare',flush=True)
   return
  finally:
   signal.alarm(0)
   signal.signal(signal.SIGALRM,previous_handler)
  history=[json.loads(line) for line in LOG.read_text().splitlines()] if LOG.exists() else []
  for r in sorted(rows,key=lambda x:x.get('popcon_rank') or 2**31):
   name=r['package']
   if any(x['package']==name for x in history):
    print(name,'prior attempt requires reconciliation',flush=True);continue
   base=dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r))
   flag(name,'manual_hold',r['review_note'],r['source_sha256'],r['previous_sha256'])
   append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
   try:
    result=correct_one(client,'yeager',r,owner_edit=True,expected_owner='yeager',initial_only=True,expected_review_count=0)
    append(LOG,dict(result,timestamp=time.time()))
    print(name,result['status'],flush=True)
   except Exception as exc:
    append(LOG,dict(base,status='needs_check',error=str(exc),timestamp=time.time()))
    print(name,'deferred:',str(exc)[:160],flush=True)
    if network.transport_error(exc):
     network.record_failure();return
if __name__=='__main__':main()
