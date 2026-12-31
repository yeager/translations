#!/usr/bin/env python3
"""Read-only live source checks for the locally curated priority-324 batch."""
import json,time
from pathlib import Path
from ddtp_offline_live_lookup import lookup,existing_translation_status
from ddtp_offline_review import SPOOL
from ddtp_send_parallel import append

ROOT=Path(__file__).resolve().parent
BATCH=SPOOL/'batch-26bcb62ac9e3abbbeb2e.json'
LOG=ROOT/'DDTP-priority-324-live-checks.jsonl'

def main():
 rows=json.loads(BATCH.read_text())
 for row in sorted(rows,key=lambda r:r['popcon_rank']):
  result=dict(package=row['package'],source_sha256=row['source_sha256'])
  try:
   desc,published=lookup(row,delay=8,max_ids=3)
   result.update(description_id=desc,status='source_matched',published=published)
   if published:result['existing_translation_status']=existing_translation_status(row)
  except Exception as exc:
   result.update(status='deferred',reason=type(exc).__name__)
  append(LOG,dict(result,timestamp=time.time()))
  print(row['package'],result['status'],flush=True)
  time.sleep(8)
if __name__=='__main__':main()
