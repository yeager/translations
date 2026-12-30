#!/usr/bin/env python3
"""Submit source-compared owner corrections with exact readback and a shared write gate."""
import fcntl,hashlib,json,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,sha,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
batch=Path(sys.argv[1]).resolve()
raw=batch.read_bytes(); rows=json.loads(raw)
qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
checks={r['package']:r for r in qa['rows']}
for r in rows:
 validate(r); q=checks[r['package']]
 assert r['original_long'].count('\n .\n')==r['candidate_long'].count('\n .\n')
 assert q['all_five_reports_current'] and not q['lint_errors']
 assert q['source_sha256']==r['source_sha256'] and q['candidate_sha256']==candidate_sha(r)
 assert r['review_stage']=='yeager_local' and r['review_note']
 assert not issues(r) and not structure_issues(r['original_long'],r['candidate_long'])
journal=batch.with_suffix('.jsonl')
dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
client=dc.DDTSSClient('sv')
if not client.is_logged_in('yeager'): raise RuntimeError('Verified owner session unavailable')
failed=0
for r in rows:
 with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  history=[json.loads(line) for line in journal.read_text().splitlines() if line.strip()] if journal.exists() else []
  if any(x.get('package')==r['package'] for x in history):
   print(r['package'],'prior attempt; reconcile separately',flush=True); continue
  assert batch.read_bytes()==raw
  base=dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),account='yeager')
  append(journal,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',r,owner_edit=True,expected_owner='yeager')
   append(journal,dict(result,timestamp=time.time()))
   print(r['package'],result['status'],flush=True)
  except Exception as exc:
   append(journal,dict(base,status='needs_check',error=str(exc)[:200],timestamp=time.time()))
   print(r['package'],'needs_check',str(exc)[:200],flush=True); failed+=1
 time.sleep(10)
sys.exit(bool(failed))
