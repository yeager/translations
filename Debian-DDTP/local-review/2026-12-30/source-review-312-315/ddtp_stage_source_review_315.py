#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 312."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-312.json'
SOURCE_HASH='7f9ef0b5da52619cba0edf79f395614ec1b7a4ee52ba44d57165d14a67d3e269'
REVIEW={'libxkbregistry-dev': ('Bibliotek för att fråga efter tillgängliga RMLVO – utvecklingsfiler', ['Detta paket tillhandahåller ett tilläggsbibliotek med namnet xkbregistry, som används för att fråga efter tillgängliga RMLVO i stället för att tolka evdev.xml direkt.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket i libxkbregistry0. Andra än utvecklare har sannolikt liten nytta av paketet.', 'Mer information om X.Org finns på: <URL:http://www.X.org>', 'Denna modul finns på https://github.com/xkbcommon/libxkbcommon.git'], 'Compared registry, developer files and URLs.')}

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
