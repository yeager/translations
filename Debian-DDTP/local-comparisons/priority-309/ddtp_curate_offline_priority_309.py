#!/usr/bin/env python3
"""Correct eight source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'default-jre': '1b0bacb34aca94700823f4e073bc025f0b3f1e5a297faf613b925b391203a950', 'marco-common': 'f00250cbf5820a89ad7511643ba24447d4c39581732aa9e8f25865435e6c1898', 'libheimbase1t64-heimdal': '5f88a694f4af9ea63170725b93d1a6e96dfe441a9d0c6d832bdfa33354668fd5', 'android-sdk-build-tools': 'c945a9d796d928eebde57daa5e93000291fe29dc2b8987c8d66461407fe32443', 'android-sdk-build-tools-common': 'd31b8ee16382c6a35a30ad0536ee497cda62cb7cd15cbf5423d7389645b85875', 'android-sdk-platform-tools': '7bd1ab8a933785425953f0071d963bc2389b46f18256b3132f48415618bcd56a', 'python3-qtawesome': '25ae6a194d03a8e971b352b7f00d5e7259f1466ddd47edabf4b32865021227e8', 'binutils-mingw-w64-x86-64': 'f02165c0c5658a49017bb8a8043223e409a02bedbb5f1682b6d9443a48b5dd51'}  # gitleaks:allow (public source hashes)
TEXT = {'default-jre': ['Standardkörningsmiljö för Java eller en kompatibel miljö', ['Detta beroendepaket pekar på den körningsmiljö för Java eller den Java-kompatibla körningsmiljö som rekommenderas för denna arkitektur. För s390x är det openjdk-25-jre.']], 'marco-common': ['Lättviktig fönsterhanterare för GTK+ och MATE (gemensamma filer)', ['Marco är en liten fönsterhanterare som använder GTK+ för alla funktioner. Den utvecklas främst för MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'libheimbase1t64-heimdal': ['Heimdal Kerberos – basbibliotek', ['Heimdal är en fri implementation av Kerberos 5 med målet att vara kompatibel med MIT Kerberos.', 'Paketet innehåller basbiblioteket.']], 'android-sdk-build-tools': ['Verktyg för att bygga Android-program', ['Android SDK innehåller en mängd verktyg som hjälper dig att utveckla mobila program för Android-plattformen. Verktygen delas in i tre grupper. SDK-verktyg, plattformsverktyg och byggverktyg.', 'Byggverktygen är en del av Android SDK som krävs för att bygga programkod för Android.', 'Detta paket hämtar Android SDK:s byggverktyg.']], 'android-sdk-build-tools-common': ['Verktyg för att bygga Android-program – gemensamma filer', ['Android SDK innehåller en mängd verktyg som hjälper dig att utveckla mobila program för Android-plattformen. Verktygen delas in i tre grupper. SDK-verktyg, plattformsverktyg och byggverktyg.', 'Byggverktygen är en del av Android SDK som krävs för att bygga programkod för Android.', 'Detta paket tillhandahåller gemensamma filer för Android SDK:s byggverktyg.']], 'android-sdk-platform-tools': ['Verktyg för att arbeta med en Android-plattform', ['Android SDK innehåller en mängd verktyg som hjälper dig att utveckla mobila program för Android-plattformen. Verktygen delas in i tre grupper. SDK-verktyg, plattformsverktyg och byggverktyg.', 'Plattformsverktygen är anpassade för att stödja funktionerna i den senaste Android-plattformen.', 'Detta paket hämtar Android SDK:s plattformsverktyg.']], 'python3-qtawesome': ['Ikonteckensnitt i PyQt- och PySide-program (Python 3)', ['QtAwesome gör ikonteckensnitt som Font Awesome och Elusive Icons tillgängliga i PyQt- och PySide-program.', 'Detta paket tillhandahåller QtAwesome för Python 3. Observera att paketet inte är beroende av någon Qt-verktygslåda för Python, utan använder qtpy. Programmet som använder paketet måste bero på en lämplig verktygslåda och vid behov ställa in QT_API. Se dokumentationen för python3-qtpy. För PyQt5 används python3-pyqt5, för PyQt6 python3-pyqt6 och för PySide 6 python3-pyside6.qtcore, python3-pyside6.qtgui, python3-pyside6.qtopengl och python3-pyside6.qtwidgets.']], 'binutils-mingw-w64-x86-64': ['Binutils för korsutveckling för Win64 (x64) med MinGW-w64', ['MinGW-w64 tillhandahåller en utvecklings- och körmiljö för 32- och 64-bitars Windows-program (x86 och x64) som använder Windows API och GNU Compiler Collection (gcc).', 'Detta paket innehåller verktygen binutils för målplattformen 64-bitars Windows.']]}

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
