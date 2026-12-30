#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 374."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-374.json'
SOURCE_HASH='c837ed5364cad772dd653d2fc85cb1de3f6230e943c4ee898e71940524e77de3'
REVIEW={'ddrutility': ('Verktyg för dataåterställning med GNU ddrescue', ['Det är tänkt som ett komplement till gnuddrescue. Det är en uppsättning LINUX-baserade verktyg som hjälper till med dataåterställning. Verktygen kan hitta vilka filer som hör till skadade sektorer med hjälp av en ddrescue-loggfil, hitta filer som hör till skadade sektorer på NTFS, skapa en domänloggfil för ddrescue för att bara återställa den använda delen av en NTFS-partition, skapa en domänloggfil för ddrescue för att fokusera på återställning av MFT på en NTFS-partition och utföra vissa avancerade diskläsningsfunktioner.'], 'Compared recovery and NTFS domain log features.'), 'yadm': ('Yet Another Dotfiles Manager', ['yadm är ett verktyg för att hantera konfigurationsfiler vars namn börjar med punkt och har 3 huvudfunktioner. Det hanterar filer på flera system med ett enda Git-arkiv. Det gör det möjligt att använda alternativa filer på ett visst operativsystem eller en viss värd. Det erbjuder en metod för att kryptera konfidentiella data så att de kan lagras säkert i arkivet.'], 'Compared all three features.')}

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
