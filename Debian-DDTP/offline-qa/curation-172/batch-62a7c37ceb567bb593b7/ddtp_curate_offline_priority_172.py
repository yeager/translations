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
EXPECTED_SOURCE = {'node-acorn': 'ea541e94a7632714215766b05fad5147e38032e57f7aed0fc4aefc748abbe3d5', 'libkpipewiredmabuf6': 'e19a689a3d870ea1606ac804682647851951add19db88c6c3392391a969b3aa7', 'mozc-server': 'cfaa05c6610c6a41df4856d8d80ba4767de6e6a2bd3ddbf7416396aa1ba5b1cf', 'libjs-jquery-datatables': 'd09f574c516f65cba15ec17bfe8ec7f336dff4196d52172b567aebf3778ffe12', 'fcitx5-module-punctuation': '6d2fb3dafc16da239576628b25cd227ad7ffa7b1424ed29b1ea7a76dd5db76e8', 'fcitx5-module-pinyinhelper': '44d2a5d05092cbb910e68ebf896886c3519afb387f7ddca7f10cbf9b42afe0e3'}  # gitleaks:allow - public source SHA256
TEXT = {'node-acorn': ['ECMAScript-tolkare för Node.js', ['Acorn är en liten och snabb JavaScript-tolkare skriven i JavaScript.', 'acorn.js definierar det huvudsakliga tolkningsgränssnittet. Biblioteket innehåller också en feltolerant tolkare och en genomgångsfunktion för abstrakta syntaxträd, definierade i andra filer.', 'Detta paket innehåller modulen acorn för Node.js.', 'Paketet innehåller också de små insticksmodulpaketen acorn-bigint, acorn-dynamic-import, acorn-jsx, acorn-node, acorn-private-class-elements, acorn-class-fields, acorn-static-class-features, acorn-export-ns-from, acorn-numeric-separator, acorn-private-methods, @types/estree, acorn-import-assertions och acorn-import-attributes.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'libkpipewiredmabuf6': ['KDE:s PipeWire-bibliotek – libkpipewiredmabuf6', ['Komponenter för att rendera och spela in PipeWire-strömmar med Qt.', 'Detta paket innehåller biblioteket kpipewiredmabuf.']], 'mozc-server': ['server för inmatningsmetoden Mozc', ['Mozc är en japansk inmatningsredigerare (IME) utformad för flera plattformar som Chromium OS, Windows, Mac och Linux.', 'mozc-server tillhandahåller huvudlösa verktyg för inmatningsmetoden Mozc.', 'Detta projekt med öppen källkod har sitt ursprung i Google Japanese Input.']], 'libjs-jquery-datatables': ['jQuery-insticksmodul för tabeller från olika datakällor', ['DataTables är en insticksmodul för JavaScript-biblioteket jQuery. Det är ett mycket flexibelt verktyg som bygger på stegvis förbättring och lägger till avancerade interaktionsfunktioner som sidindelning med varierande sidlängd eller filtrering i realtid till alla HTML-tabeller.']], 'fcitx5-module-punctuation': ['Fcitx Input Method Framework v5 (interpunktionsmodul)', ['Fcitx5 är nästa generation av ramverket för inmatningsmetoder fcitx. Det erbjuder en modern och behaglig inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart med stöd för GTK+- och Qt-verktygslådorna, D-Bus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt förmågan att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller interpunktionsmodulen. Den gör det enkelt att mata in skiljetecken.']], 'fcitx5-module-pinyinhelper': ['Fcitx Input Method Framework v5 (pinyinhelper-modul)', ['Fcitx5 är nästa generation av ramverket för inmatningsmetoder fcitx. Det erbjuder en modern och behaglig inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart med stöd för GTK+- och Qt-verktygslådorna, D-Bus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt förmågan att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller modulen pinyinhelper. Den förbättrar inmatningsupplevelsen för användare av kinesisk pinyin.']]}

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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
