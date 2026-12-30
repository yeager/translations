#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 361."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-361.json'
SOURCE_HASH='1350f245e9335ec642585942115e55575c071fa284da11891f217a9458f87521'
REVIEW={'jc': ('JSON-utdata från kommandoradsverktyg (CLI)', ['jc omvandlar utdata från många kommandoradsverktyg (CLI) och filtyper till JSON för enklare tolkning i skript. Detta möjliggör fortsatt kommandoradsbearbetning av utdata genom att koppla samman kommandon med rör.'], 'Compared JSON conversion and pipes.'), 'fonts-culmus-fancy': ('Dekorativa hebreiska typsnitt', ['Flera dekorativa hebreiska typsnitt ingår, Anka, ComixNo2, Dorian, Farissol, Gan, Gladia, Hillel, Horev, Journal, Ktav Yad, Lulav, Ozrad och Trashim. Dessa tillkommer utöver grunduppsättningen i baspaketet Culmus.', 'Varianter i TrueType- och OpenType-format ingår.'], 'Compared font names and formats.')}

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
