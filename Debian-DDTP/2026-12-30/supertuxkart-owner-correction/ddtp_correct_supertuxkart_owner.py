#!/usr/bin/env python3
"""Correct the plunger translation in the exact saved SuperTuxKart revision."""
import argparse,fcntl,hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-supertuxkart-owner-correction.json'
JOURNAL=BATCH.with_suffix('.jsonl')
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--apply',action='store_true')
 args=p.parse_args()
 with (ROOT/'.ddtp-supertuxkart-owner.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if not BATCH.exists():
   _,current=current_submitted_index(ROOT)
   old=current['supertuxkart']
   assert old['candidate_long'].count('avloppspumpar')==1
   row=dict(old,candidate_long=old['candidate_long'].replace('avloppspumpar','sugproppar'),
            previous_sha256=candidate_sha(old),review_stage='yeager_local',
            review_note='Source comparison: game plunger projectiles are suction cups.')
   validate(row)
   assert not structure_issues(row['original_long'],row['candidate_long'])
   write_json(BATCH,[row])
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],cwd=ROOT,check=True)
  rows=json.loads(BATCH.read_text());assert len(rows)==1
  row=rows[0];validate(row)
  qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
  check=qa['rows'][0]
  assert qa['batch_sha256']==hashlib.sha256(BATCH.read_bytes()).hexdigest()
  assert check['all_five_reports_current'] and not check['lint_errors']
  assert check['candidate_sha256']==candidate_sha(row) and check['source_sha256']==row['source_sha256']
  assert not structure_issues(row['original_long'],row['candidate_long'])
  if not args.apply:
   print('Prepared and validated');return
  if JOURNAL.exists() and JOURNAL.read_text().strip():
   raise ValueError('Previous attempt requires reconciliation')
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Owner session unavailable')
  base=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row))
  append(JOURNAL,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',dict(row,translation_sha256=row['previous_sha256']),owner_edit=True)
   append(JOURNAL,dict(result,timestamp=time.time()))
   print(result['status'],flush=True)
  except Exception as exc:
   append(JOURNAL,dict(base,status='needs_check',error=str(exc),timestamp=time.time()))
   raise
if __name__=='__main__':main()
