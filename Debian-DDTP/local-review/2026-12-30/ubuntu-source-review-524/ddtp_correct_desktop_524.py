"""Refine two Swedish descriptions before submission."""
import fcntl,json,time
from ddtp_source_comparisons_446 import wrap
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 jobs=[]
 for name in ('budgie-desktop-view','xmahjongg'):
  e=next(r for r in json.loads(s.EVIDENCE.read_text()) if r['package']==name)
  old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']==name)
  assert candidate_sha(old)==e['candidate_sha256']
  row=dict(old)
  row['candidate_long']=row['candidate_long'].replace('monterbara flyttbara','monterade flyttbara').replace('timtal av','många timmars')
  if name=='xmahjongg':
   row['candidate_long']=wrap(' '.join(row['candidate_long'].split()))
  assert candidate_sha(row)!=candidate_sha(old)
  flag(name,'manual_hold','Swedish wording refinement',old['source_sha256'],candidate_sha(old))
  jobs.append((row,dict(manual_note='Refined Swedish wording against source.',compared_at=time.time())))
 s.stage(jobs)
