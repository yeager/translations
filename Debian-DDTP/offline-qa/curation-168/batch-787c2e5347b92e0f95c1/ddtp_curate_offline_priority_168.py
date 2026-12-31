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
EXPECTED_SOURCE = {'fonts-texgyre': '2f228461e5ea49ef9798f0404de1cd087dcab9a22afd64bf7853ea26e283e8c7'}  # gitleaks:allow - public source SHA256
TEXT = {'fonts-texgyre': ['OpenType-typsnitt baserade på URW Fonts', ['TeX Gyre-projektet följer Latin Modern-projektet och syftar till att tillhandahålla en rik samling diakritiska tecken för att täcka så många latinskbaserade skriftsystem som möjligt.', 'Detta paket tillhandahåller OpenType-varianten av dessa typsnitt. För stöd för TeX- och Type 1-typsnitt (PostScript), se paketet tex-gyre.', 'Samlingen TeX-GYRE består av sju typsnittsfamiljer:', 'Typsnittsfamiljen TeX Gyre Adventor bygger på URW Gothic L (formgiven av Herb Lubalin och Tom Carnase).', 'Typsnittsfamiljen TeX Gyre Bonum bygger på URW Bookman L (formgiven av Alexander Phemister).', 'Typsnittet TeX Gyre Chorus bygger på URW Chancery L Medium Italic (formgivet av Hermann Zapf (ITC Zapf Chancery(R), 1979)).', 'Familjen TeX Gyre Cursor bygger på URW Nimbus Mono L (formgiven av Howard G. (Bud) Kettler 1955 för IBM).', 'Typsnittsfamiljen TeX Gyre Heros bygger på URW Nimbus Sans L (utarbetad av Max Miedinger tillsammans med Eduard Hoffmann).', 'Typsnittsfamiljen TeX Gyre Pagella bygger på URW Palladio L (formgiven av Hermann Zapf).', 'Typsnittsfamiljen TeX Gyre Schola bygger på URW Century Schoolbook L (formgiven av Morris Fuller Benton).', 'TeX Gyre Termes bygger på URW Nimbus Roman No9 L (formgiven av Stanley Morison tillsammans med Starling Burgess och Victor Lardent).', 'De fyra standardvarianterna i varje familj har utökats kraftigt och innehåller närmare 1 200 glyfer vardera. Varje familj finns i formaten Adobe Type 1 och OpenType, och stöd för LaTeX med flera kodningar tillhandahålls. Vietnamesiska tecken lades till av Han The Thanh.']]}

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
