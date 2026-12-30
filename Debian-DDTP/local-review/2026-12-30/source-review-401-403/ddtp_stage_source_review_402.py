#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 402."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-402.json'
SOURCE_HASH='f770e7a8bfc6411abb83a544395f60d67a9060d4640e40c619cac9f6e857f971'
REVIEW={'mariadb-plugin-oqgraph': ('OQGraph-lagringsmotor för MariaDB-servern', ['OQGraph-motorn är ett beräkningsinsticksprogram för att enkelt hantera hierarkier (träd) och grafer (vän till vän med mera) via standard-SQL. Detta paket innehåller OQGraph-insticksprogrammet för MariaDB-servern.'], 'Compared graphs and SQL.'), 'opencpn-data': ('Sjökorts- och marin GPS-navigering med öppen källkod (data)', ['Ett sjökorts- och navigeringsprogram för användning under färd eller som planeringsverktyg. Som standard stöder det raster- och vektorformat som BSB och S63. Många andra format stöds genom insticksmoduler. Andra insticksmoduler ger stöd för exempelvis AIS, radar och väderkartor. Programmet har språkstöd för över 20 språk.', 'Det har utvecklats av ett team aktiva seglare som använder verkliga förhållanden för att testa och förfina programmet.', 'Detta paket innehåller arkitekturoberoende datafiler.'], 'Compared navigation formats, plugins and data.')}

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
