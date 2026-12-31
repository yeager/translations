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
EXPECTED_SOURCE = {'libconvert-binhex-perl': '9f722b4b100ba684cb866945c648232b8942c20ed28e8ba2ec823504291a6506', 'php-json-schema': '27567a890b5948e66b4264b2b5044bd2b8faddcde1505c446e710723c4201b73', 'lxqt-notificationd-l10n': '05bdb11564d7143ef278094b04007ebf09ce1da28fbf7807739646065e2d8736', 'python3-caja': '728d6f913b9d0f7e35a69c69a97c9cfbc2f24199bf2019b6f7d6400537e911e1', 'ruby-json': 'ec9e5101a9979f9bfc67b53b1baff1ed4fbc5d93981e39d0dfe7b681e8b636d8', 'python3-django-stronghold': '3f8256fb638af56e5485a129883d4297920ac07fc1378482ed17e74adc53c4b1', 'r-cran-fs': 'f19a9de6d5c1eec2fb5bf526398bce3baf5968d0147147c692d66f407fdf6e62'}
TEXT = {'libconvert-binhex-perl': ['Perl 5-modul för att extrahera data ur Macintosh BinHex-filer', ['Convert::BinHex är ett format som Macintosh använder för att överföra Mac-filer säkert via e-post som halvkomprimerade 7-bitars dataströmmar med korta rader. Den här modulen gör det möjligt att konvertera dessa dataströmmar tillbaka till binärdata.']], 'php-json-schema': ['Implementering av JSON Schema', ['JSON Schema definierar medietypen ”application/schema+json”, ett JSON-baserat format för att definiera strukturen hos JSON-data. JSON Schema anger vilka JSON-data som krävs för en viss applikation och hur man interagerar med dem. JSON Schema är avsett att definiera validering, dokumentation, hyperlänknavigering och styrning av interaktion med JSON-data.', 'Detta paket innehåller ett PHP-bibliotek för att validera JSON-strukturer mot ett givet schema.']], 'lxqt-notificationd-l10n': ['Språkpaket för lxqt-notificationd', ['Lokaliseringsfilerna för lxqt-notificationd.', 'Detta paket innehåller de lokaliseringsfiler som behövs av lxqt-notificationd.']], 'python3-caja': ['Python 3-bindningar för Caja-komponenter', ['Caja är den officiella filhanteraren för MATE-skrivbordet. Den gör det möjligt att bläddra i kataloger, förhandsgranska filer och starta program som är associerade med dem. Den hanterar också ikonerna på MATE-skrivbordet. Den fungerar på lokala och fjärranslutna filsystem.', 'Python-bindningen för Caja gör det möjligt att skriva tillägg för Cajas egenskapssidor och menyobjekt i Python.']], 'ruby-json': ['JSON-bibliotek för Ruby', ['Biblioteket implementerar JSON-specifikationen (JavaScript Object Notation) i Ruby och gör det enkelt för utvecklaren att konvertera data mellan Ruby och JSON. Det kan ses som ett lättviktigt alternativ till XML om du vill lagra data på disk eller överföra dem över ett nätverk i stället för att använda ett utförligt märkspråk.']], 'python3-django-stronghold': ['Django-app för Python 3 med login_required för alla vyer som standard', ['Stronghold är en mycket liten och lättanvänd Django-app som gör att alla vyer i ditt Django-projekt som standard kräver inloggning. Detta är Python 3-paketet.']], 'r-cran-fs': ['Plattformsoberoende filsystemåtgärder baserade på libuv', ['Ett plattformsoberoende gränssnitt för filsystemåtgärder, byggt ovanpå C-biblioteket libuv.']]}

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
