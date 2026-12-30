#!/usr/bin/env python3
"""Correct the libnftables1 short description before initial review."""
import argparse,fcntl,hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc,correct_one,candidate_sha,sha,append
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_package_flags import flag

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-nftables-owner-correction.json'
JOURNAL=BATCH.with_suffix('.jsonl')
NAME='libnftables1'
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--apply',action='store_true')
 args=ap.parse_args()
 with (ROOT/'.ddtp-nftables-owner.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if not BATCH.exists():
   receipts,current=current_submitted_index(ROOT)
   old=current[NAME]
   assert receipts[NAME]['status']=='saved_verified'
   assert old['candidate_short']=='Netfilters högnivå-API för nftables i användarrymden'
   row=dict(old,candidate_short='Bibliotek med högnivå-API för nftables i användarrymden',
            previous_sha256=candidate_sha(old),review_stage='yeager_local',
            review_note='Källjämförelse. Korttexten anger nu uttryckligen att paketet är ett bibliotek.')
   validate(row)
   assert sha(row['original_short'],row['original_long'])==row['source_sha256']
   assert not structure_issues(row['original_long'],row['candidate_long'])
   write_json(BATCH,[row])
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],cwd=ROOT,check=True)
  row=json.loads(BATCH.read_text())[0]
  qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
  q=qa['rows'][0]
  assert qa['batch_sha256']==hashlib.sha256(BATCH.read_bytes()).hexdigest()
  assert q['all_five_reports_current'] and not q['lint_errors']
  assert q['source_sha256']==row['source_sha256'] and q['candidate_sha256']==candidate_sha(row)
  if not args.apply:
   print('Prepared',BATCH.name);return
  if JOURNAL.exists():
   print('Existing attempt requires reconciliation');return
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  assert client.is_logged_in('yeager')
  flag(NAME,'manual_hold','Short description omitted library; owner correction pending',
       row['source_sha256'],row['previous_sha256'])
  base=dict(package=NAME,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row))
  append(JOURNAL,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',dict(row,translation_sha256=row['previous_sha256']),
       owner_edit=True,initial_only=True,expected_owner='yeager',expected_review_count=0)
   append(JOURNAL,dict(result,timestamp=time.time()))
   print(NAME,result['status'],flush=True)
  except Exception as exc:
   append(JOURNAL,dict(base,status='needs_check',error=str(exc)[:200],timestamp=time.time()))
   raise
if __name__=='__main__':main()
