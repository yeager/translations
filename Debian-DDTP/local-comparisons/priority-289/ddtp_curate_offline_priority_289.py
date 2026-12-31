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
EXPECTED_SOURCE = {'python3-et-xmlfile': '0522876f6eb7e3ac3fc68cf061d68e7b36b82894fe2febca41189fc3dc04312a', 'python-qtawesome-common': '22a7a40a2a505043fcb638d36940c0202d86becbb943c312fc835832a4734cb4', 'arc-theme': '7494c49f7ca4b4e450450f4ee4e6d52b8e487c8e5b2c83e8f432e13c6e8d4a09', 'python3-pymysql': '423e484ce942ba906e17a6129d686bc5c5aef02af2da58bfd401cda3fa6664f5'}  # gitleaks:allow (public source hashes)
TEXT = {'python3-et-xmlfile': ['Minnesnålt bibliotek för att skapa stora XML-filer (Python 3)', ['et_xmlfile bygger på xmlfile-modulen i lxml och har som mål att göra det möjligt att utveckla kod som fungerar med båda biblioteken. Det utvecklades ursprungligen för openpyxl-projektet men är nu en fristående modul.']], 'python-qtawesome-common': ['Gemensamma filer för QtAwesome', ['QtAwesome gör ikoniska teckensnitt som Font Awesome och Elusive Icons tillgängliga i PyQt- och PySide-program.', 'Detta paket innehåller de filer som är gemensamma för alla QtAwesome-paket för Python.']], 'arc-theme': ['Platt tema med genomskinliga element', ['Arc är ett platt tema med genomskinliga element för GTK 4, GTK 3 och GNOME Shell. Det stöder GTK-baserade skrivbordsmiljöer som GNOME, Unity, Budgie, Pantheon, Xfce, MATE och Cinnamon. Arc innehåller även ett GTK-tema för Plank.', 'Arc finns i fyra varianter. Arc, Arc-Darker, Arc-Dark, Arc-Lighter']], 'python3-pymysql': ['MySQL-drivrutin i ren Python – Python 3.x', ['Detta paket innehåller ett MySQL-klientbibliotek skrivet helt i Python. Målet med PyMySQL är att direkt kunna ersätta MySQLdb och fungera på CPython, PyPy, IronPython och Jython.', 'Detta paket innehåller modulen för Python 3.x.']]}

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
  long = '\n .\n'.join(textwrap.fill(p.replace("\n"," "),79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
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
