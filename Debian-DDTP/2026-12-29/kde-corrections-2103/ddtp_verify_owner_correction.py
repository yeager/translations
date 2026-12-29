#!/usr/bin/env python3
"""Verify a saved owner correction against the public DDTP description."""
import argparse
import fcntl
import json
import re
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha,sha,append
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description

ROOT=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch',required=True)
    args=parser.parse_args()
    if not re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}',args.batch):
        parser.error('Invalid batch name')
    batch=ROOT/(args.batch+'.json')
    log=ROOT/(args.batch+'.jsonl')
    out=ROOT/(args.batch+'-public.jsonl')
    with (ROOT/('.'+args.batch+'.public.lock')).open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        rows=json.loads(batch.read_text())
        if len(rows)!=1:raise ValueError('Expected one correction')
        row=rows[0]
        receipts=[json.loads(line) for line in log.read_text().splitlines()]
        receipt=next((r for r in reversed(receipts) if r.get('status')=='saved'),None)
        if (not receipt or receipt.get('owner_after')!='yeager'
            or receipt['package']!=row['package']
            or receipt['source_sha256']!=sha(row['original_short'],row['original_long'])
            or receipt['candidate_sha256']!=candidate_sha(row)):
            raise ValueError('Saved revision differs')
        history=[json.loads(line) for line in out.read_text().splitlines()] if out.exists() else []
        if any(r.get('status')=='verified' and r.get('candidate_sha256')==candidate_sha(row)
               for r in history):return
        base=dict(package=row['package'],source_sha256=row['source_sha256'],
                  candidate_sha256=candidate_sha(row),description_id=receipt['description_id'])
        try:
            verify_description(dict(row,description_id=receipt['description_id']),delay=15)
            time.sleep(15)
            url,short,long=public_description(row['package'],receipt['description_id'])
            exact=(short is not None and canon(short)==canon(row['candidate_short'])
                   and canon(long)==canon(row['candidate_long']))
            result=dict(base,status='verified' if exact else 'pending_or_different',url=url)
        except Exception as exc:
            result=dict(base,status='deferred',error_type=type(exc).__name__)
        append(out,dict(result,timestamp=time.time()))
        print(row['package'],result['status'],flush=True)

if __name__=='__main__':main()
