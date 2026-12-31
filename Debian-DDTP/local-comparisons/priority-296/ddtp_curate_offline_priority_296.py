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
EXPECTED_SOURCE = {'python3-yapf': 'c4b058f32d975f74fc9821b016933fed859b0b63378fbaeb81f5f1fe62e94416', 'python3-spyder': '5feec9b7968f135c1582483e13cbd13129487b879c0659bada1caadadbf0ac6e', 'unixodbc': 'e319d51bf47d3dab1b170ab7c8606282ff9b236b0421cfcae8dce60d21f3d324', 'digikam-data': 'e855de42c79e9bcc3dabc5fb84ca202e256d3ecdd5c361daece2f822fc648ce1', 'node-flatted': '8c535dae8e996589ab3fece034ba1c0209fabb98cec240c7e0b7df0bed92c50e', 'libwps-0.4-4': 'c2f35464659622842a8c18bc217ef8cecd5f82be93978410c6db10076775edbd', 'libcupsimage2t64': '369e9e9aacffb650b4afd79e49cb2652de128b79441c766eae2ae882a0fc36be'}  # gitleaks:allow (public source hashes)
TEXT = {'python3-yapf': ['Offentliga moduler för yapf (Python 3)', ['Yapf är ett verktyg som formaterar om kod enligt stilguiden på bästa sätt. Det ägnar sig både åt lintfel och åt Python-kodens stilistiska utformning. Idén liknar den bakom verktyget gofmt för språket Go.', 'Detta paket innehåller modulerna för Python 3.']], 'python3-spyder': ['Pythonmoduler för den funktionsrika utvecklingsmiljön Spyder', ['Spyder är en kraftfull interaktiv utvecklingsmiljö för Python med många funktioner, däribland avancerad redigering med verktygstips och komplettering, markering av problem, interaktiv testning, felsökning och inspektion samt en inbäddad konsol (IPython) med grafikstöd och mycket mer.', 'Detta paket innehåller Python 3-modulerna för Spyder. För själva skrivbordsprogrammet behöver du installera paketet ”spyder”.']], 'unixodbc': ['Grundläggande ODBC-verktyg', ['UnixODBC är en implementation av standarden Open Database Connectivity, ett abstraktionslager för databaser som gör det möjligt att använda många olika relationsdatabaser i program via ett enda bibliotek.', 'Detta paket innehåller isql och iusql, kommandoradsverktyg som gör det möjligt att ange SQL-kommandon interaktivt eller i omgångar.']], 'digikam-data': ['Arkitekturoberoende data för digiKam', ['Innehåller de omfattande arkitekturoberoende data som levereras med digiKam.', 'De har placerats i en fil för alla arkitekturer för att spara utrymme i arkiven i stället för att ha en kopia för varje arkitektur.']], 'node-flatted': ['Mycket lätt och snabb JSON-tolk för cykliska strukturer – Node-bibliotek', ['Flatted är en mycket lätt och snabb JSON-tolk för cykliska strukturer.', 'Det fungerar med alla ECMAScript-motorer som är kompatibla med Map, Set, Object.keys och Array.prototype.reduce, även om stödet ges genom polyfills.', 'Flatted är den direkta efterföljaren till CircularJSON, som inte längre underhålls.', 'Detta paket innehåller flatted för användning med Node.js.']], 'libwps-0.4-4': ['Importbibliotek för filformatet Works (delat bibliotek)', ['libwps är ett bibliotek för import av Microsoft Works ordbehandlingsformat, avsett för exempelvis ordbehandlare. I november 2006 var projektet nytt, men det kunde importera formatversionerna 2, 3, 4 och 8 med viss formatering. Stöd för Works-formatet 2000 (även kallat version 5) väntades inom kort.', 'Detta paket innehåller det delade biblioteket.']], 'libcupsimage2t64': ['Rasterbildbibliotek för Common UNIX Printing System(tm)', ['Common UNIX Printing System (CUPS(tm)) är ett utskriftssystem som i allmänhet ersätter lpd och liknande system. Det stöder Internet Printing Protocol (IPP) och har en egen modell för filterdrivrutiner som hanterar olika dokumenttyper.', 'Detta paket tillhandahåller bildbiblioteken för hantering av CUPS-rasterformatet.']]}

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
