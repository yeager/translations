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
EXPECTED_SOURCE = {'python3-pycparser': '3f0e851d779ca4316bb326402eaf1b295064881798ff67f128d390f98a1e552f', 'xfce4-dict': '6e9fee29157c2516bc1f8d175e210f819180220a5555ce07a4fec97f9f74f593', 'libtinyxml2.6.2v5': 'f3a2b69a4b5c09395b3fb7215e560fe64e7805856cb6d65885be121c58c7c12f', 'openprinting-ppds': 'd0e2cfd3d4f7c5399b32299be9db6552357849699dab499da6d5e3a1350cd108', 'libcarp-clan-perl': 'cc3e8d269d01d51b1076f172cbd93f8145a805fa186babcaaa1753a2cc2067e8', 'swaybg': 'ff6192de31e6f10c79a7bb4da37a67209fd1ec775a1df805e988b630464647de', 'udevil': 'c5b73c6c4579c2afa3cb95f197e269354556da962013f5c8728d26fab0d931f5', 'libaria2-0': '8daefce9de7f9ba56be1e281b5197087254567101b56bd55c815ee075becca87'}
TEXT = {'python3-pycparser': ['C-parser i Python 3', ['pycparser är en komplett parser för språket C, skriven i ren Python med hjälp av parsningsbiblioteket PLY. Den parsar C-kod till ett abstrakt syntaxträd (AST) och kan fungera som gränssnitt för C-kompilatorer eller analysverktyg.', 'Detta paket innehåller Python 3-versionen.']], 'xfce4-dict': ['Ordboksinsticksmodul för Xfce4-panelen', ['Med det här programmet kan du söka efter ord eller fraser hos olika ordbokstjänster och se resultatet. För närvarande kan du fråga en Dict-server (RFC 2229), använda valfri ordbokstjänst på nätet genom att öppna en webbläsare eller söka efter ord med hjälp av programmet aspell/ispell.', 'xfce4-dict innehåller ett fristående program som heter ”xfce4-dict” och en panelinsticksmodul för Xfce-panelen.']], 'libtinyxml2.6.2v5': ['C++-bibliotek för XML-parsning', ['Det här paketet innehåller den delade versionen av biblioteket TinyXml.', 'TinyXml är en enkel och liten C++-parser för XML som enkelt kan integreras i andra program. Den läser XML och skapar C++-objekt som representerar XML-dokumentet. Objekten kan manipuleras, ändras och sparas igen som XML.']], 'openprinting-ppds': ['OpenPrinting-skrivarstöd – PostScript PPD-filer', ['Detta paket innehåller en samling fria PostScript-skrivarbeskrivningsfiler för PostScript-skrivare och kompatibla skrivare från olika tillverkare, distribuerade av OpenPrinting.', 'Om du har skrivare som inte stöder PostScript behöver du paketen foomatic-db-compressed-ppds (eller foomatic-db och foomatic-db-engine), hplip och printer-driver-*. Det här paketet kommer inte att vara till någon större hjälp för dig.', 'Vissa tillverkare distribuerar PPD-filer för sina skrivare under ofria licenser. De ingår inte i detta paket men kan finnas på tillverkarens webbplats, på en CD eller annat medium som medföljer skrivaren eller för nedladdning från OpenPrintings webbplats, även automatiskt om skrivarens installationsverktyg stöder det.']], 'libcarp-clan-perl': ['Perl-tillägg till Carps felrapporteringsfunktioner', ['Carp::Clan är en Perl-modul som är utformad för att rapportera fel ur perspektivet för den som anropar en ”klan” av moduler, liksom ”Carp” självt. I stället för att ange ett antal nivåer att hoppa över i anropsstacken anger du ett mönster som beskriver paketnamnen för den ”klan” av moduler som aldrig ska klandras för något fel.', 'De här modulerna håller ihop som en ”klan” och alla fel som uppstår kommer att skyllas på ”utomstående” skript eller moduler som inte tillhör klanen.']], 'swaybg': ['Bakgrundsbildsverktyg för Wayland-kompositörer', ['swaybg är ett bakgrundsbildsverktyg för Wayland-kompositörer. Det är kompatibelt med alla Wayland-kompositörer som implementerar följande Wayland-protokoll, wlr-layer-shell, xdg-output och xdg-shell.']], 'udevil': ['Alternativt gränssnitt för lagringsmedier', ['udevil monterar och avmonterar flyttbara enheter och nätverksresurser utan att kräva lösenord (setuid är satt), visar enhetsinformation och övervakar enhetsändringar. Det innehåller automonteringsskriptet devmon.']], 'libaria2-0': ['C++-biblioteksgränssnitt till aria2', ['Det här C++-biblioteket erbjuder ett gränssnitt till aria2:s kärnfunktioner, såsom nätverkskommunikation och nedladdning.']]}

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
