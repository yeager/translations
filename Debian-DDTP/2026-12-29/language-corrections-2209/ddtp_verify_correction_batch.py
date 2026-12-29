#!/usr/bin/env python3
"""Check public text for exact saved owner corrections, with paced reads."""
import argparse
import json
import re
import time
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description

ROOT=Path(__file__).resolve().parent

def saved_rows(rows,receipts):
 latest={}
 for r in receipts:
  latest[(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))]=r
 result=[]
 for row in rows:
  key=(row['package'],sha(row['original_short'],row['original_long']),candidate_sha(row))
  rec=latest.get(key,{})
  if (key[1]==row['source_sha256'] and rec.get('status')=='saved'
      and rec.get('owner_after')=='yeager' and rec.get('description_id')):
   result.append((row,rec))
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--batch',required=True)
 p.add_argument('--limit',type=int,default=3)
 a=p.parse_args()
 if not re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}',a.batch) or not 1<=a.limit<=10:
  p.error('Invalid batch or limit')
 batch=ROOT/(a.batch+'.json'); journal=ROOT/(a.batch+'.jsonl')
 if not journal.exists():return
 output=ROOT/(a.batch+'-public.jsonl')
 rows=saved_rows(json.loads(batch.read_text()),map(json.loads,journal.read_text().splitlines()))
 prior={}
 if output.exists():
  for r in map(json.loads,output.read_text().splitlines()):
   prior[(r['package'],r.get('candidate_sha256'))]=r
 def due(pair):
  row,_=pair;last=prior.get((row['package'],candidate_sha(row)),{})
  return last.get('status')!='verified' and time.time()-last.get('timestamp',0)>=3600
 rows=sorted((pair for pair in rows if due(pair)),
             key=lambda pair:prior.get((pair[0]['package'],candidate_sha(pair[0])),{}).get('timestamp',0))
 for row,rec in rows[:a.limit]:
  base=dict(package=row['package'],source_sha256=row['source_sha256'],
            candidate_sha256=candidate_sha(row),description_id=rec['description_id'])
  try:
   verify_description(dict(row,description_id=rec['description_id']),delay=15)
   time.sleep(15)
   url,short,long=public_description(row['package'],rec['description_id'])
   exact=short is not None and canon(short)==canon(row['candidate_short']) and canon(long)==canon(row['candidate_long'])
   result=dict(base,status='verified' if exact else 'pending_or_different',url=url)
  except Exception as exc:
   result=dict(base,status='deferred',error_type=type(exc).__name__)
  append(output,dict(result,timestamp=time.time()))
  print(row['package'],result['status'],flush=True)
  time.sleep(15)
if __name__=='__main__':main()
