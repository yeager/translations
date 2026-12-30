#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 332."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-332.json'
SOURCE_HASH='3d7deefdd86411fe5461d57324a67d05a0517e7e46f5fdea0a786fbd95214cfc'
REVIEW={'zsync': ('Klientimplementation av rsync-algoritmen', ['zsync är ett program för filöverföring som hämtar filer från fjärranslutna webbservrar. Om en tidigare version av en fil finns lokalt hämtar zsync endast ändrade delar och minimerar därmed datamängden. Algoritmen är densamma som i rsync(1), men zsync kräver ingen serverprogramvara (utöver en webbserver) och inte heller skalåtkomst. I stället används en kontrollfil (.zsync-fil) som beskriver filen som ska hämtas och som används för att avgöra vilka block som behövs. Den skapas en gång på servern (och inte för varje begäran) och ligger bredvid själva filen som ska hämtas.'], 'Compared transfer algorithm, control file and server requirements.')}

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
