#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 347."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-347.json'
SOURCE_HASH='5eac544358d8d88ca1e7008ff2b602b975d208e7f153bacce3024e2992b2d662'
REVIEW={'fsarchiver': ('Arkiverare för filsystem', ['FSArchiver är ett systemverktyg som låter dig spara innehållet i ett filsystem i en komprimerad arkivfil. Filsystemet kan återställas på en partition med en annan storlek och på ett annat filsystem. Till skillnad från tar/dar skapar FSArchiver också filsystemet när det extraherar data till partitioner. Kontrollsummor beräknas för allt i arkivet för att skydda data. Om arkivet är skadat förlorar du bara den aktuella filen, inte hela arkivet.'], 'Compared restoration and checksums.')}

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
