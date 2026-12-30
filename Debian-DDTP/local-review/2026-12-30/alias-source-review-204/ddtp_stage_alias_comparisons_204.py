#!/usr/bin/env python3
"""Stage the two source-compared alias revisions in checkpoint 204."""
import fcntl
import hashlib
import json
import time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE = ROOT / 'DDTP-alias-reviewed-source-204.json'
SOURCE_HASH = 'd71cc68e3c7dbb47010f2c1b7472809fa04cdedfcffa520e494d54eb4faff44a'
NOTES = {
 'qml-module-org-kde-qqc2desktopstyle': 'Qt Quick Controls 2, QML, QQC2 och Plasma är bevarade. Standardanvändning i QQC2-baserade appar framgår.',
 'qml-module-org-kde-draganddrop': 'Integrationen mellan QML och KDE samt funktionen dra och släpp i QML återges.',
}
REPLACEMENTS = {
 'qml-module-org-kde-qqc2desktopstyle': ['En liten stil skriven i QML för QtQuickControls2, avsedd att användas som standard i QQC2-baserade appar på Plasma-skrivbordet.'],
 'qml-module-org-kde-draganddrop': ['Tillhandahåller funktioner för att dra och släppa i QML.'],
}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in NOTES or name in staged: continue
   if name in REPLACEMENTS: raw=dict(raw,local_paragraphs=REPLACEMENTS[name])
   row=draft(raw)
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+NOTES[name],
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs: append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__': main()
