#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 307."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-307.json'
SOURCE_HASH='7f31e2777ffa68d8fc6c1a0188614ff993e6276d393a2a380ef698c9a6f2f98b'
REVIEW={'lemonade-server': ('Server för lokala LLM:er med GPU- och NPU-acceleration', ['Lemonade hjälper användare att köra lokala stora språkmodeller (LLM) med högsta prestanda genom att konfigurera moderna inferensmotorer för deras NPU:er och GPU:er.', 'Lemonade fungerar med modellleverantörer som huggingface. Detta paket tillhandahåller servern.'], 'Compared acceleration and model providers.'), 'libgwengui-gtk3-79t64': ('Gwenhywfar GUI-implementation för GTK3', ['Gwenhywfar gör det möjligt att porta din programvara till olika operativsystem som Linux, *BSD och Windows. Det tillhandahåller också moduler som ofta behövs, exempelvis hantering av konfigurationsfiler, enkel XML-filparsning och IPC.', 'Detta paket innehåller en GUI-implementation för Gwenhywfar för GTK3.'], 'Compared portability modules and GTK3.'), 'libiec16022-1': ('Bibliotek för ISO/IEC 16022-streckkoder (Data Matrix)', ['Biblioteket genererar en tvådimensionell datamatrix-/semacode-streckkod från en parameter eller en fil och producerar utdata i olika format (png, eps, ASCII-grafik).', 'http://www.semapedia.org/ använder exempelvis semacode-etiketter för att skapa "länkar" i den verkliga världen till Wikipedia-artiklar.'], 'Compared standard, output formats and URL.'), 'libprrte-bin': ('PMIx Reference Run Time Environment – verktyg', ['PMIX är OpenMPI:s implementation av det exaskaliga API:t för Process Management Interface (PMI). Detta paket tillhandahåller verktyg för att arbeta med PMix Reference Run Time Environment. PMIX är OpenMPI:s implementation av det exaskaliga API:t för Process Management Interface (PMI). Detta paket tillhandahåller verktyg för att arbeta med PMix Reference Run Time Environment.'], 'Compared repeated source paragraphs and identifiers.')}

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
