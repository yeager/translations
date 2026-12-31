#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {
 'libmypaint-1.5-1':'fb33f642a49437d2a10056ddc4715b9ff3ead47c73b1727ddf5ed829fa07065b',
 'libmypaint-common':'8128561d96cdf7ce42d751a8c5cabd230b3064b5af3b025a1ad9e85ed60414c0',
 'node-depd':'6874a7c989e8967b905dc3a19b956a2efdd2da049612deca340b9da438ccdb12',
 'appmenu-gtk-module-common':'3f2cc647cb60a3fa1ecfe4c7ad834d7f88f15e43ccf7c811dd20f7324463fb63',
 'tightvncserver':'2de675f5dabe9999e8aeffb20c785919689f0c637d8dc2d302407dfa090d96d8'}
paint = 'MyPaint är ett tryck- och tiltkänsligt målningsprogram som fungerar bra med ritplattor från Wacom och andra liknande enheter. Det levereras med en stor samling penslar, däribland kol- och bläckpenslar som efterliknar verkliga målningsmaterial. Den mycket konfigurerbara penselmotorn låter dig experimentera med egna penslar och med mindre naturtrogen målning.'
TEXT = {
 'libmypaint-1.5-1':['Penselbibliotek för MyPaint',[paint,'Detta paket innehåller det delade biblioteket.']],
 'libmypaint-common':['Penselbibliotek för MyPaint – gemensamma filer',[paint,'Detta paket innehåller arkitekturoberoende filer som översättningar.']],
 'node-depd':['Markera en funktion eller egenskap som föråldrad – Node.js-modul',[
 'Den här modulen går längre med varningar om föråldrade funktioner genom att undersöka anropsstacken, men bara de delar den är intresserad av.',
 'I stället för att bara varna första gången en föråldrad funktion anropas och sedan aldrig mer varnar modulen första gången funktionen anropas från varje unikt anropsställe. Därmed kan den uppmärksamma användarna på alla användningar av föråldrade funktioner i kodbasen, inte bara den som råkar köras först.',
 'Modulens varningar om föråldrade funktioner innehåller också fil- och radinformation för anropet till den modul där den föråldrade funktionen fanns.',
 'Node.js är en händelsebaserad JavaScript-motor för serversidan.']],
 'appmenu-gtk-module-common':['Gemensamma filer för GtkMenuShell-exportören för D-Bus',[
 'GTK+-modul för att exportera menyer av äldre typ som GMenuModels.',
 'Många program implementerar menyer som GtkMenuShells och GtkMenuItems och har inte för avsikt att gå över till det nyare GMenuModel-API:t.',
 'AppMenu-modulen för GTK+ bevakar dessa typer av menyer och exporterar motsvarande GMenuModel-implementation.',
 'Detta paket innehåller gemensamma datafiler för själva appmenu-modulen.']],
 'tightvncserver':['Serverprogramvara för Virtual Network Computing',[
 'VNC står för Virtual Network Computing. Det är i huvudsak ett system för fjärrvisning som låter dig visa en dators skrivbordsmiljö både på datorn där den körs och från valfri plats på internet, även från datorer med andra arkitekturer.',
 'Detta paket tillhandahåller en server som X-klienter kan ansluta till. Servern skapar en bildskärmsvy som kan visas med en VNC-visare.',
 'Skillnaden mellan tightvncserver och vanlig vncserver är datakodningen, som är optimerad för anslutningar med låg bandbredd. Om klienten inte stöder jpeg- eller zlib-kodning kan den använda standardkodningen. Senare versioner av vncserver (> 3.3.3r2) stöder en ny automatisk kodning som bör vara lika bra som tightvnc-kodningen.',
 'Observera att servern varken stöder eller behöver en bildskärm. Du behöver en VNC-visare för att se något. Visaren kan dock också finnas på en dator som kör ett annat operativsystem i det lokala nätverket.']]
}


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
