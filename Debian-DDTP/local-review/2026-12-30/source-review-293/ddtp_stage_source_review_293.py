#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 292."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-292.json'
SOURCE_HASH='fd4389d5250a9a27fa0661d64029bfc17a784ad7a5375c293e97eb83c6d26921'
REVIEW={'scilab': ('Vetenskapligt programpaket för numeriska beräkningar', ['Scilab är ett matrisbaserat vetenskapligt programpaket. Scilab innehåller hundratals inbyggda matematiska funktioner, avancerade datastrukturer (bland annat polynom, rationella tal, linjära system och listor) och levereras med ett antal specialiserade verktygslådor för reglerteknik, signalbehandling med mera.', 'Detta paket tillhandahåller också Xcos, en grafisk redigerare för att utforma modeller av hybriddynamiska system. Modeller kan utformas, läsas in, sparas, kompileras och simuleras. Xcos är en stabil och effektiv lösning för industrin och akademin med funktioner för modellering av mekaniska system (fordon, flygteknik med mera), hydrauliska kretsar (damm- och rörmodellering med mera), reglersystem med mera. Det har också stöd för Modelica.', 'För en minimal version av scilab, installera paketet "scilab-cli".'], 'Compared Xcos workflow, domains and minimal package.')}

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
