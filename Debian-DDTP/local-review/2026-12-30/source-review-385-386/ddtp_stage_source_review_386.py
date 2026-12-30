#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 386."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-386.json'
SOURCE_HASH='cb167c97354ca8719deeee8846605c2f91247fb5f0c597fa02fa27db11521db0'
REVIEW={'streamlink': ('CLI för att hämta videoströmmar från webbplatser till en videospelare', ['Streamlink är ett kommandoradsverktyg (CLI) som leder videoströmmar från olika tjänster till en videospelare, såsom VLC. Streamlinks främsta syfte är att undvika resurskrävande och ooptimerade webbplatser och samtidigt låta användaren ta del av olika strömmade innehåll.', 'Streamlink är en förgrening av Livestreamer-projektet.', 'Överväg att donera eller betala för prenumerationstjänster när de finns för det innehåll du använder och uppskattar.'], 'Compared streaming purpose and project origin.')}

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
