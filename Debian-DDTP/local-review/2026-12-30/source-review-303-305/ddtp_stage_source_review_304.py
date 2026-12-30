#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 304."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-303.json'
SOURCE_HASH='3c284240158e4f0bbe12c983917540a25a04e47857fd7aa5f6ae38c8c352f6f3'
REVIEW={'graphite-web': ('Skalbar grafrendring i realtid för företagsbruk', ['Graphite består av en lagringsbakände och ett webbaserat visualiseringsgränssnitt. Klientprogram skickar strömmar av numeriska tidsseriedata till Graphites bakände (carbon), där de lagras i databasfiler med fast storlek som liknar RRD till sin utformning. Webbgränssnittet erbjuder 2 olika användargränssnitt för att visualisera dessa data i grafer samt ett enkelt URL-baserat API för direkt generering av grafer.', 'Graphites utformning fokuserar på enkla gränssnitt (för både användare och program), visualisering i realtid, hög tillgänglighet och skalbarhet för företagsbruk.'], 'Compared storage, interfaces and design goals.')}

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
