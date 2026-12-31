#!/usr/bin/env python3
"""Resolve exact live DDTP IDs for local drafts without submitting translations."""
import argparse
import json
import sqlite3
import time
from pathlib import Path
from ddtp_offline_live_lookup import lookup, LookupDeferred
from ddtp_send_parallel import DescriptionUnavailable
from ddtp_queue_correct_worker import sha

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('packages',nargs='+')
 args=ap.parse_args()
 db=sqlite3.connect(Path(__file__).resolve().parent/'.ddtp-offline-review/queue.sqlite3',timeout=30)
 try:
  for package in dict.fromkeys(args.packages):
   rows=db.execute("SELECT source,candidate,item FROM jobs WHERE package=? AND status IN ('model_pending','assistant_compared','local_compared') ORDER BY rank",(package,)).fetchall()
   for source,candidate,raw in rows:
    item=json.loads(raw)
    if sha(item['original_short'],item['original_long'])!=source:
     print(package,'source mismatch',flush=True);continue
    try:
     desc,published=lookup(item,delay=8,max_ids=3)
    except (DescriptionUnavailable,LookupDeferred,OSError) as exc:
     print(package,type(exc).__name__,flush=True);continue
    if published:
     print(package,'already translated live; reconciliation required',flush=True);continue
    with db:
     changed=db.execute("""UPDATE jobs SET item=json_set(item,'$.description_id',?)
       WHERE package=? AND source=? AND candidate=?
       AND status IN ('model_pending','assistant_compared','local_compared')""",
       (desc,package,source,candidate)).rowcount
    print(package,'exact live ID',desc,'updated',changed,flush=True)
 finally:db.close()
if __name__=='__main__':main()
