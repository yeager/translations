#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 345."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-345.json'
SOURCE_HASH='c84cb0777562e04701170b75b589cca097fb56f592d7d03b4795e713d229f6f7'
REVIEW={'ayatana-indicator-keyboard': ('Ayatana-indikator för att hantera tangentbordslayout och skrivbordsspråk', ['Denna Ayatana-indikator för konfiguration av tangentbordslayout visas som en ikon i den övre panelen i skrivbordsmiljöer med stöd för indikatorer. Den bör visas längst till vänster (eller längst till höger för layouter från höger till vänster (RTL)) och presenteras för användaren med en språkbokstavssymbol.', 'Med tangentbordsindikatorn kan du växla mellan tangentbordslayouter eller språk, och den hjälper dig att se vilka layouter som används för närvarande.'], 'Compared indicator placement and layout switching.')}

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
