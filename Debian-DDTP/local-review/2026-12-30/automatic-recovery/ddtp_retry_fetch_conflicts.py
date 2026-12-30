#!/usr/bin/env python3
"""Retry only cooled-down, hash-bound fetch refusals; never uncertain POSTs."""
from ddtp_batch_paths import archive_batches, matching_batches
import fcntl,json,subprocess,sys,time
from pathlib import Path
from ddtp_fetch_retry_gate import retry_allowed,revised_retry_allowed
from ddtp_revision_selection import replacements,obsolete
from ddtp_fetch_conflict_budget import retry_budget_available
from ddtp_submission_readiness import ready
from ddtp_account_language_pass import load_passes
from ddtp_package_flags import load_batch_rows
ROOT=Path(__file__).resolve().parent
def eligible_retry(row, batch, previous, manifest, now):
 if obsolete(row,batch,manifest):return False
 return (retry_allowed(row,previous,now) or
         revised_retry_allowed(row,previous,now,manifest.get(row['package'],{})))

def main():
 lock=(ROOT/'.ddtp-fetch-retry.lock').open('a')
 try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 except BlockingIOError:return
 journal=ROOT/'DDTP-archive-yeager-submissions.jsonl'
 history=list(map(json.loads,journal.read_text().splitlines()))
 latest={r['package']:r for r in history}
 eligible={n:r for n,r in latest.items() if r.get('status')=='needs_check_existing'
           and r.get('reason')=='fetch_conflict' and r.get('timestamp')
           and time.time()-r['timestamp']>=21600}
 passes=load_passes()
 manifest=replacements()
 for batch in sorted(archive_batches(ROOT)):
  # Apply the same validity and quarantine filters as the submit worker.
  # Raw batches can retain superseded or manually held revisions.
  for row in load_batch_rows(batch):
   name=row['package']
   if name not in eligible or not eligible_retry(row,batch.name,eligible[name],manifest,time.time()) or not ready(row,passes):continue
   if not retry_budget_available(history,row):continue
   subprocess.run([sys.executable,'ddtp_submit_yeager_reviewed_archive.py','--batch',batch.name,
                   '--retry-conflict',name,'--limit','1'],cwd=ROOT,check=True)
   print(name,'retry processed',flush=True)
   return  # At most one conflict per run.
if __name__=='__main__':main()
