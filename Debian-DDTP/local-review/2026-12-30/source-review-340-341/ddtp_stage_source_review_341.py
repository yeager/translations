#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 341."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-341.json'
SOURCE_HASH='4fe5232870e297360222516da53d2f8532bfcbef2305a2967d8b536145062664'
REVIEW={'libxkbcommon-x11-dev': ('Bibliotek för att skapa tangentkartor med XKB X11-protokollet – utvecklingsfiler', ['Detta paket tillhandahåller ett tilläggsbibliotek kallat xkbcommon-x11 med stöd för att skapa tangentkartor med XKB X11-protokollet genom att fråga X-servern direkt.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket som finns i libxkbcommon-x11-0. Den som inte utvecklar program har troligen liten nytta av detta paket.', 'Mer information om X.Org finns på\n<URL:http://www.X.org>', 'Denna modul finns på\nhttps://github.com/xkbcommon/libxkbcommon.git'], 'Compared package references and URLs.')}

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
