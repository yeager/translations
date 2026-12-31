#!/usr/bin/env python3
"""Correct sixteen source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'node-require-directory': '296cbbf3476d18f2a343b26ed7a523c899ec4c9fe4e897fbe4aa309e1353d6fe', 'kdoctools5': 'f5eb737b5e0641fc899a0ba0c274ed862cf8b6a9d4e3e55484685cebee5829f4', 'libkpim6gapidrive6': '0af8dce08c73c01ce21162715f123744f96548a8a0b94bbfb5e5d9abb1f8356d', 'libwlroots-0.20': '1fc6685cd37951fb105d5c72916e425f9b9b3503825bcf28e60f00d4d75ac32e', 'amule-common': '6ce2c6a2d3920ce6e51d42d728bfc283feed1b6784a82601d96511a1b064b84e', 'node-colors': 'fdf92c2baf40f74abf6f8ac2a8c3820a5b70437a95539a59f64cb4dc6d242303', 'node-get-caller-file': 'cfade2150d3bb4abe9a0961fd85ea22ba654daa0a5105a2cae7d291f944280bf', 'node-yargs-parser': '42ac2cc06dbfc0d78c53bfca6a1a619da7d60e3457d1b4d285bf4d135a7b0bad', 'voikko-fi': 'd8f026cb7ae98ef76a3f07956c9a164553d21f6a0516f7ef92cbfc5b7b79467d', 'aspell-pt-br': '32106f152b1e42c4f2b89dffc928d31534bd69c9334aa195722ea6fc089e8cc7', 'libclass-mix-perl': '233baa0e918ae411c48b75e7317ca14e1cb7c9353e0d07c23315665f43dd3fe6', 'python3-tempita': '5636922cf616456a62f830629f576efc7e34f39252d7f99348480fee2c638250', 'gnome-console': 'b4f4d4c6463d5f39910f124d47325fb2f06f00b37e0cb42450035f57f18c486f', 'firefox-esr-l10n-cs': 'ce2b40330e774155c1e782bfb77d436151cf97d8a644f60ff075f985a3b0436f', 'libqt5pas1': 'f0971891e0723523fecd332752423382c10b1405836f328a7bfcff6e298f93c8', 'python3-unicodedata2': '05f1ca3beb319ece5080dbc1359f0501d5242acf919a4048ecb18ed7bda709b6'}  # gitleaks:allow (public source hashes)
TEXT = {'node-require-directory': ['Läser in alla filer i en katalog', ['Går rekursivt igenom den angivna katalogen, anropar require() för varje fil och returnerar en nästlad hashstruktur med dessa moduler.', 'Node.js är en händelsebaserad JavaScript-motor för användning på serversidan.']], 'kdoctools5': ['Verktyg för att skapa dokumentation i olika format från DocBook', ['KDocTools är en samling verktyg för att skapa dokumentation i olika format från DocBook-filer.', 'Detta paket ingår i KDE Frameworks 5.']], 'libkpim6gapidrive6': ['Bibliotek för integration med Google Drives tjänste-API', ['Detta paket ingår i libkgapi.']], 'libwlroots-0.20': ['Modulärt bibliotek för Wayland-kompositorer – delat bibliotek', ['wlroots är en samling utbytbara och kombinerbara moduler för att bygga en Wayland-kompositor.', 'Detta paket innehåller det delade biblioteket.']], 'amule-common': ['Gemensamma filer för övriga aMule-paket', ['Detta paket innehåller översättningsfiler, webbservermallar och teman för det grafiska gränssnittet i aMule. Du vill förmodligen inte installera enbart detta paket, utan i stället amule, amule-daemon eller amule-utils-gui.']], 'node-colors': ['Färger och textstilar i Node.js-konsolen', ['Detta paket innehåller Node.js-modulen.']], 'node-get-caller-file': ['Undersöker V8:s stackspårning', ['Anropa denna funktion inuti en annan funktion för att ta reda på från vilken fil den andra funktionen anropades.', 'Inspirerad av http://stackoverflow.com/questions/13227489', 'Node.js är en händelsebaserad JavaScript-motor för användning på serversidan.']], 'node-yargs-parser': ['Avancerad alternativtolkare som används av yargs', ['Yargs hjälper dig att bygga interaktiva kommandoradsverktyg genom att tolka argument och skapa ett smidigt användargränssnitt.', 'Node.js är en händelsebaserad JavaScript-motor för användning på serversidan.']], 'voikko-fi': ['Beskrivning av finskans morfologi för libvoikko', ['Voikko-fi, tidigare känt som suomi-malaga, beskriver finskans morfologi för libvoikko.', 'Detta paket innehåller en kompilerad version av Voikko-fi i det nya oviktade VFST-ordboksformatet. Den kan användas för stavningskontroll, grammatikkontroll och avstavning i Voikko, som tillhandahålls av biblioteket libvoikko.']], 'aspell-pt-br': ['Ordbok för brasiliansk portugisiska till GNU Aspell', ['Detta paket innehåller alla filer som behövs för att lägga till stöd för brasiliansk portugisiska i stavningskontrollen GNU Aspell.']], 'libclass-mix-perl': ['Perl-modul för dynamisk kombination av klasser', ['Class::Mix skapar dynamiskt anonyma klasser med angivet arv. Det är användbart när en ofullständig klass behöver använda en mixin för att kunna instansieras.']], 'python3-tempita': ['Mycket litet språk för textmallar – Python 3.x', ['Tempita är ett litet och enkelt språk för textmallar i Python som främst används av Paster (python-pastescript) för att skapa nya projekt.']], 'gnome-console': ['Enkel och lättanvänd terminalemulator för GNOME', ['Console är en enkel terminalemulator för GNOME som anpassar sig väl till små skärmar och pekinmatning.']], 'firefox-esr-l10n-cs': ['Tjeckiskt språkpaket för Firefox ESR', ['Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern teknik för webbapplikationer.', 'Detta paket innehåller den tjeckiska översättningen av Firefox ESR.']], 'libqt5pas1': ['Pascal-bindningar för Qt5', ['Tillhandahåller ett gränssnitt för Pascal-program till Qt5:s C++-bibliotek. Bindningen täcker inte hela Qt5-ramverket, utan innehåller bara de klasser som behövs för att använda Qt som widgetuppsättning.']], 'python3-unicodedata2': ['Bakåtporteringar och uppdateringar av Pythons unicodedata', ['Detta paket tillhandahåller bakåtporteringar och uppdateringar av Pythons standardmodul unicodedata.']]}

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
