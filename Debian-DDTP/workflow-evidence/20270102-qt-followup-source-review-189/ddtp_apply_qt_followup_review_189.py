#!/usr/bin/env python3
"""Apply pinned local source-review corrections, preserving the original long text."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL,connect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
from ddtp_comparison_locks import comparison_group_lock
from ddtp_package_flags import flag

TEXT={'qml6-module-qtquick-tooling': ('Qt 6 QML-modul för Qt Quick Tooling', 'Preserved Qt Quick Tooling as a product name.'), 'libqt5network5t64': ('Qt 5-modul för nätverk', 'Clarified portability of network programming and retained QtNetwork.'), 'libqt6svgwidgets6': ('Qt 6-bibliotek för SVG Widgets', 'Preserved SVG Widgets and the Scalable Vector Graphics name.'), 'libqt5quick5': ('Qt 5 Quick-bibliotek', 'Preserved the Qt Quick product name.'), 'qttranslations5-l10n': ('Översättningar för Qt 5', 'Clarified translations for Qt and its base applications.'), 'libqt6openglwidgets6': ('Qt 6-modul för OpenGL Widgets', 'Preserved OpenGL Widgets and distinguished rendering from display.')}
PINNED={'qml6-module-qtquick-tooling': ('8f81502cbdcdf5729b753e268a95cea9dacc8c2bc52399e0b339d845f44592aa', '76415f74e12a1558b231dc3efb9a6bc2f339a22e3977f880e2509fcc4ed1c7e3'), 'libqt5network5t64': ('86d696eb90edf1669a79fe849ed5ba7371b0ba87e1225de63867294caeaf4c4a', 'a16660c60bf91209372f9ed6f060173260481a7c708ff354da97213a4a6e23b6'), 'libqt6svgwidgets6': ('518b5a18725746fd628303181e68b936c0674fa9f8d6211859acbf4b6c3423b6', '42ab2b248c15917c805bf2345a10a81186713a8d6fd8319c638501d34beadb1a'), 'libqt5quick5': ('f176d44206a4c2b806ee771b575f148dbb45f58e4de65e68ad364d1c05a4ac47', 'ba4c7a1af53ef954ca1f7045b28ba67c43aa1c813c66c1fca20702c208c22354'), 'qttranslations5-l10n': ('f9f7bbdd90c64654623b371c23d6e58dc411848cce44a36b11abed1dc58bfdfd', '124abf088f8ab13da1a88a7eda23281f60833ff3306fcb3f6d5171c92d938749'), 'libqt6openglwidgets6': ('51eedb917973f62a3f65b626735697c2e8d4703c5861af1cd0ed886c75b310f3', '92caa6c930d6bab06fe03a1baf15d2603acfb9ba0eb4b8049fbce742fe026210')}
REPLACEMENTS={'libqt5network5t64': [('klasser som gör nätverksprogrammering enklare och\n plattformsoberoende.', 'klasser som underlättar plattformsoberoende\n nätverksprogrammering.')], 'libqt6svgwidgets6': [('Skalbar Vector Graphics', 'Scalable Vector Graphics'), ('grafik och grafiska applikationer i XML', 'grafik och grafiska program i XML.'), ('Qt 6 SVG Widgets bibliotek.', 'Qt 6-biblioteket SVG Widgets.')], 'qttranslations5-l10n': [('basappar, såsom', 'grundläggande program, såsom')], 'libqt6openglwidgets6': [('Modulen OpenGL widgets tillhandahåller widgeten för visning av OpenGL-grafik.', 'Modulen OpenGL Widgets innehåller den grafiska komponenten för rendering av OpenGL-grafik.')]}

def main():
 idx=package_index();signed=signed_pairs();db=connect()
 try:
  from ddtp_build_debian_fallback import INDEX,descriptions
  from ddtp_signed_published_sources import canonical
  wanted={json.loads(r[0])['description_md5'] for n,(src,c) in PINNED.items()
          for r in db.execute('select item from jobs where package=? and source=? and candidate=?',(n,src,c))}
  signed_english={}
  for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
   for md5,pkg,lines in descriptions(path):
    if md5 not in wanted or not lines[0].startswith('Description-en: '):continue
    short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
     signed_english[md5]=(canonical(short),canonical(long))
  jobs=[]
  for name,(short,note) in TEXT.items():
   source,old=PINNED[name]
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='model_pending'",(name,source,old)).fetchone()
   assert row,(name,'revision changed')
   item=json.loads(row[0]);md5=item['description_md5']
   assert md5 in idx.get(name,set()) and md5 not in signed
   assert signed_english.get(md5)==(canonical(item['original_short']),canonical(item['original_long']))
   assert sha(item['original_short'],item['original_long'])==source and candidate_sha(item)==old
   import textwrap
   long=item['candidate_long']
   for oldtext,newtext in REPLACEMENTS.get(name,[]):
    assert oldtext in long,(name,oldtext)
    long=long.replace(oldtext,newtext)
   # Keep paragraph separators and list formatting intact while wrapping prose.
   paragraphs=long.split('\n .\n')
   long='\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',subsequent_indent=' ') for p in paragraphs)
   revised=dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
   validate(revised)
   assert not structure_issues(item['original_long'],revised['candidate_long'])
   assert not issues(revised) and not triage(revised)['issues'],(name,issues(revised),triage(revised)['issues'])
   new=candidate_sha(revised);assert new!=old
   jobs.append((name,source,old,new,revised,note))
  raw=(json.dumps([r[4] for r in jobs],ensure_ascii=False,indent=2)+'\n').encode()
  batch=SPOOL/('batch-'+hashlib.sha256(raw).hexdigest()[:20]+'.json')
  if not batch.exists():batch.write_bytes(raw)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],cwd=ROOT,check=True)
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
  checks={r['package']:r for r in qa['rows']}
  for name,source,old,new,item,note in jobs:
   q=checks[name];assert q['source_sha256']==source and q['candidate_sha256']==new
   assert q['all_five_reports_current'] and not q['lint_errors']
  locks=[(0,('yeager',n,s,o),i) for n,s,o,_,i,_ in jobs]
  with comparison_group_lock(locks,'yeager') as locked:
   assert len(locked)==len(jobs),'Revision locked'
   with db:
    for name,source,old,new,item,note in jobs:
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='model_pending'",(name,source,old)).fetchone()
     assert row and not db.execute('select 1 from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='model_pending'",(name,source,old)).rowcount==1
     ev=dict(package=name,source_sha256=source,candidate_sha256=new,status='local_assistant_compared',
       compared_at=time.time(),independent_account_review=False,manual_note=note,item=item,
       qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')),previous_candidate_sha256=old)
     db.execute("insert into jobs(package,source,candidate,rank,release,item,status,evidence,retry) values(?,?,?,?,?,?,'assistant_compared',?,0)",
       (name,source,new,item['popcon_rank'],row[0],json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False)))
  evidence=dict(batch=batch.name,batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[
   dict(package=n,source_sha256=s,previous_candidate_sha256=o,candidate_sha256=c,manual_note=note,
    independent_account_review=False,live_submission=False) for n,s,o,c,_,note in jobs])
  (ROOT/'DDTP-qt-followup-review-189.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
