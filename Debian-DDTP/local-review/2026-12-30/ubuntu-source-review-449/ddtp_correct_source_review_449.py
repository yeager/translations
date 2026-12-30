#!/usr/bin/env python3
"""Correct two source-meaning issues found in follow-up review."""
import fcntl,json,textwrap,time
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT,EVIDENCE,stage,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

FIXES={
 'elpa-php-mode':('med tangenten vid markören','för symbolen vid markören'),
 'wabt':('1:1-rundresor','1:1-konverteringar fram och tillbaka'),
}
def main():
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit:
  fcntl.flock(submit,fcntl.LOCK_EX)
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   evidence={r['package']:r for r in json.loads(EVIDENCE.read_text())}
   journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
   latest={r['package']:r for r in map(json.loads,journal.read_text().splitlines())}
   jobs=[]
   for name,(before,after) in FIXES.items():
    ev=evidence[name]
    if ev['batch']!='DDTP-archive-yeager-reviewed-1016.json':continue
    if latest.get(name,{}).get('status') in ('attempt_started','saved_verified'):
     raise ValueError(name+': reconcile submitted revision first')
    old=next(r for r in json.loads((ROOT/ev['batch']).read_text()) if r['package']==name)
    assert before in old['candidate_long'] and candidate_sha(old)==ev['candidate_sha256']
    long=old['candidate_long'].replace(before,after)
    long='\n'.join(textwrap.fill(line.strip(),79,initial_indent=line[:len(line)-len(line.lstrip())],
       subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
       if len(line)>80 else line for line in long.splitlines())
    row=dict(old,candidate_long=long)
    validate(row)
    assert not structure_issues(row['original_long'],long)
    assert not triage(row)['issues']
    flag(name,'manual_hold','Superseded after source-meaning correction.',old['source_sha256'],candidate_sha(old))
    entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Clarified source meaning in the Swedish wording after follow-up comparison.',
      compared_at=time.time(),timestamp=time.time())
    jobs.append((row,entry))
   if jobs:
    stage(jobs)
    for _,entry in jobs:append(entry)
if __name__=='__main__':main()
