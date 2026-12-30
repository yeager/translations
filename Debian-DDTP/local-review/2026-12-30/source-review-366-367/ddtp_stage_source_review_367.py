#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 367."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-367.json'
SOURCE_HASH='44d7cc051561b14cec97defa11551fe5779dedbd071f8d4b6111f5770da501c3'
REVIEW={'apcupsd-doc': ('Strömhantering för APC UPS med apcupsd (dokumentation/exempel)', ['apcupsd tillhandahåller strömhantering för UPS-enheter för APC-produkter, inklusive de flesta modeller i BackUPS-serien (inklusive USB), SmartUPS V/S, SmartUPS (NET/RM) och Matrix-serien.', 'Detta paket innehåller dokumentationen och exemplen.'], 'Compared UPS models and documentation.')}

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
