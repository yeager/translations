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
EXPECTED_SOURCE = {'gir1.2-glib-2.0-dev': '291278803033a6a17d7adc584bf91ac147c99dd42c53c6aeab4a8e5262b39bfe', 'tinyproxy': 'bac600b8698c6f3bd06c5d3fe72a9d62765cf3201b5f9db588e9f6017b38b365', 'spice-client-gtk': '8fe0d08ad55e3ad46d3f26bd1a384655b937dddac702dfca9b3400af38ae2b03'}  # gitleaks:allow - public source SHA256
TEXT = {'gir1.2-glib-2.0-dev': ['GIR-XML för GLib, GObject, Gio och GModule', ['GObject Introspection är ett projekt för att tillhandahålla maskinläsbara introspektionsdata för C-bibliotekens API. Dessa data kan användas för flera ändamål, till exempel automatisk kodgenerering för bindningar, API-verifiering och dokumentationsgenerering.', 'Detta paket innehåller introspektionsdata för biblioteken GLib, GObject, GModule och Gio i GIR-XML-formatet som används för att generera bindningar för statiska språk som C++, D och Haskell.']], 'tinyproxy': ['Lättviktig HTTP-proxy utan cache, med valfri anonymisering', ['En anonymiserande HTTP-proxy med mycket liten resursförbrukning, idealisk för mindre nätverk och liknande situationer där andra proxyservrar (som Squid) kan vara överdimensionerade eller utgöra en säkerhetsrisk. Tinyproxy kan också konfigureras för att anonymisera HTTP-förfrågningar med undantag för enskilda huvudfält.', 'Detta paket innehåller allt som behövs för att köra tinyproxy som en systemomfattande tjänst.']], 'spice-client-gtk': ['Enkla klienter för kommunikation med SPICE-servrar', ['Enkla klienter för kommunikation med SPICE-servrar. Detta paket innehåller:', 'spicy - GTK+-baserat SPICE-klientverktyg\n spicy-screenshot - verktyg för att ta skärmbilder i SPICE\n spicy-stats - verktyg för att visa detaljer om SPICE-anslutningar']]}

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
  if name == 'spice-client-gtk':
   long = ' ' + paras[0] + '\n .\n ' + paras[1]
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
