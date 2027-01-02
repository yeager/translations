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

TEXT={'qml6-module-qtquick-shapes': ('Qt 6 QML-modul för Qt Quick Shapes', 'Preserved the Shapes product name and described stroked and filled paths, quadratic/cubic curves and arcs.'), 'libqt6concurrent6': ('Qt 6-modul för samtidig körning', 'Preserved QtConcurrent and clarified concurrent execution of program code.'), 'libqt6quickwidgets6': ('Qt 6-bibliotek för Qt Quick Widgets', 'Preserved Qt Quick Widgets and corrected the QtDeclarative identifier.'), 'qml6-module-qtqml-models': ('Qt 6 QML-modul för QtQml Models', 'Preserved QtQml Models and clarified the types previously in Qt Quick.'), 'qml6-module-qtqml-workerscript': ('Qt 6 QML-modul för QtQml WorkerScript', 'Preserved the WorkerScript product name and corrected QML-modul.'), 'libqt6quickshapes6': ('Qt 6-bibliotek för Qt Quick Shapes', 'Preserved the Qt Quick Shapes product name.')}
PINNED={'qml6-module-qtquick-shapes': ('c05e7073cf0cf02a700a0eb72f74791276559d47c4acc401287e067fe73b8582', '60b4f40742db229c57d85bd31c3725da87a26f8866b91bc22b8bb343b1099181'), 'libqt6concurrent6': ('1cee288a9913ef6a775c13fb3577f851c003b4dd82a14a126c473b230daa5ec2', '6f0af104198783aec99f0aa828091ce11816376c07009134e136b405c20417d1'), 'libqt6quickwidgets6': ('1084b7afa9e50f4629f5c82811d9ead06a2b535da9d9dc6ef27bc1aaa902e4b6', 'a267ac74b49f7dbb14a0e9c730ce978865666f724bd13dcb63c46dbcf649cdad'), 'qml6-module-qtqml-models': ('0dfe2592923ccd53c3f1ef151b795362eb93d3634256add93a4fa43c37a02e56', 'b3c0d41c05af41be2ca384549871cf013f3c4d55f2d1a832b6ae06c27ab44baa'), 'qml6-module-qtqml-workerscript': ('30776c2df1495a2848ced99257792d1d5eb343e49ce6dca7529bce90bfe82b7d', 'ad537174286e051a4fc06766651e1e114d04fa9dfc50610fa9ad6ea113957b76'), 'libqt6quickshapes6': ('04ef7602250052ee185eb91723cdf944f6ce06abb2ab2255be5b1a6e379aab5e', '424ffdf5f2e56cc65954db481daf71729b461ad9df1dfc7a68c317b41e581af9')}
LONG={'qml6-module-qtquick-shapes': 'Insticksprogrammet Shapes gör det möjligt att lägga till banor med konturer eller fyllning i Qt Quick-scener. Banorna kan bestå av linjer, andragradskurvor, tredjegradskurvor och bågar.', 'libqt6concurrent6': 'QtConcurrent-modulen innehåller funktioner som stöder samtidig körning av programkod.', 'libqt6quickwidgets6': 'Detta paket innehåller Qt Quick Widgets-biblioteket för QtDeclarative-modulen.', 'qml6-module-qtqml-models': 'Models-modulen innehåller typer som tidigare fanns i Qt Quick-modulen.', 'qml6-module-qtqml-workerscript': 'Denna QML-modul innehåller typer för att använda arbetsskript.'}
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
   if name in LONG:
    intro,tail=long.rsplit('\n .\n',1)
    long=intro+'\n .\n'+textwrap.fill(LONG[name],79,initial_indent=' ',subsequent_indent=' ')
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
  (ROOT/'DDTP-qt-next-review-183.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
