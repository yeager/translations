#!/usr/bin/env python3
"""Apply inspected owner corrections only while their original revisions await review."""
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,load_qa,correct_one,append,candidate_sha
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_network_backoff import waiting

ROOT=Path(__file__).resolve().parent
STEM='DDTP-codex-portal-formcard-001'
def main():
 if waiting():return
 rows,_=load_qa(ROOT/(STEM+'.json'))
 records,_=current_submitted_index(ROOT)
 journal=ROOT/(STEM+'-submissions.jsonl')
 import json,fcntl
 with (ROOT/('.'+STEM+'.lock')).open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  previous=[json.loads(s) for s in journal.read_text().splitlines()] if journal.exists() else []
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  if not client.is_logged_in('yeager'):raise RuntimeError('Existing session unavailable')
  for row in rows:
   n=row['package']; candidate=candidate_sha(row)
   if any(x.get('package')==n and x.get('candidate_sha256')==candidate for x in previous):continue
   record=records[n]
   if record.get('source_sha256')!=row['source_sha256'] or record.get('candidate_sha256')!=row['translation_sha256']:
    print(n,'index changed',flush=True);continue
   key=dict(package=n,account='yeager',source_sha256=row['source_sha256'],candidate_sha256=candidate)
   # Preserve uncertainty if a write is interrupted. Never replay it automatically.
   append(journal,dict(key,status='attempt_started',timestamp=time.time()))
   try:
    result=correct_one(client,'yeager',row,owner_edit=True,initial_only=True,expected_owner='yeager')
    if result.get('owner_after')!='yeager':
     raise ValueError('No verified owner readback')
    append(journal,dict(key,status='saved_verified',description_id=record['description_id'],timestamp=time.time()))
    print(n,'saved and read back',flush=True)
   except (ValueError,RuntimeError,dc.DDTSSError,OSError) as exc:
    append(journal,dict(key,status='needs_check',error=str(exc)[:200],timestamp=time.time()))
    print(n,'deferred',str(exc)[:120],flush=True)
   time.sleep(20)
if __name__=='__main__':main()
