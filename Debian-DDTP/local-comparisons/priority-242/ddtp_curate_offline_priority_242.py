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
EXPECTED_SOURCE = {'libosp5': '268e12896aef0ad86786d9cac700ea70d36cb4f0a5823eacd41810b22242e7a9', 'python3-pyflakes': '23ecb0dbc25e552fc0d2803432a596ea4427cb204656929cdc080012914340a9', 'five-or-more': 'e944c12c3b348c76ac395a00268591a526818e357c74bb1b95beeea80371cb8a', 'python3-slugify': '2d1018dfe8469368e6ba294f48ecadd0b3551e3de36e3e1b87524daad2701218', 'intel-gpu-tools': '814a78bc1e89a50278ffccc90e22111d32c0361fe0009a88115dce91fd4d3d47', 'python3-mpi4py': '608e5b8332d584770689779e705b3fd281c73eda980bad058c16aa1977c5f0ac'}
TEXT = {'libosp5': ['Körningsbibliotek för OpenJade-gruppens SP-svit', ['Det här är SP-svitens gemensamma bibliotek för körningsstöd. C++-biblioteket innehåller funktioner för entitetshantering och parsning samt andra funktioner som är användbara för utveckling med SGML, XML och DSSSL.', 'Det här delade biblioteket används av paketen opensp och openjade.']], 'python3-pyflakes': ['Passiv kontroll av Python 3-program – Python-moduler', ['Pyflakes analyserar Python-program och upptäcker olika fel. Det arbetar genom att parsa källfilen utan att importera den och är därför säkert att använda på moduler med sidoeffekter. Det är också mycket snabbare.', 'Till skillnad från PyLint kontrollerar Pyflakes endast logiska fel i program. Det kontrollerar inte kodstil.', 'Detta är Python 3-biblioteksversionen.']], 'five-or-more': ['Skapa färgade linjer med minst fem objekt', ['Det här är en GNOME-port av det en gång så populära spelet ”Color Lines”.', 'Målet med spelet är att så ofta som möjligt rada upp fem eller fler objekt av samma färg och form så att de försvinner.']], 'python3-slugify': ['Python-modul som skapar rena, URL-säkra sluggar', ['Python3-slugify är ett Python 3-bibliotek som skapar rena, URL-säkra sluggar från Unicode-strängar. Det är utformat för att vara enkelt och flexibelt, med bästa möjliga försök att skapa sluggar och omfattande anpassningsmöjligheter. python3-slugify tillhandahåller kärnbiblioteket för Python 3 för att skapa rena, URL-säkra sluggar från Unicode-strängar.']], 'intel-gpu-tools': ['IGT GPU Tools (verktyg, metapaket)', ['IGT GPU Tools är en samling verktyg för utveckling och testning av DRM-drivrutiner. Många testsviter på makronivå används för att testa drivrutinerna, däribland xtest, rendercheck, piglit och oglconform, men det kan vara svårt att spåra fel från dem till kärnändringar. Många kräver komplicerade byggförfaranden eller särskilda testmiljöer för att ge användbara resultat. Därför innehåller IGT GPU Tools verktyg och tester på låg nivå särskilt för utveckling och testning av DRM-drivrutiner.', 'Metapaketet installerar paketet igt-gpu-tools.']], 'python3-mpi4py': ['Bindningar till standarden Message Passing Interface (MPI)', ['MPI för Python (mpi4py) tillhandahåller bindningar till standarden Message Passing Interface (MPI) för programmeringsspråket Python, vilket gör det möjligt för alla Python-program att utnyttja flera processorer.', 'mpi4py bygger på MPI-1/MPI-2-specifikationen och tillhandahåller ett objektorienterat gränssnitt som nära följer MPI-2:s C++-bindningar. Det stöder punkt-till-punkt-kommunikation (sändningar, mottagningar) och kollektiv kommunikation (utsändningar, spridningar, insamlingar) för alla Python-objekt som kan serialiseras med pickle, samt optimerad kommunikation för Python-objekt som exponerar gränssnittet för enstaka buffertsegment (NumPy-matriser, inbyggda bytes-, sträng- och matrisobjekt).']]}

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
