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
EXPECTED_SOURCE = {'texlive-fonts-recommended': '81e1b82e22d807d764ba7c00bc3af3bbfa05665c09fed7f421a0c2b2d97d8cfa', 'libgoocanvas2-perl': 'ea413100b63099763a927a4601e079829dfe21b2384967d5f00e702cd44d4cb2', 'libeatmydata1': '9fd23c2b7b4597aed0aa9c563bf456c6116610fc511a682917ce04559d33ffb0'}
TEXT = {'texlive-fonts-recommended': ['TeX Live: rekommenderade typsnitt', ['Rekommenderade typsnitt i konturformat, däribland de 35 grundläggande PostScript-typsnitten, Latin Modern, TeX Gyre samt stöd för T1 och andra kodningar för Computer Modern.', 'Detta paket innehåller följande CTAN-paket:', 'avantgar -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'bookman -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'charter -- Charter-typsnitt', 'cmextra -- Knuths lokala information', 'courier -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'euro -- Anger eurovärden för belopp i nationella valutor', 'euro-ce -- Typsnitt för euro- och CE-symbolerna', 'eurosym -- Metafont och makron för eurosymbolen', 'fpl -- Typsnitt med kapitäler och medievalsiffror för URW Palladio L', 'helvetic -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'manfnt-font -- Knuths ”manual”-typsnitt', 'marvosym -- Martin Vogels symboltypsnitt (marvosym)', 'mathpazo -- Typsnitt för matematisk sättning som passar Palatino', 'mflogo-font -- Metafont-logotypsnitt', 'ncntrsbk -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'palatino -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'pxfonts -- Palatino-liknande typsnitt med matematikstöd', 'rsfs -- Ralph Smiths Formal Script-typsnitt', 'symbol -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'times -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'txfonts -- Times-liknande typsnitt med matematikstöd', 'utopia -- Adobes Utopia-typsnitt', 'wasy -- Wasy-typsnitten (Waldis symboltypsnitt)', 'wasy-type1 -- Type 1-versioner av wasy-typsnitten', 'wasysym -- LaTeX-stöd för wasy-typsnitten', 'zapfchan -- URW:s ”Base 35”-typsnittspaket för LaTeX', 'zapfding -- URW:s ”Base 35”-typsnittspaket för LaTeX']], 'libgoocanvas2-perl': ['Perl-bindningar för GooCanvas2 med Glib::Object::Introspection', ['GooCanvas2 är en ritytekomponent för Gtk3 som använder 2D-biblioteket Cairo för att rita. Detta är en enkel och grundläggande implementation av denna utmärkta ritytekomponent.', 'För mer information, se https://wiki.gnome.org/action/show/Projects/GooCanvas', 'För information om hur du använder GooCanvas2, läs API-referensen på https://developer.gnome.org/goocanvas/unstable/']], 'libeatmydata1': ['Delat bibliotek för eatmydata (inaktiverar fsync och liknande anrop)', ['Detta paket innehåller själva LD_PRELOAD-biblioteket (libeatmydata) som krävs för att eatmydata-paketet ska fungera. Användare vill vanligtvis använda eller vara beroende av eatmydata-paketet i stället för detta paket. Se därför dess beskrivning för mer information.']]}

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
