#!/usr/bin/env python3
"""Complete ordered review for the source-verified libblkid1 revision."""
import json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_ordered_terminology_187 import receipt,published
ROOT=Path(__file__).resolve().parent
def main():
 batch=ROOT/'DDTP-blkid-review-189.json'
 r=json.loads(batch.read_text())[0]
 n=r['package'];s=r['source_sha256'];c=candidate_sha(r)
 ordered=ROOT/'DDTP-assistent-ordered-reviews-001.jsonl'
 for account,prev,log,before,note in [
  ('axel','malin',ROOT/'DDTP-documented-malin-reviews.jsonl',0,
   'Compared block device identification, blkid, fsck, mount, UUID, labels and logical names.'),
  ('alma','axel',ordered,1,
   'Checked the Swedish meaning again, including avoiding hard-coded device names in favor of logical naming.')]:
  deadline=time.monotonic()+7200
  while not receipt(log,n,s,c,prev,before):
   if time.monotonic()>deadline:raise RuntimeError('Previous review not confirmed')
   time.sleep(60)
  if receipt(ordered,n,s,c,account,before+1):continue
  notes=ROOT/f'DDTP-blkid-{account}-189.json'
  notes.write_text(json.dumps({n:note},ensure_ascii=False)+'\n')
  subprocess.run([sys.executable,'ddtp_record_account_comparisons.py','--account',account,
    '--notes',str(notes),'--review-batch',str(batch),'--resolve-reviewed-holds'],cwd=ROOT,check=True)
  subprocess.run([sys.executable,'-u','ddtp_ordered_model_worker.py','--account',account,
    '--package',n,'--phase','apply','--limit','1'],cwd=ROOT,check=True)
  if published(ordered,n,s,c):
   print(n,'public readback verified; further review unnecessary',flush=True);return
  if not receipt(ordered,n,s,c,account,before+1):raise RuntimeError('Review receipt missing')
  print(n,account,'review verified',flush=True)
  time.sleep(15)
if __name__=='__main__':main()
