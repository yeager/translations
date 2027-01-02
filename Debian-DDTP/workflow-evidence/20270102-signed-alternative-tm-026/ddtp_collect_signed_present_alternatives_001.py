#!/usr/bin/env python3
"""Collect signed alternatives for source-matched current queue rows; read only."""
import json,sqlite3,time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_current_description_index import package_index
from ddtp_verify_signed_publications import text_key
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
def main():
 signed=signed_pairs(); index=package_index()
 db=sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro',uri=True)
 seen=set();rows=[]
 for n,src,can,rank,raw,status in db.execute("select package,source,candidate,rank,item,status from jobs where status!='superseded' order by rank,package"):
  i=json.loads(raw);m=i.get('description_md5');k=(n,m)
  if k in seen or m not in index.get(n,set()):continue
  seen.add(k);a=signed.get(m)
  if not a or text_key(a['original_short'],a['original_long'])!=text_key(i['original_short'],i['original_long']):continue
  if text_key(a['candidate_short'],a['candidate_long'])==text_key(i['candidate_short'],i['candidate_long']):continue
  rows.append(dict(package=n,rank=rank,queue_status=status,description_md5=m,
   queue_source_sha256=src,queue_candidate_sha256=can,signed_source_sha256=a['source_sha256'],
   signed_candidate_sha256=sha(a['candidate_short'],a['candidate_long']),
   original_short=a['original_short'],original_long=a['original_long'],
   signed_short=a['candidate_short'],signed_long=a['candidate_long'],
   local_short=i['candidate_short'],local_long=i['candidate_long']))
 db.close()
 out=ROOT/'DDTP-signed-present-alternative-evidence-001.json'
 with out.open('x') as f:json.dump(dict(advisory_only=True,checked_at=time.time(),rows=rows),f,ensure_ascii=False,indent=2);f.write('\n')
 print(len(rows),out)
if __name__=='__main__':main()
