#!/usr/bin/env python3
"""Correct a spelling error in the local webcamoid draft before submission."""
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
   name='webcamoid-plugins'
   ev=next(r for r in json.loads(EVIDENCE.read_text()) if r['package']==name)
   if ev['batch']!='DDTP-archive-yeager-reviewed-1072.json':return
   journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
   latest={r['package']:r for r in map(json.loads,journal.read_text().splitlines())}
   if latest.get(name,{}).get('status') in ('attempt_started','saved_verified'):
    raise ValueError('Reconcile submitted revision first')
   old=next(r for r in json.loads((ROOT/ev['batch']).read_text()) if r['package']==name)
   assert candidate_sha(old)==ev['candidate_sha256']
   assert 'direk förhandsvisning' in old['candidate_long']
   row=dict(old,candidate_long=old['candidate_long'].replace('direk förhandsvisning','direkt förhandsvisning'))
   validate(row)
   assert not structure_issues(row['original_long'],row['candidate_long'])
   assert not triage(row)['issues']
   flag(name,'manual_hold','Superseded to correct spelling.',old['source_sha256'],candidate_sha(old))
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',manual_note='Corrected the spelling of direkt förhandsvisning.',
      compared_at=time.time())
   stage([(row,entry)]);append(entry)
if __name__=='__main__':main()
