#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 381."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-381.json'
SOURCE_HASH='b1a7fb24aaff3e701a56adbb0e464db3afd71f32c4e844da5a294139cc167b67'
REVIEW={'asterisk-mysql': ('Stöd för MySQL-databasprotokollet för Asterisk PBX', ['Asterisk är en telefonväxel (PBX) och verktygslåda för telefoni med öppen källkod.', 'Detta paket ger stöd för att använda en MySQL-databas för att lagra konfiguration och samtalsuppgifter och ger även allmän åtkomst till databasen från nummerplanen.', 'För mer information om Asterisk PBX, se paketet Asterisk.'], 'Compared MySQL storage and dialplan access.')}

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
