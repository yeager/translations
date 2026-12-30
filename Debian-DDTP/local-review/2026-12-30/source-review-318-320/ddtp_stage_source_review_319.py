#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 318."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-318.json'
SOURCE_HASH='7397e33cc32b312f15ca52b024c9e4f147588c4138225a7c68787159735dc914'
REVIEW={'libwebsockets-evlib-uv': ('Lättviktigt C-bibliotek för WebSockets', ['Libwebsockets är ett lättviktigt bibliotek helt i C för både WebSockets-klienter och servrar, byggt för att använda minimalt med processorresurser (CPU) och minnesresurser och ge högt dataflöde i båda riktningarna.', 'Detta paket innehåller det delade biblioteket för insticksmodulen evlib_uv.'], 'Compared resource use and plugin library.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
