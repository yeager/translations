#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 329."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-329.json'
SOURCE_HASH='bad05b9d3114d8c87433282426104a37eb0295bc498bca8ab05af8366264c234'
REVIEW={'maxima-doc': ('Datoralgebrasystem – dokumentation', ['Maxima är ett helt symboliskt beräkningsprogram. Det har omfattande funktioner för symbolisk bearbetning av polynom, matriser och rationella funktioner, integration, Todd-Coxeter-metoder för analys av ändliga grupper, grafritning och flyttalsberäkningar med multipel precision. Det har en symbolisk källkodsfelsökare för maxima-kod. Maxima bygger på det ursprungliga Macsyma som utvecklades vid MIT på 1970-talet. Det är mycket tillförlitligt, har bra skräpsamling och inga minnesläckor. Det levereras med hundratals självtester.', 'Detta paket innehåller merparten av dokumentationen.'], 'Compared symbolic capabilities and documentation.'), 'mariadb-plugin-rocksdb': ('RocksDB-lagringsmotor för MariaDB-servern', ['RocksDB-lagringsmotorn är en högpresterande lagringsmotor som syftar till att maximera lagringseffektiviteten och samtidigt behålla prestanda liknande InnoDB:s. Detta paket innehåller RocksDB-insticksmodulen för MariaDB-servern.'], 'Compared storage engine and performance.'), 'mpich': ('Implementation av MPI-standarden för meddelandeöverföring', ['MPICH är en högpresterande och brett portabel implementation av MPI-4.1-standarden från Argonne National Laboratory. Det stöder effektivt olika beräknings- och kommunikationsplattformar, däribland vanliga kluster, SMP-system, massivt parallella system och höghastighetsnätverk. Denna utgåva har alla funktioner och egenskaper som krävs av MPI 4.1-standarden, med undantag för stöd för det portabla I/O-formatet "external32" och användardefinierade datarepresentationer för I/O.', 'Detta paket innehåller de programbinärfiler som behövs för att köra MPICH-program.'], 'Compared MPI version, platforms and exceptions.')}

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
