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
EXPECTED_SOURCE = {'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc', 'python3-gevent': 'eb2c46ec7e44b535ec971c5e861f213829215590e157a6bc6ca4a1bfbc8b3061', 'libkf6konq7': '6c03f02ae9013ff29d8a1072b997786b0ad28776e9896e3dc7a86bec97a25438', 'libkf6konqsettings7': 'a0d216ac8f59baa2d7509ea918c239ade486c4adcdde972851e330b50b69033d', 'python3-text-unidecode': '4cff1c8f562a444aadeaff16289473591bfb3c9f2dbeaa1fc83dc351caf9b45c', 'libfuture-perl': '9a7024944ff46dcac2fee8a1608e29ea98e42c0c51e1c4ed2d895b7df25d84c9', 'opencv-data': 'abdc95a0d7f2b0678e3dbce2c613baa12b21d40d53bf1c50043c7795669f913a', 'fuseiso': 'e52999a0928c4fe143c819631265e0c3cd0cd9208e5a275e26ab1a1238817f40', 'libfreezethaw-perl': '5fb25c39ab0011e56710e133d7c0ed85c9f61bbc6845cb3f1d3e31819c1bc75b'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3-cycler': ['Sammansättningsbar iterator för namngivna argument (Python 3)', ['När man använder matplotlib och ritar fler än en linje vill man ofta växla mellan en eller flera ritstilar, men ritlogiken kan snabbt bli mycket komplicerad.', "För att lösa detta och enkelt kunna växla mellan godtyckliga 'kwargs' utvecklades klassen `Cycler`, en sammansättningsbar iterator för namngivna argument.", 'Detta paket innehåller Python 3-versionen av Cycler.']], 'python3-gevent': ['Korutinsbaserat nätverksbibliotek för Python', ['gevent använder greenlet för att tillhandahålla ett synkront API på hög nivå ovanpå libevents händelseslinga.']], 'libkf6konq7': ['Kärnbibliotek för Konqueror', ['Konqueror är KDE:s webbläsare och en avancerad filhanterare.', 'Detta paket innehåller vissa kärnfunktioner i Konqueror som tidigare delades med andra KDE-program. Det används för närvarande bara av Konqueror.']], 'libkf6konqsettings7': ['Bibliotek för hantering av inställningar i Konqueror', ['Konqueror är KDE:s webbläsare och en avancerad filhanterare.', 'Detta paket innehåller funktionerna för hantering av inställningar i Konqueror.']], 'python3-text-unidecode': ['Enkel Python-portning av Perl-biblioteket Text::Unidecode (Python 3)', ['Detta bibliotek är ett alternativ till andra Python-portningar av Text::Unidecode (unidecode och isounidecode). unidecode (tillgängligt i Debian som python3-unidecode) har GPL-licens. isounidecode använder för mycket minne och hade inte heller stöd för Python 3 när text-unidecode skapades.', 'Detta paket innehåller Python 3-versionen av biblioteket.']], 'libfuture-perl': ['Modul för operationer som inväntar slutförande', ['Ett Future-objekt representerar en operation som pågår eller nyligen har slutförts. Det kan användas på flera sätt för att styra flöde, data och fel i ett asynkront program.', 'Vissa futures representerar en enda operation och markeras uttryckligen som klara genom anrop till metoderna done eller fail. Dessa kallas här ”bladfutures” och returneras av konstruktorn new.', 'Andra futures representerar en samling deluppgifter och markeras implicit som klara beroende på hur de ingående objekten behöver vara klara. Dessa kallas ”beroende futures” och returneras av de olika konstruktorerna wait_* och need_*.', 'Tanken är att biblioteksfunktioner som utför asynkrona operationer ska använda Future-objekt för att representera pågående arbete och låta anropsprogrammen styra eller vänta på att arbetet slutförs. Implementationen och användaren av ett sådant gränssnitt behöver ofta använda olika metoder i klassen. Metoderna nedan dokumenteras i två avsnitt, med dem som är av intresse för respektive sida av gränssnittet.']], 'opencv-data': ['Utvecklingsdata för OpenCV', ['Detta paket innehåller några arkitekturoberoende filer som är användbara vid utveckling med OpenCV.', 'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intels Image Processing Library) och kan använda IPP (Intels Integrated Performance Primitives), om det finns, för bättre prestanda.', 'OpenCV tillhandahåller portabla lågnivådatatyper och operatorer samt funktioner på hög nivå för videoinhämtning, bildbehandling och bildanalys, strukturanalys, rörelseanalys och objektspårning, objektrekognition, kamerakalibrering och 3D-rekonstruktion.']], 'fuseiso': ['FUSE-modul för montering av ISO-filsystemavbildningar', ['Detta paket tillhandahåller en modul för att montera ISO-filsystemavbildningar med FUSE.', 'Med FUSE är det möjligt att implementera ett fullt fungerande filsystem i ett användarlandsprogram. Det kan även montera enspåriga .BIN-, .MDF-, .IMG- och .NRG-avbildningar.']], 'libfreezethaw-perl': ['Modul för serialisering och deserialisering av Perl-datastrukturer', ['FreezeThaw är en Perl-modul som är utformad för att omvandla data till och från ett serialiserat strängformat som lämpar sig för att spara till och läsa från beständig lagring. Den kan hantera objekt, cirkulära listor och upprepade förekomster av samma referens.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
