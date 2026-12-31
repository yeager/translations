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
EXPECTED_SOURCE = {'cpp-15-x86-64-linux-gnu': 'd8f6e2aed1bd6760197e9fb67f4f293edd9271ac640442a070da908320d6f7d9', 'libtonezone2.0': '1b5c6edcde0715ffb798bbf3e15a6b2244107ba2807ca8444878c694d8320437', 'r-cran-rappdirs': 'be01f8b32e4e60dd4573a0d908cf01cf7b162637228d2dbd04de8dd94dc444aa', 'php-composer-xdebug-handler': 'feed1e58ca78dd5a055e5d154e8f823ee19b347e7a9bce84efb7cfad31e011e4', 'gnome-sudoku': 'ecc27854b0301558b43a895a6029746a76ad81068854c186ac5dddfa2bc0af51', 'minicom': '85147ea4c5471be694a97e165ad6b2f8aabaff30eb0d613324c92e289a6e1ce8', 'python3-dbus.mainloop.pyqt6': '07ab6f2c7f83f6fd625486bfc57e77af68a3af9a066cbe86bf65da7c7f629f0d', 'python3-nest-asyncio': 'df29a72f520d9a9b3bb30bf57dcba42beaafc6d98edc54b3ed47698eddea8cc1'}
TEXT = {'cpp-15-x86-64-linux-gnu': ['GNU C-preprocessor för x86_64-linux-gnu', ['En makroprocessor som GNU C-kompilatorn använder automatiskt för att omvandla program före själva kompileringen.', 'Detta paket har skilts ut från gcc för dem som behöver förprocessorn konfigurerad för arkitekturen x86_64-linux-gnu men inte kompilatorn.']], 'libtonezone2.0': ['tonezone-bibliotek (körningsbibliotek)', ['Ett bibliotek för att generera toner som ska skickas via DAHDI-telefonigränssnittet.', 'Paketet innehåller körningsbibliotekets filer.']], 'r-cran-rappdirs': ['Programkataloger – avgör var data, cache och loggar ska sparas', ['Ett enkelt sätt att avgöra vilka kataloger på användarens dator som bör användas för att spara data, cache och loggar. En portning av Pythons Appdirs (<https://github.com/ActiveState/appdirs>) till R.']], 'php-composer-xdebug-handler': ['Startar om en process utan Xdebug', ['Detta bibliotek har separerats från Composer. Det används för att starta om en CLI-process utan att ladda Xdebug-tillägget.', 'Composer hjälper dig att deklarera, hantera och installera beroenden för PHP-projekt, så att du har rätt uppsättning komponenter överallt.']], 'gnome-sudoku': ['Sudokupusselspel för GNOME', ['Det här är ett program för att spela det populära logikpusslet sudoku, där man måste fylla en ruta på 9 gånger 9 med rätt siffror.', 'Det har stöd för automatisk generering av pussel, sparande och återställning av spel, anteckningar, spårare och mycket mer.']], 'minicom': ['Menystyrt program för seriell kommunikation', ['Minicom är ett textbaserat program för seriell kommunikation, utformat efter MS-DOS-programmet Telix. Det styr modem och seriella konsoler genom ett fullskärmsgränssnitt med menyer och emulerar ANSI- och VT102-terminaler.', 'En uppringningskatalog med automatisk återuppringning, ett skriptspråk för att automatisera inloggningar och andra utbyten, loggning till fil, omkonfigurerbara tangentbindningar och en konfigurerbar statusrad ingår. Filöverföringar förlitar sig på externa hjälpprogram för X-, Y- och ZMODEM, såsom de i paketet lrzsz.']], 'python3-dbus.mainloop.pyqt6': ['Stöd för Qt:s huvudslinga i D-Bus för Python', ['Modulen dbus.mainloop.pyqt6 ger stöd för Qt:s huvudslinga för program som använder dbus-python. Som standard använder Qt huvudslingan från GLib på Unix-liknande system, inte sin egen.']], 'python3-nest-asyncio': ['Ändra asyncio för att tillåta nästlade händelseslingor', ['asyncio tillåter avsiktligt inte nästlade händelseslingor. Denna modul tillhandahåller en funktion som ändrar asyncio så att asyncio.run och loop.run_until_complete kan användas nästlat.']]}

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
