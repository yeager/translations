#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 294."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-294.json'
SOURCE_HASH='edafd4d52f2b544f8b5f3490534eb179dbbc8e191da164691c7fbf9cd1900b2b'
REVIEW={'libmikmod-dev': ('Portabelt ljudbibliotek – utvecklingsfiler', ['Detta bibliotek kan spela upp både ljudsamplingar och modulfiler och skrevs ursprungligen av Jean-Paul Mikkers (MikMak) för DOS. Det har sedan dess bearbetats av många och körs nu på många Unix-varianter.', 'Det stöder OSS-, ALSA-, SDL- och PulseAudio-utmatning och kan även skriva till disk i råformat, WAV och AIFF.', 'Format som stöds är bland annat mod, stm, s3m, mtm, xm och it.', 'Detta paket innehåller de symboliska länkar, huvudfiler och objektfiler som behövs för att kompilera och länka program som använder libmikmod.'], 'Compared audio formats, backends and development files.')}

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
