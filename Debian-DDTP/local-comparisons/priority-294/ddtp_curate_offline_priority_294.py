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
EXPECTED_SOURCE = {'libetonyek-0.1-1': '85c9851e59bc981ed00782a55fdc25bf7fb1b4270c29ed1a21f3e0e7b96bc11d', 'libetpan20t64': '07e35316fa87fc991a353dfc0a43f61a00fb287ed78f3bb7dd0f34feea5a1cbc', 'unixodbc-dev': '3905df5e949cfd5797d03244104ce925f1e7a4510c650bc71951d5fc51aec936', 'libavahi-gobject0': '9a24a84a7d7cc31fd01732b2a5972716a74555b266af6e941a9b662e2ebfcdd0', 'network-manager-tui': 'f9879a9859ffb0408ac2ac13d63904330152c727f78defa9f62093a2ea3edec3'}  # gitleaks:allow (public source hashes)
TEXT = {'libetonyek-0.1-1': ['Bibliotek för att läsa och konvertera Apple Keynote-presentationer', ['libetonyek är ett bibliotek och en uppsättning verktyg för att läsa och konvertera presentationer i Apple Keynote. Biblioteket försöker extrahera de viktigaste delarna av Keynotes format version 2. Version 1 stöds ännu inte men är avsedd att stödjas i framtiden.']], 'libetpan20t64': ['Bibliotek för e-posthantering', ['libEtPan! är ett e-postbibliotek. Det kan användas för e-posthantering på låg nivå, däribland nätverksprotokoll (IMAP/NNTP/POP3/SMTP över TCP/IP med eller utan SSL), lokal lagring (mbox/MH/maildir) och tolkning av meddelanden och MIME.', 'Detta paket innehåller delade biblioteksfiler.']], 'unixodbc-dev': ['ODBC-bibliotek för Unix (utvecklingsfiler)', ['UnixODBC är en implementation av standarden Open Database Connectivity, ett abstraktionslager för databaser som gör det möjligt att använda många olika relationsdatabaser i program via ett enda bibliotek.', 'Detta paket innehåller utvecklingsfilerna (huvudfiler och bibliotek) för unixODBC, som kan användas för att utveckla och/eller kompilera C-program som använder ODBC.']], 'libavahi-gobject0': ['GObject-bibliotek för Avahi', ['Avahi är ett ramverk helt under LGPL för tjänsteidentifiering med multicast-DNS. Det gör att program kan publicera och upptäcka tjänster och värdar i ett lokalt nätverk utan särskild konfiguration. Du kan till exempel ansluta till ett nätverk och genast hitta skrivare att skriva ut på, filer att läsa och personer att tala med.', 'Detta bibliotek innehåller GObject-gränssnittet för Avahi.']], 'network-manager-tui': ['Textgränssnitt för NetworkManager', ['Detta paket innehåller nmtui, ett curses-baserat textgränssnitt (TUI) för NetworkManager, som gör det möjligt att utföra vissa av de åtgärder som stöds av nm-connection-editor och nm-applet i en miljö utan grafiskt gränssnitt.']]}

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
