#!/usr/bin/env python3
"""Record an existing public translation without submitting a duplicate edit."""
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_verify_public import public_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT=Path(__file__).resolve().parent

def main():
 batch=ROOT/'DDTP-aprutil-existing-public-readback-167.json'
 if batch.exists() or batch.with_suffix('.jsonl').exists(): raise ValueError('Batch exists')
 records,rows=current_submitted_index(ROOT)
 old=rows['libaprutil1t64']; prior=records['libaprutil1t64']
 desc,published=verify_description(dict(old,description_id=None),delay=10,with_publication=True)
 if not published or desc!=prior.get('description_id'): raise ValueError('Source ID differs')
 time.sleep(10)
 url,short,long=public_description('libaprutil1t64',desc)
 if not short or not long: raise ValueError('No public Swedish text')
 row=dict(old,description_id=desc,candidate_short=short.strip(),candidate_long=long.strip(),
          previous_sha256=candidate_sha(old),
          review_note='Compared the existing public APR utility description with English.')
 validate(row)
 if structure_issues(row['original_long'],row['candidate_long']) or issues(row):
  raise ValueError('Public text requires language review')
 receipt=dict(package=row['package'],status='existing_public_readback',description_id=desc,
              source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
              previous_candidate_sha256=candidate_sha(old),url=url,timestamp=time.time())
 batch.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
 batch.with_suffix('.jsonl').write_text(json.dumps(receipt,ensure_ascii=False)+'\n')
 print('Existing public revision captured',desc)
if __name__=='__main__':main()
