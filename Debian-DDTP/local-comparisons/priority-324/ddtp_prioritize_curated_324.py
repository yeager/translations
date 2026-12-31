#!/usr/bin/env python3
"""Attach verified live description IDs to exact locally curated revisions."""
import json
from pathlib import Path
from ddtp_offline_review import connect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate

ROOT=Path(__file__).resolve().parent

def main():
 checks={r['package']:r for r in map(json.loads,(ROOT/'DDTP-priority-324-live-checks.jsonl').read_text().splitlines())}
 db=connect()
 try:
  with db:
   for name,check in checks.items():
    if check.get('status')!='source_matched' or check.get('published') is not False:
     continue
    for source,candidate,raw in db.execute(
      "SELECT source,candidate,item FROM jobs WHERE package=? AND source=? AND status='assistant_compared'",
      (name,check['source_sha256'])).fetchall():
     item=json.loads(raw)
     if sha(item['original_short'],item['original_long'])!=source or candidate_sha(item)!=candidate:
      raise ValueError('Revision changed: '+name)
     validate(item)
     item['description_id']=check['description_id']
     db.execute("UPDATE jobs SET item=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='assistant_compared'",
                (json.dumps(item,ensure_ascii=False),name,source,candidate))
     print(name,'identified',check['description_id'])
 finally:db.close()
if __name__=='__main__':main()
