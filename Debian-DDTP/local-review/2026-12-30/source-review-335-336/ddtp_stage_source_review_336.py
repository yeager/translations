#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 336."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-336.json'
SOURCE_HASH='85a1428c7d3140cbe35645d22738aa57049d5ca8560fef4e5f664aa6c0a09ed4'
REVIEW={'git-crypt': ('Transparent filkryptering i git', ['git-crypt möjliggör transparent kryptering och dekryptering av filer i ett git-arkiv. Filer som du väljer att skydda krypteras när de checkas in och dekrypteras när de checkas ut. git-crypt låter dig fritt dela ett arkiv med en blandning av offentligt och privat innehåll. git-crypt fungerar även i begränsad form, så att utvecklare utan den hemliga nyckeln fortfarande kan klona och checka in i ett arkiv med krypterade filer. Detta låter dig lagra hemligt material (såsom nycklar eller lösenord) i samma arkiv som koden utan att behöva låsa hela arkivet.'], 'Compared encryption lifecycle and keyless access.')}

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
