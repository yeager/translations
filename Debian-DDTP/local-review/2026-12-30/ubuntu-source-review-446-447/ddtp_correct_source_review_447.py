#!/usr/bin/env python3
"""Clarify the database rollback term in the local Apache::DBI draft."""
import fcntl,json,re,textwrap,time
from ddtp_autonomous_intake import write_json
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
   name='libstb0t64'
   evidence=next(r for r in json.loads(EVIDENCE.read_text()) if r['package']==name)
   if evidence['batch']!='DDTP-archive-yeager-reviewed-1011.json':return
   journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
   latest={r['package']:r for r in map(json.loads,journal.read_text().splitlines())}
   if latest.get(name,{}).get('status') in ('attempt_started','saved_verified'):
    raise ValueError('Reconcile submitted revision first')
   old=next(r for r in json.loads((ROOT/evidence['batch']).read_text()) if r['package']==name)
   long=old['candidate_long']
   for before,after in (
       ('signerad\n    float/16-bit-utdata','flyttalsutdata eller signerad 16-bitarsutdata'),
       ('fungerar inte som C++','kan inte kompileras som C++'),
       ('enkel bitmappningstyp','ett enkelt bitmappsteckensnitt')):
    assert before in long,(before,long)
    long=long.replace(before,after)
   long='\n'.join(textwrap.fill(line.strip(),79,initial_indent=line[:len(line)-len(line.lstrip())],
       subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
       if len(line)>80 else line for line in long.splitlines())
   row=dict(old,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long)
   assert not triage(row)['issues']
   assert candidate_sha(old)==evidence['candidate_sha256']
   flag(name,'manual_hold','Superseded to clarify output types and library terminology.',
        old['source_sha256'],candidate_sha(old))
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Clarified output types and library terminology after source comparison.',
      compared_at=time.time(),timestamp=time.time())
   stage([(row,entry)]);append(entry)
if __name__=='__main__':main()
