#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'libcolamd3': 'bc96ee9f716e089f3fb27480675dc6dfc207c204f4b393ca6e07d945bf7e02ee', 'extrepo': '4c16218593f2c6bc16e4cb4f8ddf9075b627831b3bec60549a392d8fb52874a3', 'libcddb2': '1fdd97df0b8703e380c1f79205888057a79d0b5d254f927f3a0e759475168e02', 'libkf5waylandserver5': '0fdd39eba620285c4937d8112b758cb069d838d468e07301d2740086cf4e0665', 'libsyn123-0t64': '8722ad8244820327d0e3f009b7ec18dd832e5e32a6720f826d2a20713a32b55e', 'libgegl-common': '63079918cd58f0ce9747379203025879d8f1330ab13ec972ee35ae83904f426e', 'libid3-3.8.3v5': '3feebe3999957f07c1b0a3c0431872e04e61e20d61f05458cf1c621ae74d8b18', 'libspatialindex-dev': 'e1a46ddbdac59a00ecc505a0202346ce48d10276220e6f14895a134fdbe82a84', 'grass-doc': 'bc4f2e2aaa235d2195f88c8907103346fe2e7b765cb0593b4a6a219eaf8db844', 'python3-ewmh': 'eea649923afc9a76d32ee1343bf2900e095b74cad81d212a22c58ab4b492c591'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libcolamd3': ['Bibliotek för ungefärlig minsta grad-ordning av kolumner i glesa matriser', ['SuiteSparse är en samling bibliotek för beräkningar med glesa matriser.', "Biblioteket COLAMD implementerar algoritmen ”COLumn Approximate Minimum Degree ordering”. Det beräknar en permutationsvektor P så att LU-faktoriseringen av A (:,P) tenderar att bli glesare än den av A. Cholesky-faktoriseringen av (A (:,P))'*(A (:,P)) tenderar också att bli glesare än den av A'*A."]], 'extrepo': ['Hanterare för externa paketförråd', ['Externa paketförråd är ytterligare förråd för programvarupaket som inte underhålls av Debian. Före extrepo brukade de som underhöll sådana förråd föreslå att man hämtade och körde ett osignerat skalskript som root eller hämtade och installerade deras osignerade paket, vilket är olämpligt ur säkerhetssynpunkt.', 'Paketet extrepo försöker åtgärda detta genom att tillhandahålla en kurerad lista över externa paketförråd som kan aktiveras med ett enkelt kommando. Osignerade skript kan därmed ersättas med ett enkelt ”extrepo enable example.com_repo”.', 'Observera dock att även om förråden är kurerade och förråd med skadligt innehåll tas bort och/eller inaktiveras när de upptäcks, lämnar Debianprojektet ingen garanti för säkerheten eller kvaliteten hos programvaran i dessa tredjepartsförråd.']], 'libcddb2': ['Bibliotek för åtkomst till CDDB-data – körmiljöfiler', ['libcddb är ett C-bibliotek för att komma åt data om ljud-CD-skivor på en CDDB-server.', 'Det gör det möjligt att söka i databasen efter matchande CD-skivor, hämta detaljerad information om en skiva och lägga till nya skivposter i databasen. Det stöder både det särskilda CDDB-protokollet och tunnling av frågan över HTTP. HTTP-proxy stöds. Det har också ett cachesystem.', 'Detta paket innehåller körmiljöbiblioteket som behövs för att köra program som använder libcddb.']], 'libkf5waylandserver5': ['Qt-omslag för Wayland-biblioteken', ['KWayland tillhandahåller ett serverbiblioteksomslag i Qt-stil för Wayland-biblioteken.', 'Detta är Qt 5-bygget av kwayland.']], 'libsyn123-0t64': ['Ljudavkodare för MPEG lager 1/2/3 (delat bibliotek för libsyn123)', ['mpg123 är en realtidsuppspelare och avkodare för MPEG 1.0/2.0/2.5-ljud i lager 1, 2 och 3 (MPEG 1.0 lager 3 kallas också MP3).', 'Detta paket innehåller det delade biblioteket syn123.']], 'libgegl-common': ['Generiskt grafikbibliotek – gemensamma filer', ['GEGL (Generic Graphics Library) är ett grafbaserat ramverk för bildbehandling.', 'GEGL:s ursprungliga utformning gjordes för att tillgodose GIMPs behov av en ny kärna för bildsammansättning och bildbehandling. Kärnan utformas för att ha minimala beroenden och ett enkelt, väldefinierat API.', 'Detta paket innehåller gemensamma datafiler och översättningar.']], 'libid3-3.8.3v5': ['Bibliotek för hantering av ID3v1- och ID3v2-taggar', ['Detta paket tillhandahåller ett programbibliotek för hantering av ID3v1- och ID3v2-taggar. Det ger programutvecklare ett praktiskt gränssnitt för att lägga till stöd för standardenlig ID3v1/2-taggning i sina program. Funktionerna omfattar identifiering av giltiga taggar, automatisk storlekskonvertering, (om)synkronisering av taggramar, komprimering och dekomprimering av taggar utan avbrott samt valfri utfyllnad.']], 'libspatialindex-dev': ['Allmänt ramverk för utveckling av rumsliga index – utvecklingsfiler', ['Spatialindex är ett C++-bibliotek som tillhandahåller ett ramverk för att utveckla rumsliga index. Det definierar för närvarande generiska gränssnitt, tillhandahåller enkla lagringshanterare för primärminne och disk samt en robust implementation av R*-träd, MVR-träd och TPR-träd.', 'Detta paket innehåller utvecklingsfilerna för att bygga tredjepartsprogram.']], 'grass-doc': ['Användardokumentation för GRASS GIS', ['GRASS är ett geografiskt informationssystem (GIS) som används för hantering och analys av geospatiala data, bildbehandling, framställning av grafik och kartor, rumslig modellering och visualisering. GRASS används för närvarande i akademiska och kommersiella sammanhang världen över, liksom av många myndigheter och miljökonsultföretag.', 'Detta paket innehåller HTML-dokumentation för GRASS-systemet.']], 'python3-ewmh': ['Python-gränssnitt till EWMH-kompatibla fönsterhanterare (Python 3)', ['python-ewmh är en helt Pythonbaserad implementation av EWMH-protokollet (Extended Window Manager Hints), som kan användas för att fråga och styra EWMH-kompatibla fönsterhanterare.', 'Detta paket installerar biblioteket för Python 3.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
