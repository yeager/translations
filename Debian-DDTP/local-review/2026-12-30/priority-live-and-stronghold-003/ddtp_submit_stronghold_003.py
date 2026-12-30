#!/usr/bin/env python3
"""Save one hash-bound owner correction, recording uncertain writes."""
import fcntl,hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,sha,append
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

root=Path(__file__).resolve().parent
batch=root/'DDTP-stronghold-owner-correction-003.json'
journal=batch.with_suffix('.jsonl')
raw=batch.read_bytes()
row,=json.loads(raw)
qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
check,=qa['rows']
validate(row)
assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
assert check['all_five_reports_current'] and not check['lint_errors']
assert check['source_sha256']==row['source_sha256'] and check['candidate_sha256']==candidate_sha(row)
assert sha(row['original_short'],row['original_long'])==row['source_sha256']
assert row['review_note'] and not issues(row)
assert not structure_issues(row['original_long'],row['candidate_long'])
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 if journal.exists() and journal.read_text().strip():
  raise RuntimeError('Prior attempt requires reconciliation')
 _,old=current_submitted_index(root)
 assert candidate_sha(old[row['package']])==row['translation_sha256']
 assert old[row['package']]['source_sha256']==row['source_sha256']
 assert batch.read_bytes()==raw
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Verified owner session unavailable')
 base=dict(package=row['package'],source_sha256=row['source_sha256'],
           candidate_sha256=candidate_sha(row),account='yeager')
 append(journal,dict(base,status='attempt_started',timestamp=time.time()))
 try:
  result=correct_one(client,'yeager',row,owner_edit=True,expected_owner='yeager')
  append(journal,dict(result,timestamp=time.time()))
  print(row['package'],result['status'],flush=True)
 except Exception as exc:
  append(journal,dict(base,status='needs_check',error=str(exc)[:200],timestamp=time.time()))
  raise
