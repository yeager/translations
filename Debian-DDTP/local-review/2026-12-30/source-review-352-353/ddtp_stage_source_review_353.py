#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 353."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-353.json'
SOURCE_HASH='ec98d2c9ea8430b22f96c26b3754452a0ae5a36d21700fd3ed3285d00256979e'
REVIEW={'libdatetime-event-recurrence-perl': ('Perl-modul för att skapa återkommande DateTime-instanser', ['DateTime::Event::Recurrence tillhandahåller ett sätt att skapa mängder av DateTime-objekt som återkommer med angivna intervall. Ofta vill man ha DateTime::Set-objekt för datum som ska infalla med intervall som ”en gång i månaden” eller ”varje dag”.', 'Mer komplexa relationer kan också skapas, såsom ”varje måndag, onsdag och torsdag kl. 10:00 AM och 2:00 PM”.'], 'Compared recurrence examples and types.'), 'kubrick': ('Spel baserat på Rubiks kub', ['Kubrick är ett spel baserat på Rubiks kub som använder OpenGL:s 3-D-grafikbibliotek.', 'Kubrick hanterar kuber, ”tegelstenar” och ”mattor” från 2x2x1 upp till 6x6x6. Det har flera inbyggda pussel med varierande svårighetsgrad samt demonstrationer av lösningsdrag och vackra mönster. Spelet har obegränsade möjligheter att ångra, göra om, spara och läsa in igen.', 'Detta paket ingår i KDE:s spelmodul.'], 'Compared puzzle dimensions and undo support.'), 'razercfg': ('Konfigurationsverktyg för Razer-enheter', ['Detta är en systemtjänst och ett Python-baserat kommandoradsverktyg (CLI) för att konfigurera Razer-enheter på Linux-system.'], 'Compared daemon and CLI.')}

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
