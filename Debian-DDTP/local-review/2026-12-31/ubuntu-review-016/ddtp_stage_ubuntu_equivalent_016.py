#!/usr/bin/env python3
"""Stage source-compared Ubuntu repairs as author drafts, without approving."""
import fcntl,hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_workbench_semantic_stage import ROOT,EVIDENCE,stage,append
from ddtp_submission_readiness import compared_workbench,locally_compared
from ddtp_send_parallel import validate

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  batch=ROOT/'DDTP-ubuntu-equivalent-016.json'
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert qa['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
  checks={r['package']:r for r in qa['rows']}
  live={r['package']:r for r in json.loads((ROOT/'DDTP-ubuntu-equivalent-live-preflight-016.json').read_text())}
  existing={r['package'] for r in json.loads(EVIDENCE.read_text())}
  jobs=[]
  for r in json.loads(batch.read_text()):
   name=r['package']; p=live[name]; q=checks[name]
   if name in existing:continue
   assert sha(r['original_short'],r['original_long'])==r['source_sha256']==p['source_sha256']
   assert candidate_sha(r)==r['candidate_sha256']==p['candidate_sha256']==q['candidate_sha256']
   assert q['source_sha256']==r['source_sha256'] and q['all_five_reports_current'] and not q['lint_errors']
   if not p.get('source_live_exact') or p.get('public_swedish_available') or p.get('pending_review'):continue
   if p['description_id']!=r['description_id'] or time.time()-p['checked_at']>86400:continue
   row=dict(r,live_source_checked=True,live_source_checked_at=p['checked_at'],language_checked=True)
   validate(row)
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
     item=row,status='compared',protocol='local-assistant-source-v1',manual_note=r['review_note'],
     compared_at=time.time(),timestamp=time.time(),origin=batch.name)
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared author drafts staged:',len(jobs))
if __name__=='__main__':main()
