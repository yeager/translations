#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 377."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-377.json'
SOURCE_HASH='521b29edb01cc26971bd4c7dc8adcd72cb8fafc73657161ad0bb3aada65a94d0'
REVIEW={'libxbean-reflect-java': ('Insticksmodulbaserad Java-programserver (xbean-reflect)', ['Målet för XBean-projektet är att skapa en insticksmodulbaserad server, ungefär som Eclipse är en insticksmodulbaserad utvecklingsmiljö (IDE). XBean ska kunna upptäcka, hämta och installera serverinsticksmoduler från ett internetbaserat arkiv. Det har också stöd för flera IoC-system, körning utan IoC-system, JMX utan JMX-kod, hantering av livscykler och klassladdare samt stabil Spring-integration.', 'Detta paket innehåller modulen xbean-reflect som erbjuder mycket flexibla sätt att skapa objekt och objektgrafer för DI-ramverk.'], 'Compared plugin discovery, IoC and DI.')}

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
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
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
