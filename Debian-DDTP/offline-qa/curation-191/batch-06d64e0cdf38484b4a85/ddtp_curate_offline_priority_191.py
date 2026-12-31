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
EXPECTED_SOURCE = {'apel': '74208ee16ff65d238ed7074d8cb5310f96d5a3d1c84ac9f16fd0e4e323922309'}  # gitleaks:allow - public source SHA256
TEXT = {'apel': ['portabelt bibliotek för Emacs-varianter', ['APEL står för ”A Portable Emacs Library”. Det består av följande moduler:', 'poe.el – Emuleringsmodul främst för grundläggande funktioner och specialformer/makron i de senaste Emacs-varianterna\npoem.el – Grundläggande funktioner för att skriva portabla MULE-program\npces.el – Funktioner för portabla teckenkodningsscheman (kodningssystem)\ninvisible.el – Funktioner för osynliga områden\nmcharset.el – Funktioner för MIME-teckenuppsättningar\nstatic.el – Verktyg för statisk evaluering\nbroken.el – Information om trasiga funktioner i Emacs\npccl.el – Verktyg för att skriva portabla CCL-program\nalist.el – Verktyg för associationslistor\ncalist.el – Verktyg för villkorsträd och villkors-/situationslistor\npath-util.el – Verktyg för sökvägshantering eller filidentifiering\nfilename.el – Verktyg för att skapa filnamn\ninstall.el – Verktyg för att installera Emacs Lisp-paket\nmule-caesar.el – Verktyg för Caesar-rotation med ROT 13-47-48\nemu.el – Kompatibilitet med emu som ingår i tm-7.106\npcustom.el – Portabel anpassningsmiljö\nproduct.el – Funktioner för information om produktversioner', 'Detta paket tillhandahåller APEL-LB, en variant av APEL som använder lexikal bindning och främst underhålls för e-post- och diskussionsgruppsläsaren Wanderlust.']]}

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
  if name == 'apel':
   parts = long.split('\n .\n')
   lines = paras[1].splitlines()
   formatted = []
   for line in lines:
    module_name, description = line.split(' – ', 1)
    formatted.append(textwrap.fill(description, width=79, initial_indent='  '+module_name.ljust(16), subsequent_indent=' '*18, break_long_words=False, break_on_hyphens=False))
   parts[1] = '\n'.join(formatted)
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
