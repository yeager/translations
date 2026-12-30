#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 388."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-388.json'
SOURCE_HASH='869a51c6ce95cfa8c9937a73c4ff93b785eb9c75c3ce4722b177340dbe7017a2'
REVIEW={'ustreamer': ('Lättviktig och snabb MJPG-HTTP-strömmare', ['µStreamer är en lättviktig och mycket snabb server för att strömma MJPG-video från valfri V4L2-enhet till nätverket. Alla nya webbläsare har inbyggt stöd för detta videoformat, liksom de flesta videospelare såsom mplayer och VLC. µStreamer ingår i Pi-KVM-projektet och är utformat för att strömma VGA- och HDMI-skärmbildsdata från maskinvaran med högsta möjliga upplösning och bildfrekvens (FPS).'], 'Compared video formats and Pi-KVM purpose.')}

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
