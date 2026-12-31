#!/usr/bin/env python3
"""Correct four source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libglycin-2-0': 'a3391153866cc8dd0191b569d495e7341e691b7ecbaa84324e5d2d3caca098be', 'node-glob': '573ce48e29d87fab10168d1ecb302d58e9a56143f43923d679b0f31f1b996962', 'caja-common': '73ed52d37c049aea5f5637ecdfe0550fbbb38226eb637be631848887b62e52ef', 'libreoffice-sdbc-firebird': '7acbbecfcee870e5c579b2b693a5d4279e12500c39f1870a6864cc2a35718dbd'}  # gitleaks:allow (public source hashes)
TEXT = {'libglycin-2-0': ['Sandlådeskyddade bildinläsare för GNOME', ['Glycin tillhandahåller modulära bildinläsare som körs i en sandlåda. De kan avkoda bilder till GDK-texturer, redigera bilder och extrahera bildmetadata. Glycin är en nyare generation bildinläsning jämfört med gdk-pixbuf.', 'Detta paket innehåller ett gränssnitt till glycin som delat bibliotek.']], 'node-glob': ['Globmatchning för Node.js', ['node-glob är en implementation av globmatchning för Node.js.', 'Det har stöd för klammerparentesexpansion, utökad globmatchning och globstar-matchning och kan anropas både synkront och asynkront. Det använder minimatch för mönstermatchning.', 'Node.js är en händelsebaserad JavaScript-motor för användning på serversidan.']], 'caja-common': ['Filhanterare för MATE-skrivbordet (gemensamma filer)', ['Caja är den officiella filhanteraren för MATE-skrivbordet. Med den kan man bläddra i kataloger, förhandsvisa filer och starta de program som är associerade med dem. Den hanterar också ikonerna på MATE-skrivbordet. Den fungerar med lokala och fjärranslutna filsystem.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'libreoffice-sdbc-firebird': ['SDBC-drivrutin för (inbäddad) Firebird för LibreOffice', ['LibreOffice är en komplett kontorssvit som i stort sett kan ersätta Microsoft(R) Office direkt.', 'Firebird SDBC-drivrutinen gör det möjligt att använda den inbäddade Firebird-databasen från LibreOffice utan något mellanliggande lager som ODBC eller JDBC.']]}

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
