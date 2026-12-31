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
EXPECTED_SOURCE = {'rcs': '8e05e7aafa19869023df4195d13feaa342f080bdba00879c270392ae717227c0', 'libexif-dev': '4362dd02d99acbd5f5bcada1544b0ba37aa614cd87b0f8b504863acd0bfa28a5', 'python3-spyder-kernels': '34896291e288e4832f2345fcd4ebbc05374ebe1c8d81d477aca10aaf127f9c03', 'package-update-indicator': '730896efe47400c0df91ad1452646f8a8d88331cc7b32f3b5a2566ec0445d08e', 'python3-munkres': '837dac55568ad839306c1a2c475c1bc4ceae70e98795459d687276a6df17c806', 'python3-pytoolconfig': '303f9afd9f562fd51cf0e59249d8c3344a3afb5e2bc8875130dcf7d9e093e5e5', 'python3-rope': '59f94ca8b69bf4aa80d075b8de3cd18a2be09a52b159e1bd7f5f6a9175205f43', 'libspatialindex8': '246dafd19e19d8c7c781724099784bae7ea23ed2c9f1c1919f8a48d6d44d71de', 'php-masterminds-html5': '2aa7f9c6f184f2cb3294807faf072d7281e87c01626be022be6085ab6ad4cb8c'}  # gitleaks:allow (public source hashes)
TEXT = {'rcs': ['GNU:s system för revisionshantering', ['Revision Control System (RCS) hanterar flera revisioner av filer. RCS automatiserar lagring, hämtning, loggning, identifiering och sammanslagning av revisioner. RCS är användbart för text som revideras ofta, till exempel program, dokumentation, grafik, artiklar och formulärbrev.', 'Obs! Detta paket innehåller vissa kommandon för allmänt bruk (som merge och ident) som kan användas av andra program som installerats på systemet.']], 'libexif-dev': ['Bibliotek för att tolka EXIF-filer (utvecklingsfiler)', ['De flesta digitalkameror skapar EXIF-filer, som är JPEG-filer med extra taggar som innehåller information om bilden. EXIF-biblioteket gör det möjligt att tolka en EXIF-fil och läsa data från dessa taggar.', 'Detta paket innehåller utvecklingsfilerna.']], 'python3-spyder-kernels': ['Jupyter-kärnor för Spyders konsol – Python 3', ['Jupyter-kärnor för Spyders konsol.', 'Detta paket tillhandahåller modulerna för Python 3.']], 'package-update-indicator': ['Meddela om tillgängliga programuppdateringar', ['Detta lilla verktyg söker regelbundet efter programuppdateringar och meddelar användaren om tillgängliga uppdateringar via skrivbordsaviseringar och antingen en statusikon eller en ikon i systembrickan.', 'Det är främst avsett för skrivbord som saknar den här funktionen, till exempel Xfce.']], 'python3-munkres': ['Munkres-algoritmen för tilldelningsproblemet – Python 3-bibliotek', ['Modulen Munkres tillhandahåller en implementation av Munkres-algoritmen (även kallad den ungerska algoritmen eller Kuhn-Munkres-algoritmen), som är användbar för att lösa tilldelningsproblemet.', 'Tilldelningsproblemet:\nLåt C vara en n×n-matris som representerar kostnaderna för var och en av n arbetare att utföra något av n jobb. Tilldelningsproblemet består i att tilldela jobb till arbetare på ett sätt som minimerar den totala kostnaden.', 'Detta paket innehåller modulen munkres för Python 3.x.']], 'python3-pytoolconfig': ['Konfigurationsbibliotek för Python-verktyg', ['Målet med detta projekt är att hantera konfiguration för Python-verktyg, som black och rope, och lägga till stöd för en konfigurationsfil av typen pyproject.toml.']], 'python3-rope': ['Bibliotek för refaktorisering i Python 3', ['Rope är ett Python-bibliotek för refaktorisering som kan användas med flera redigerare och utvecklingsmiljöer. Det tillhandahåller många refaktoriseringsåtgärder och former av kodstöd som automatisk komplettering och åtkomst till dokumentation. För att använda refaktorisering i arkiv för Mercurial, Git och SVN måste de rekommenderade paketen installeras. Se projektets hemsida för en fullständig lista över funktioner.', 'Detta tillhandahåller Python 3-versionen av biblioteket.']], 'libspatialindex8': ['Allmänt ramverk för att utveckla rumsliga index', ['Spatialindex är ett C++-bibliotek som tillhandahåller ett ramverk för utveckling av rumsliga index. Det definierar för närvarande generella gränssnitt, tillhandahåller enkla lagringshanterare för primärminne och disk samt en robust implementation av R*-träd, MVR-träd och TPR-träd.', 'Detta paket innehåller det delade biblioteket SpatialIndex.']], 'php-masterminds-html5': ['HTML5-tolk och serialiserare', ['HTML5 är en standardenlig HTML5-tolk och skrivare.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
