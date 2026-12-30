#!/usr/bin/env python3
"""Correct two local terminology errors before submission."""
import fcntl,json,time
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT,EVIDENCE,stage,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def main():
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit:
  fcntl.flock(submit,fcntl.LOCK_EX)
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   evidence={r['package']:r for r in json.loads(EVIDENCE.read_text())}
   journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
   latest={r['package']:r for r in map(json.loads,journal.read_text().splitlines())}
   jobs=[]
   for name in ('smb4k','ste-plugins'):
    ev=evidence[name]
    if ev['batch'] not in ('DDTP-archive-yeager-reviewed-1051.json','DDTP-archive-yeager-reviewed-1052.json'):
     continue
    if latest.get(name,{}).get('status') in ('attempt_started','saved_verified'):
     raise ValueError('Reconcile submitted revision first: '+name)
    old=next(r for r in json.loads((ROOT/ev['batch']).read_text()) if r['package']==name)
    assert candidate_sha(old)==ev['candidate_sha256']
    row=dict(old)
    if name=='smb4k':
     row['candidate_short']='Avancerad bläddrare för Samba-delningar (SMB)'
     row['candidate_long']=old['candidate_long'].replace('webbläsare','nätverksbläddrare')
    else:
     row['candidate_short']='Stereo-insticksmoduler för LADSPA'
    validate(row)
    assert not structure_issues(row['original_long'],row['candidate_long'])
    assert not triage(row)['issues']
    flag(name,'manual_hold','Superseded to correct Swedish terminology.',old['source_sha256'],candidate_sha(old))
    jobs.append((row,dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',manual_note='Corrected Swedish terminology after comparison with the source.',
      compared_at=time.time())))
   if jobs:
    stage(jobs)
    for _,entry in jobs:append(entry)
if __name__=='__main__':main()
