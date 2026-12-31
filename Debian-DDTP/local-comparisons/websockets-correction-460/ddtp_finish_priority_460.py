#!/usr/bin/env python3
"""Resume the ordered review chain for the exact saved priority-460 revision."""
import json, subprocess, sys, time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_account_language_pass import load_passes, account_pass
ROOT=Path(__file__).resolve().parent
ROW=json.loads((ROOT/'DDTP-targeted-live-priority-460.json').read_text())[0]
KEY=(ROW['package'],ROW['source_sha256'],candidate_sha(ROW))

def reviewed(account,status):
 path=ROOT/('DDTP-documented-malin-reviews.jsonl' if account=='malin'
            else 'DDTP-assistent-ordered-reviews-001.jsonl')
 if not path.exists():return False
 for line in path.read_text().splitlines():
  try:r=json.loads(line)
  except ValueError:continue
  if (tuple(r.get(k) for k in ('package','source_sha256','candidate_sha256'))==KEY
      and r.get('account')==account and r.get('status')==status and r.get('owner')=='yeager'):
   return True
 return False

def main():
 deadline=time.monotonic()+1200
 while not reviewed('malin','reviewed'):
  if time.monotonic()>deadline:raise TimeoutError('Malin review not confirmed')
  time.sleep(20)
 for account,status in [('axel','reviewed'),('alma','published')]:
  if reviewed(account,status):continue
  for phase in ('compare','apply'):
   subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_ordered_model_worker.py'),
                   '--account',account,'--package',KEY[0],'--phase',phase,'--limit','1'],
                  cwd=ROOT,check=True)
  if not reviewed(account,status):raise RuntimeError(account+' result not confirmed')
 print('Ordered review chain confirmed',KEY[0],flush=True)

if __name__=='__main__':main()
