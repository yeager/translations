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
EXPECTED_SOURCE = {'libspreadsheet-xlsx-perl': '988c1385065b72fe2e4954c6b0ba7709b27e9982f8348cd6a79e485d79660277', 'python3-openpyxl': 'a1c361ad0006d41a17685929c34073d61c4c174b03505065cad3edb0a322bbb0', 'libmozilla-publicsuffix-perl': 'ad44868cb8b13a7aaed9b004425460d1d3e3a8692a1727dd4fa05b3018535d99', 'licensecheck': '85e8d6c7fd029f35e4787692578c5dec217a0f5d34ef3faf8616b9a9551618bc', 'confget': '5284d0a60bab0a54c5df643a8e78335a37b38df6ce05f17041360af5c6e24ccc'}  # gitleaks:allow (public source hashes)
TEXT = {'libspreadsheet-xlsx-perl': ['Perl-tillägg för att läsa MS Excel 2007-filer', ['Spreadsheet::XLSX efterliknar beteendet hos Spreadsheet::ParseExcel för filformatet Excel 2007 (.xlsx). Det stöder stilar och många, men inte alla, av Excels egenheter. För samverkan fyller det i klasserna från Spreadsheet::ParseExcel, däribland Workbook, Worksheet och Cell.']], 'python3-openpyxl': ['Python 3-modul för att läsa och skriva OpenXML-filer i xlsx/xlsm-format', ['Openpyxl är en modul skriven helt i Python 3 för att läsa och skriva Excel 2007-filer i xlsx/xlsm-format (OpenXML).', 'Detta paket innehåller själva modulen.']], 'libmozilla-publicsuffix-perl': ['Perl-gränssnitt till Mozillas offentliga suffixlista', ['Mozilla::PublicSuffix tillhandahåller en enda funktion som returnerar det offentliga suffixet för ett domännamn genom att slå upp det i en tolkad kopia av Mozillas offentliga suffixlista. Från den officiella webbplatsen https://publicsuffix.org/:', 'Ett ”offentligt suffix” är ett suffix under vilket internetanvändare direkt kan registrera namn. Några exempel är com, co.uk och pvt.k12.wy.us. Public Suffix List är en lista över alla kända offentliga suffix.']], 'licensecheck': ['Enkel licenskontroll för källfiler', ['Licensecheck försöker fastställa vilken licens som gäller för varje fil som skickas till programmet genom att söka i början av filen efter text som hör till olika licenser.', 'Stöd för tabulatorfyllning i Bash kräver paketet bash-completion.']], 'confget': ['Läs variabler från konfigurationsfiler i INI-format', ['Verktyget confget undersöker en konfigurationsfil i INI-format och hämtar värdet för de angivna variablerna i det angivna avsnittet. Det är avsett att låta skalskript använda samma konfigurationsfiler i INI-format som andra program för att undvika dubblering av data.', 'Verktyget confget kan hämta värdena för en eller flera variabler, lista alla variabler i ett angivet avsnitt, lista endast dem vars namn eller värden matchar ett angivet mönster (skalglob eller reguljärt uttryck) eller kontrollera om en variabel över huvud taget finns i filen. Det har ett utmatningsläge med ”skalcitering” som citerar variabelvärdena på ett sätt som lämpar sig för att skicka dem direkt till ett Bourne-skal.']]}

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
