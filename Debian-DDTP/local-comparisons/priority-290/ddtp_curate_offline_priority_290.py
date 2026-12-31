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
EXPECTED_SOURCE = {'libsqlite3-mod-spatialite': '7ce8d5b3c6c8e5ffa7214aef4c26855452f84bdec2b2e76768d7768b3fe41333', 'tex-gyre': '6a3d24fee96aed9ace9370456e46b28512a7e1a65b247297160f7b19acd7298c', 'python3-qgis-common': '9a130024c5c01b9aaafcc4dca2f292c5e8d96085e3041d821db57691fc738a27', 'node-y18n': '2b73efee7d807acf7620cf5d4d2a57c17a5a96f6654762e1fad072df40faea68', 'python3-cookiecutter': '8c18e5ae161dd2502dda845dab4bd91043db9d0be06519ebc547213b45ba4a1c', 'python3-qgis': '827235428b3fe1eb470aa7d3142c60f64308f249bddbc8caa3f74c74c8935849'}  # gitleaks:allow (public source hashes)
TEXT = {'libsqlite3-mod-spatialite': ['Geospatialt tillägg för SQLite – laddningsbar modul', ['Tillägget SpatiaLite gör att SQLite kan hantera rumsliga data (geometri) enligt OpenGIS-specifikationerna, med stöd för både WKT- och WKB-formaten.', 'SpatiaLite innehåller också Virtualshape och Virtualtext för åtkomst till shapefiler och CSV-/textfiler som virtuella tabeller.', 'Detta paket innehåller den laddningsbara tilläggsmodulen för SQLite 3.']], 'tex-gyre': ['Skalbara PostScript- och OpenType-teckensnitt baserade på URW Fonts', ['Projektet TeX Gyre följer i spåren av Latin Modern och syftar till att tillhandahålla en rik samling diakritiska tecken för att täcka så många latinskt baserade skriftsystem som möjligt.', 'Detta paket tillhandahåller TeX-stöd och Type1-teckensnitt (PostScript). Om endast OpenType-teckensnitten behövs, se paketet fonts-texgyre (och fonts-texgyre-math).', 'Se beskrivningen av paketet fonts-texgyre för mer information.']], 'python3-qgis-common': ['Pythonbindningar till QGIS – arkitekturoberoende filer', ['QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och visar databaser med geografisk information.', 'Detta paket innehåller arkitekturoberoende filer för QGIS Pythonbindningar.']], 'node-y18n': ['Grundläggande internationaliseringsbibliotek som används av yargs', ['Inspirerat av i18n-modulen för Node.js.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'python3-cookiecutter': ['Skapa projekt från projektmallar (Python 3-modul)', ['Cookiecutter är ett kommandoradsverktyg som skapar projekt från projektmallar, till exempel ett Python-paketprojekt från en mall för ett sådant projekt.', 'Det kan också användas som en Python-modul. Det stöder lokala mallar och fjärrmallar. Mallarna hanteras med Jinja2 och de mallbaserade projekten kan skrivas i valfritt språk (Python, Ruby, JavaScript, C, HTML, PostScript med flera).', 'Detta paket innehåller modulen för Python 3.']], 'python3-qgis': ['Pythonbindningar till QGIS', ['QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och visar databaser med geografisk information.', 'Detta paket innehåller filerna för Python-stödet.']]}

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
