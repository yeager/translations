#!/usr/bin/env python3
"""Read-only live preflight for final signed paragraph proposals."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import verify_description,DescriptionUnavailable
from ddtp_queue_review_corrected import public_exact
ROOT=Path(__file__).resolve().parent
ITEMS=(('DDTP-signed-qa-fixes-015.json','gcc-17'),
       ('DDTP-signed-qa-fixes-017.json','clamav-doc'))

def main():
 results=[]
 for name,package in ITEMS:
  batch=ROOT/name; raw=batch.read_bytes()
  row=next(r for r in json.loads(raw) if r['package']==package)
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  q=next(r for r in qa['rows'] if r['package']==package)
  assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
  assert q['all_five_reports_current'] and not q['lint_errors']
  assert q['source_sha256']==row['source_sha256'] and q['candidate_sha256']==candidate_sha(row)
  inv=ROOT/'.ddtp-signed-qa'/row['release_sha256']/row['signed_inventory']
  data=inv.read_bytes()
  assert hashlib.sha256(data).hexdigest()==row['signed_inventory_sha256']
  old=next(r for r in json.loads(data) if r['package']==package)
  assert candidate_sha(old)==row['signed_previous_sha256']
  item=dict(package=package,source_sha256=row['source_sha256'],
   previous_sha256=candidate_sha(old),proposed_sha256=candidate_sha(row),
   batch_sha256=hashlib.sha256(raw).hexdigest(),read_only=True,checked_at=time.time())
  time.sleep(8)
  try:
   desc,published=verify_description(dict(row,description_id=None),delay=8,with_publication=True)
   item.update(description_id=desc,published=published,state='active_source_available')
   if published:
    time.sleep(8)
    if public_exact(package,row['original_short'],row['original_long'],
                    row['candidate_short'],row['candidate_long'],description_ids=[desc]):
     item['state']='proposed_public_exact'
    else:
     time.sleep(8)
     if public_exact(package,row['original_short'],row['original_long'],
                     old['candidate_short'],old['candidate_long'],description_ids=[desc]):
      item['state']='previous_public_exact'
     else:item['state']='different_public_revision'
  except DescriptionUnavailable:
   item['state']='source_unavailable'
  results.append(item)
  print(package,item['state'],flush=True)
 out=ROOT/'DDTP-final-signed-preflight-106.json'
 if out.exists():raise FileExistsError(out)
 out.write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
