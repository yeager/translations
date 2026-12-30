#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 408."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-408.json'
SOURCE_HASH='09e57f5848c55618f4040647c42353385b1d1026d9d06560d94429f870be7332'
REVIEW={'python3-cattr': ('Flexibel serialisering och validering av objekt för attrs och dataclasses', ['cattrs är ett mångsidigt verktyg för att strukturera och avstrukturera samt validera data i Python. I praktiken innebär det att det omvandlar ostrukturerade ordböcker till välformade klasser och tillbaka samtidigt som det validerar innehållet.', 'Python har en rik uppsättning kraftfulla, lättanvända, inbyggda ostrukturerade datatyper som ordböcker, listor och tupler. Dessa datatyper kan utan problem konverteras till vanliga serialiseringsformat som JSON, MessagePack, CBOR, YAML eller TOML. Data som används av affärslogiken bör dock struktureras i väldefinierade klasser, eftersom inte alla kombinationer av fältnamn eller värden är giltiga indata till programmen.', 'När du får ostrukturerade data (från nätverket, filsystemet, databasen med mera) hjälper cattrs dig att omvandla dem till tillförlitliga strukturerade data. När du måste konvertera strukturerade data till datatyper som andra bibliotek kan hantera omvandlar cattrs dina klasser och uppräkningar till ordböcker, heltal och strängar.', 'cattrs fungerar bäst med attrs-klasser och dataclasses, där enkel (av)strukturering fungerar direkt, även för nästlade data, utan att förorena datamodellen med serialiseringsdetaljer.'], 'Compared data formats, validation and nested classes.'), 'python3-easygui': ('Modul för enkel GUI-programmering i Python 3', ['Detta paket tillhandahåller Python 3-modulerna EasyGUI. Erfarna Python-programmerare behöver stöd för snabba och enkla funktioner för grafiska användargränssnitt (GUI). Nya Python-programmerare behöver grafiska funktioner som inte kräver några kunskaper om Tkinter, ramar, komponenter, återanrop eller lambda. Det är vad EasyGUI tillhandahåller. Alla grafiska interaktioner i EasyGUI anropas med enkla funktionsanrop.'], 'Compared audience and function calls.')}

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
