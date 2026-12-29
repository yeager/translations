#!/usr/bin/env python3
"""Check the exact public revision of the saved formcard correction."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha,sha,append
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import verify_description
from ddtp_verify_public import public_description

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-formcard-correction-001.json'
RECEIPTS=ROOT/'DDTP-formcard-correction-001.jsonl'
OUT=ROOT/'DDTP-formcard-correction-001-public.jsonl'

def main():
    row=json.loads(BATCH.read_text())[0]
    saved=[json.loads(line) for line in RECEIPTS.read_text().splitlines()]
    receipt=next((r for r in reversed(saved) if r.get('status')=='saved'),None)
    if (not receipt or receipt['package']!=row['package']
        or receipt['source_sha256']!=sha(row['original_short'],row['original_long'])
        or receipt['candidate_sha256']!=candidate_sha(row)):
        raise ValueError('Saved revision differs')
    if OUT.exists():
        history=[json.loads(line) for line in OUT.read_text().splitlines()]
        if any(r.get('status')=='verified' and r.get('candidate_sha256')==candidate_sha(row)
               for r in history):return
    entry=dict(row,description_id=receipt['description_id'])
    base=dict(package=row['package'],source_sha256=row['source_sha256'],
              candidate_sha256=candidate_sha(row),description_id=receipt['description_id'])
    try:
        verify_description(entry,delay=15)
        time.sleep(15)
        url,short,long=public_description(row['package'],receipt['description_id'])
        exact=(short is not None and canon(short)==canon(row['candidate_short'])
               and canon(long)==canon(row['candidate_long']))
        result=dict(base,status='verified' if exact else 'pending_or_different',url=url)
    except Exception as exc:
        result=dict(base,status='deferred',error_type=type(exc).__name__)
    append(OUT,dict(result,timestamp=time.time()))
    print(row['package'],result['status'],flush=True)

if __name__=='__main__':main()
