#!/usr/bin/env python3
"""Replace flagged batch 528 drafts after comparison with the English source."""
import fcntl, hashlib, json, os, shutil, subprocess, sys, tempfile, textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_package_flags import blocked_revisions

ROOT=Path(__file__).resolve().parent
TEXT={'libsfcgal2': ('Bibliotek för 3D-operationer enligt ISO 19107:2013 och OGC SFA 1.2', ' SFCGAL är ett omslagsbibliotek för CGAL i C++ med stöd för ISO 19107:2013\n och OGC Simple Features Access 1.2 för 3D-operationer.\n .\n SFCGAL tillhandahåller standardenliga geometrityper och operationer som\n kan nås via dess C- eller C++-gränssnitt. PostGIS använder C-gränssnittet\n för att göra vissa av SFCGAL:s funktioner tillgängliga i rumsliga\n databaser, se PostGIS-handboken.\n .\n Detta paket tillhandahåller det delade biblioteket.', 'Compared the standards, APIs and PostGIS integration.'), 'python3-accessible-pygments': ('Tillgängliga teman för Pygments', ' Detta paket innehåller en samling tillgängliga teman för Pygments\n baserade på olika källor. Det kompletterar python3-pygments med teman\n som stöder tillgänglighet.', 'Preserved Pygments and package names.'), 'libvamp-hostsdk3t64': ('Hjälpbibliotek för Vamp-värdprogram skrivna i C++', ' Vamp är ett system för insticksmoduler som bearbetar ljud och extraherar\n beskrivande information ur ljuddata. De kallas vanligen insticksmoduler\n för ljudanalys eller extraktion av ljudegenskaper.\n .\n Detta bibliotek innehåller användbara klasser för att använda\n Vamp-insticksmoduler från värdprogram skrivna i C++.', 'Treated Vamp as the product name and distinguished hosts from plugins.'), 'liborc-0.4-dev-bin': ('Biblioteket Orcs kompilator för optimerade inre loopar (utvecklingsverktyg)', ' Orc är ett bibliotek och en uppsättning verktyg för att kompilera och\n köra mycket enkla program som arbetar på arrayer av data. Det så kallade\n språket är ett generiskt assemblerspråk som återger många av de funktioner\n som finns i SIMD-arkitekturer, däribland mättad addition och subtraktion\n samt många aritmetiska operationer.\n .\n Detta paket innehåller utvecklingsverktygen och bör inte installeras\n direkt.', 'Compared compilation, arrays, SIMD and saturated arithmetic.'), 'ntsync-autoload': ('Läs in ntsync-kärnmodulen vid start', ' Detta paket konfigurerar systemet så att modulen ntsync läses in vid\n start. Modulen implementerar Windows NT:s synkroniseringsprimitiver för\n kompatibilitetslager som Wine och Proton.\n .\n Paketet kräver en kärna som körs och tillhandahåller modulen ntsync.', 'Corrected synchronization primitives and running kernel.'), 'supertux-data': ('Datafiler för SuperTux', ' SuperTux är ett klassiskt tvådimensionellt plattformsspel med sidoskrollning\n och hopp, i samma stil som de ursprungliga SuperMario-spelen. Du spelar\n pingvinen Tux, som måste rädda Penny från den onde Nolok.\n .\n Detta paket innehåller de datafiler som SuperTux behöver.', 'Compared game genre, characters and data package.'), 'libima-dbi-perl': ('Modul för cachelagring och organisering av databasanslutningar', ' Ima::DBI försöker organisera och underlätta cachelagring och effektivare\n användning av databasanslutningar och satshandtag.\n .\n En sak som kan vara besvärlig när man skriver stora program med DBI är\n att se till att samma databas inte har flera öppna handtag. En annan\n fråga är den något slösaktiga följden prepare/execute/finish som\n användarna brukar gå igenom.\n .\n De nya metoderna DBI->connect_cached och DBI->prepare_cached hjälper\n mycket, men man måste fortfarande skicka runt global information om\n datakällan, användarnamnet och lösenordet.\n .\n Efter ett tag fick författaren därför ett litet bibliotek med hjälprutiner\n och tekniker för DBI. Ima::DBI är kulmen på allt detta, samlat i en\n trevlig (?), ren (?) klass som man kan ärva från.', 'Compared statement handles, cached methods and inheritance.'), 'r-cran-threejs': ('Interaktiva 3D-spridningsdiagram, nätverk och glober i GNU R', ' Detta paket tillhandahåller ett GNU R-gränssnitt till\n visualiseringsbiblioteket three.js för att skapa interaktiva\n 3D-spridningsdiagram, nätverksdiagram och glober.\n Se https://threejs.org.', 'Corrected scatter plots and the three.js name.'), 'r-cran-ncdfgeom': ('Geometri och tidsserier i NetCDF-format', ' Verktyg för att skapa tidsserie- och geometrifiler i NetCDF-format.', 'Compared geometry, time series and file format.')}

def main():
 batch=ROOT/'DDTP-archive-yeager-reviewed-734.json'
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  assert not batch.exists()
  old={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-528.json').read_text())}
  journal=[json.loads(l) for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
  blocked=blocked_revisions()
  rows=[]
  for n,(short,long,note) in TEXT.items():
   r=old[n]; digest=candidate_sha(r)
   assert (n,r['source_sha256'],digest) in blocked
   assert not any(j['package']==n and j.get('candidate_sha256')==digest and j['status'] in ('attempt_started','saved_verified') for j in journal)
   row=dict(r,candidate_short=short,candidate_long=long,review_stage='yeager_local',
       review_note=note,language_checked=True,second_pass_checked=False,advisory_only=True)
   validate(row)
   assert not structure_issues(row['original_long'],row['candidate_long'])
   assert not issues(row)
   rows.append(row)
  with tempfile.TemporaryDirectory() as tmp:
   stage=Path(tmp)/batch.name
   write_json(stage,rows)
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
   qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
   assert qa['batch_sha256']==hashlib.sha256(stage.read_bytes()).hexdigest()
   assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
   with (ROOT/'.ddtp-independent-evidence.lock').open('a') as elock:
    fcntl.flock(elock,fcntl.LOCK_EX)
    ep=ROOT/'DDTP-separate-language-reviews.json'
    ev=json.loads(ep.read_text())
    for r in rows:
     prev=next(e for e in ev if e['package']==r['package'])
     assert prev['candidate_sha256']==candidate_sha(old[r['package']])
     with (ROOT/'DDTP-language-review-replacements.jsonl').open('a') as history:
      history.write(json.dumps(prev,ensure_ascii=False)+'\n')
     prev.update(batch=batch.name,candidate_sha256=candidate_sha(r),
       review_method='local_assistant_source_comparison',review_note=r['review_note'])
    write_json(ep,ev)
    for p in [x for x in Path(tmp).iterdir() if x!=stage]+[stage]:
     fd,temp=tempfile.mkstemp(dir=ROOT,prefix='.'+p.name+'.')
     os.close(fd);shutil.copyfile(p,temp);os.replace(temp,ROOT/p.name)
 print('Staged',len(rows),'corrected translations')
if __name__=='__main__':main()
