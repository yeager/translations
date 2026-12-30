#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 397."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-397.json'
SOURCE_HASH='8dd5a44311120e7514f6f8b18315d0f05c4891a473661618e7177dfcc5984fe5'
REVIEW={'libbtrfsutil1t64': ('Btrfs-verktyg för kontrollsummor och kopiering vid skrivning – bibliotek', ['Btrfs är ett filsystem med kopiering vid skrivning för Linux som syftar till att implementera avancerade funktioner med fokus på feltolerans, reparation och enkel administration.', 'Detta paket innehåller det delade biblioteket med användarrymdskod libbtrfsutil.'], 'Compared filesystem features and library.'), 'blinken': ('KDE-version av det elektroniska minnesspelet Simon', ['Blinken bygger på ett elektroniskt spel som släpptes 1978 och utmanar spelarna att minnas allt längre sekvenser. På enhetens framsida finns 4 olikfärgade knappar, var och en med sitt eget särskilda ljud. Knapparna tänds slumpmässigt och skapar en sekvens som spelaren sedan måste minnas. Om spelaren lyckas minnas ljussekvensen i rätt ordning går spelaren vidare till nästa nivå, där en identisk sekvens med ett extra steg visas.', 'Detta paket ingår i KDE:s utbildningsmodul.'], 'Compared game history, button count and progression.')}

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
