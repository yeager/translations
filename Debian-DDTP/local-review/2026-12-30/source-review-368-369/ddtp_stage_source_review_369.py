#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 369."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-369.json'
SOURCE_HASH='7b803843610b7df16edfe176cc81fe021ce892c7ff227243781d779f73d0bf57'
REVIEW={'libgenders0': ('C-bibliotek för att tolka och fråga en genders-databas', ['Genders är en statisk databas för klusterkonfiguration som används för konfigurationshantering av kluster. Den används av en mängd verktyg och skript för att hantera stora kluster. Genders-databasen replikeras vanligen på varje nod i klustret. Den beskriver klustrets layout och konfiguration så att verktyg och skript kan upptäcka skillnader mellan klusternoder. Genom att samla denna information i en ren textfil blir det möjligt att ändra ett klusters konfiguration genom att bara ändra en fil.'], 'Compared cluster configuration and replication.'), 'libclang-dev': ('Clang-bibliotek – utvecklingspaket', ['Clang-projektet tillhandahåller en frontände för LLVM-kompilatorn för C, C++, Objective C och Objective C++. Målet är att erbjuda en ersättare för GNU Compiler Collection (GCC).', 'Clang implementerar hela ISO C++-standarderna från 1998, 11, 14 och 17 och ger även stöd för större delen av C++20.', 'Detta är ett beroendepaket som tillhandahåller standardbiblioteken och huvudfilerna för libclang.'], 'Compared language standards and headers.')}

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
