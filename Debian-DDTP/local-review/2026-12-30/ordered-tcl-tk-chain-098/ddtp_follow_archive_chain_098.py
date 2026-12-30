#!/usr/bin/env python3
"""Advance exact saved archive revisions through the existing ordered workers."""
import argparse
import fcntl
import json
import time
from pathlib import Path
from ddtp_follow_signed_review_chain import run_worker
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent

def receipts():
 out=[]
 for file,account in (
     ('DDTP-archive-yeager-submissions.jsonl','yeager'),
     ('DDTP-documented-malin-reviews.jsonl','malin'),
     ('DDTP-assistent-ordered-reviews-001.jsonl',None)):
  path=ROOT/file
  if not path.exists():continue
  for line in path.read_text().splitlines():
   try:r=json.loads(line)
   except ValueError:continue
   if account and 'account' not in r:r=dict(r,account=account)
   out.append(r)
 return out

def has(history,row,account,status):
 return any(r.get('package')==row['package']
    and r.get('source_sha256')==row['source_sha256']
    and r.get('candidate_sha256')==candidate_sha(row)
    and r.get('account')==account and r.get('status')==status
    and (account=='yeager' and r.get('description_id')==row['description_id']
         or account!='yeager' and r.get('owner')=='yeager')
    for r in history)

def advance(rows,run=run_worker):
 for row in rows:
  history=receipts()
  if not has(history,row,'yeager','saved_verified'):continue
  for account,expected in (('malin','reviewed'),('axel','reviewed'),('alma','published')):
   if has(history,row,account,expected):continue
   phases=(None,) if account=='malin' else ('compare','apply')
   for phase in phases:
    if not run(account,row['package'],phase):break
   history=receipts()
   if not has(history,row,account,expected):
    print(row['package'],account,'deferred',flush=True)
    break
   print(row['package'],account,expected,flush=True)
 history=receipts()
 return all(has(history,r,'alma','published') for r in rows)

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--batch',required=True)
 args=ap.parse_args()
 import re
 if not re.fullmatch(r'DDTP-archive-yeager-reviewed-\d{3}\.json',args.batch):
  ap.error('Invalid batch')
 with (ROOT/('.ddtp-follow-'+args.batch+'.lock')).open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  rows=json.loads((ROOT/args.batch).read_text())
  for _ in range(144):
   if advance(rows):return
   time.sleep(600)
  raise SystemExit('Review chain still pending; inspect receipts before resuming')

if __name__=='__main__':main()
