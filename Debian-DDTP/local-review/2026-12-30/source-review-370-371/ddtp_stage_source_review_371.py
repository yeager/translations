#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 371."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-371.json'
SOURCE_HASH='98b4a67e1fbd7044432ef935ce61eb3120dea4026caf0078a4892825850b1eaf'
REVIEW={'python3-geopy': ('Verktygslåda för geokodning för Python 3', ['geopy gör det enkelt för utvecklare att hitta koordinater för adresser, städer, länder och landmärken över hela världen med hjälp av geokodningstjänster från tredje part och andra datakällor, såsom wikier. Det innehåller också de verktyg som behövs för att tolka geografiska koordinater och beräkna geodetiska avstånd (med storcirkelavstånd eller Vincentys metod). Avståndsmodulen innehåller också användbara rutiner för att omvandla mellan längd- och vinkelenheter.', 'Detta paket innehåller Python 3-versionen av biblioteket.'], 'Compared geocoding, distance methods and conversion routines.'), 'python3-unpaddedbase64': ('Base64 utan utfyllnad i Python 3', ['En modul för att koda och avkoda Base64 utan utfyllnad med ”=”.', 'RFC 4648 anger att Base64 ska fyllas ut till en multipel av 4 byte med tecknet ”=”. Detta ger dock ingen fördel, så många protokoll väljer att använda Base64 utan ”=”-utfyllnad.', 'Detta paket är för Python 3.'], 'Compared RFC, padding character and Python version.')}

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
