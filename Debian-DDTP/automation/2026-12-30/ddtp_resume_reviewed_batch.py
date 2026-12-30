#!/usr/bin/env python3
"""Resume a reviewed batch after a stale-snapshot skip, respecting shared pacing."""
import argparse,json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
import ddtp_network_backoff as network
ROOT=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser()
 p.add_argument('batch',type=int)
 args=p.parse_args()
 batch=ROOT/f'DDTP-archive-yeager-reviewed-{args.batch}.json'
 rows=json.loads(batch.read_text())
 journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
 for _ in range(120):
  history=[json.loads(l) for l in journal.read_text().splitlines() if l.strip()]
  latest={r['package']:r for r in history}
  pending=[]
  waiting=False
  for row in rows:
   r=latest.get(row['package'],{})
   if r.get('status')=='attempt_started':
    waiting=True
    # A live writer may still own the shared lock. Re-read its journal
    # under the lock before classifying the attempt as interrupted.
    import fcntl
    with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
     try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
     except BlockingIOError:break
     fresh=[json.loads(l) for l in journal.read_text().splitlines() if l.strip()]
     last=next((x for x in reversed(fresh) if x['package']==row['package']),{})
     if last.get('status')=='attempt_started':
      raise RuntimeError(row['package']+': interrupted write requires reconciliation')
    break
   if (r.get('status')=='saved_verified' and r.get('source_sha256')==row['source_sha256']
       and r.get('candidate_sha256')==candidate_sha(row)):
    continue
   if r.get('status')=='already_published' and r.get('description_id')==row.get('description_id'):
    continue
   # A newer, explicitly reviewed batch may supersede this candidate.
   evidence=json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())
   proof=next((e for e in evidence if e['package']==row['package']
               and e.get('source_sha256')==row['source_sha256']
               and e.get('candidate_sha256')!=candidate_sha(row)
               and e.get('batch')!=batch.name),None)
   if proof:
    newer=ROOT/proof['batch']
    if newer.parent==ROOT and newer.exists():
     replacement=next((v for v in json.loads(newer.read_text())
                       if v['package']==row['package']),None)
     if replacement and candidate_sha(replacement)==proof['candidate_sha256']:
      continue
   pending.append(row)
  if waiting:
   time.sleep(60);continue
  if not pending:
   print('Batch resolved',batch.name,flush=True);return
  backoff=network.waiting()
  if backoff:
   print('Network backoff',flush=True);time.sleep(60);continue
  # Avoid repeated logins while higher-priority work is still pending.
  from ddtp_archive_submit_worker import ready_batches
  ordered=ready_batches(latest)
  if not ordered or ordered[0]!=batch:
   time.sleep(60);continue
  result=subprocess.run([sys.executable,str(ROOT/'ddtp_submit_yeager_reviewed_archive.py'),
                         '--batch',str(batch),'--limit','10'],cwd=ROOT)
  if result.returncode:
   print('Submission needs reconciliation',result.returncode,flush=True);return
  time.sleep(60)
 raise RuntimeError('Resume window expired; inspect current queue')
if __name__=='__main__':main()
