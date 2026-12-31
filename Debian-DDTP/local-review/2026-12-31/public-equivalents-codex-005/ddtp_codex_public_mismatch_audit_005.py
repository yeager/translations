#!/usr/bin/env python3
"""Read-only, paced inspection of selected public text differences."""
import json,time,fcntl
from pathlib import Path
from ddtp_submitted_batch_index import submitted_batch_index
from ddtp_verify_public import public_description,difference_kind
from ddtp_queue_correct_worker import sha,candidate_sha
import ddtp_network_backoff as network
root=Path(__file__).resolve().parent
def main():
 with (root/'.ddtp-codex-public-mismatch-005.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  receipts,rows=submitted_batch_index(root)
  latest={}
  for line in (root/'DDTP-archive-publication-checks.jsonl').read_text().splitlines():
   r=json.loads(line); latest[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
  names=['python3-sympy','python3-lz4','pulseaudio-module-bluetooth','libkcolorpicker-qt6-0','libtag-c2','libgom-1.0-0t64']
  out=[]
  for name in names:
   row=rows.get(name); receipt=receipts.get(name)
   if not row or not receipt:continue
   key=(name,row['source_sha256'],candidate_sha(row))
   check=latest.get(key,{})
   if check.get('status')!='mismatch' or not receipt.get('description_id'):continue
   if sha(row['original_short'],row['original_long'])!=key[1]:continue
   if network.waiting():break
   time.sleep(10)
   try:
    url,short,long=public_description(name,receipt['description_id'])
    result=dict(package=name,description_id=receipt['description_id'],source_sha256=key[1],
      candidate_sha256=key[2],original_short=row['original_short'],original_long=row['original_long'],
      candidate_short=row['candidate_short'],candidate_long=row['candidate_long'],
      public_short=short,public_long=long,url=url,checked_at=time.time(),
      difference_kind=difference_kind(short or '',long or '',row['candidate_short'],row['candidate_long']))
   except Exception as exc:
    if network.transport_error(exc):network.record_failure()
    result=dict(package=name,error=type(exc).__name__)
   out.append(result)
   (root/'DDTP-codex-public-mismatch-audit-005.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
   print(name,result.get('difference_kind',result.get('error')),flush=True)
if __name__=='__main__':main()
