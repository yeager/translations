#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 394."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-394.json'
SOURCE_HASH='f5080fdde3b4e30a7dc9b259ae629328193ba49ef07da991f2b2ae357a26d853'
REVIEW={'libmrm4': ('Motif – MRM (Motif Resource Manager), delat bibliotek', ['Motif är branschens standardverktygslåda för grafiska gränssnittskomponenter (GUI) för *NIX.', 'Detta paket innehåller det delade biblioteket MRM (Motif Resource Manager).'], 'Compared Motif and MRM.'), 'libuil4': ('Motif – UIL (User Interface Language), delat bibliotek', ['Motif är branschens standardverktygslåda för grafiska gränssnittskomponenter (GUI) för *NIX.', 'Detta paket innehåller det delade biblioteket UIL (User Interface Language).'], 'Compared Motif and UIL.')}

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
