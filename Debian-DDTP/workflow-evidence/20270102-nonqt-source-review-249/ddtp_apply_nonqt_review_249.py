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

TEXT={'python3-pastedeploy-tpl': ('Ladda, konfigurera och sammanställa WSGI-applikationer och servrar (mallar)', 'Corrected WSGI action list and template name.'), 'libharfbuzz-raster0': ('Textformningsmotor för OpenType – rasterbibliotek', 'Clarified OpenType shaping and rasterization.'), 'libqcustomplot2.1': ('Qt C++-komponent för diagram', 'Corrected plotting quality and Qt version.'), 'openrazer-driver-dkms': ('OpenRazer-drivrutiner för kringutrustning (DKMS)', 'Corrected DKMS and kernel source terminology.'), 'rlwrap': ('Kommandoradsomslag för readline', 'Clarified readline command-line wrapper.'), 'python3-backcall': ('Återanropsfunktioner för Python', 'Corrected callback signatures and adaptation.'), 'r-cran-latticeextra': ('GNU R-paket med ytterligare grafiska visningar baserade på lattice', 'Clarified lattice display methods.'), 'r-cran-viridis': ('GNU R-paket för färgkartor från matplotlib', 'Corrected perceptually uniform color map description.')}
PINNED={'python3-pastedeploy-tpl': ('2b828fdc1cfb2edc4f597f7d29f6de70f9c273c37d1227c50d623a8688c9cddf', '609b766e2bc42b896066a85c90e17e82c73c4ee5a231766a072f36e5f12c4141'), 'libharfbuzz-raster0': ('c5109e8a78d0c56ec302ac0bfd0474fd06ebd462dafa7429418f4868514e083d', 'cb06b6ac8f1fb4b71b75ea593e6f188639b8ce5a58d11628a628f94c065043e0'), 'libqcustomplot2.1': ('12c388d37e280a36eaa2abd94e65c6abcaa2263b43e80af0e40220a9216536df', '35c18275a78ad61dccfd385b6dde6e7bf4bc5418dd0c140733aa41772305478a'), 'openrazer-driver-dkms': ('6eebc7fbb206184c97532e78d71e492b230286c5d01627a123f8f2b8daaf6e1a', '52dd78f094d7c66137a2ef5dca418c30f83941099b35564ff67726ba11c2e9af'), 'rlwrap': ('f30feaf84fe162ac3ee40a3d1a820117d5fa2ce525e83814abd2c037e547d307', 'f49778bff20fa8a23f9c1a521120ef1a92a8ec79998099ca8ff119febd49d8de'), 'python3-backcall': ('12d8ae63628af9aca97b842112907b2da53b495242eb018958af67c14ee79439', '3cdf4ab8ddb90d846901590cbb69155cd026466d69c522905787ce442897b424'), 'r-cran-latticeextra': ('443b930a6a0003d19ef53235906fa835b01eba8f19f5924a655fa0f981405d66', 'd18f0ca1e1daa8e61032ab5123f8bce4a26e0556a86258c610b4931de875932e'), 'r-cran-viridis': ('25bbdb85d4a4a5932afbbf5b975bad42f448a1d3fdd7395634da219deed9ea1d', 'bd38e8e3b207b5181589c8d29cf734636dc1a7e565f21477d49a18fc15997774')}
LONGS={'python3-pastedeploy-tpl': ' Paste Deployment är ett system för att hitta och konfigurera\n WSGI-applikationer och servrar. För användare av WSGI-applikationer\n tillhandahåller det en enda, enkel funktion (loadapp) för att ladda en\n WSGI-applikation från en konfigurationsfil eller ett Python Egg. För\n leverantörer av WSGI-applikationer kräver det endast en enda, enkel\n ingångspunkt till din applikation, så att användarna av applikationen inte\n behöver exponeras för implementeringsdetaljerna i din applikation.\n .\n Detta paket innehåller Paste Deploys paster-mall.', 'libharfbuzz-raster0': ' HarfBuzz är en implementation av OpenType Layout-motorn (även kallad layoutmotor)\n och den skriftspecifika logiken (även kallad formningsmotor).\n .\n Detta paket innehåller biblioteket för rasterisering av glyfer till A8 /\n BGRA32-avbildningar.', 'libqcustomplot2.1': ' QCustomPlot är ett diagrambibliotek som fokuserar på tilltalande\n tvådimensionella diagram av publiceringskvalitet och erbjuder hög prestanda\n för visualisering i realtid.\n .\n Detta paket byggdes med Qt5-biblioteken.', 'openrazer-driver-dkms': ' OpenRazer är en samling GNU/Linux-drivrutiner för Razer-enheter. Stödda\n enheter inkluderar tangentbord, möss, musmattor, headset och olika andra\n enheter.\n .\n Paketet tillhandahåller källkoden för OpenRazers kärnmodul som ska byggas med\n DKMS. Kärnkällor eller headerfiler krävs för att kompilera modulen.\n .\n Läs Felsökningsguiden i /usr/share/doc/openrazer-driver-dkms/README.Debian.', 'rlwrap': ' Detta paket innehåller ett litet verktyg som använder GNU Readline-biblioteket\n för att möjliggöra redigering av tangentbordsinmatning för alla andra\n kommandon. Inmatningshistoriken sparas mellan olika anrop, separat för varje\n kommando. Historikkomplettering och sökning fungerar som i bash och\n kompletteringsordlistor kan anges på kommandoraden.', 'python3-backcall': ' Specifikation för återanropsfunktioner som skickas till ett API.\n Tillhandahåller en mekanism för att specificera återanropets signatur med\n hjälp av en prototypfunktion och anpassar återanrop med onödiga\n argument så att de är kompatibla med den ursprungliga signaturen.', 'r-cran-latticeextra': ' Detta CRAN-paket tillhandahåller generiska funktioner och standardmetoder för\n visningar baserade på trellis.', 'r-cran-viridis': ' Viridis-paketet tillhandahåller en port av de nya färgkartorna för matplotlib\n (viridis (standard), magma, plasma och inferno) till R. matplotlib\n <http://matplotlib.org/> är ett populärt diagram-bibliotek för Python.\n Färgkartorna är utformade på ett sådant sätt att de analytiskt kommer att vara\n perceptuellt enhetliga, både i färg och när de omvandlas\n till svartvitt. De är också utformade för att uppfattas av läsare med den\n vanligaste formen av färgblindhet.'}
REPLACEMENTS={}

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
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).fetchone()
   assert row,(name,'revision changed')
   item=json.loads(row[0]);md5=item['description_md5']
   assert md5 in idx.get(name,set()) and md5 not in signed
   assert signed_english.get(md5)==(canonical(item['original_short']),canonical(item['original_long']))
   assert sha(item['original_short'],item['original_long'])==source and candidate_sha(item)==old
   import textwrap
   long=LONGS[name]
   for oldtext,newtext in REPLACEMENTS.get(name,[]):
    assert oldtext in long,(name,oldtext)
    long=long.replace(oldtext,newtext)

   import textwrap
   long='\n'.join('\n'.join(textwrap.wrap(line,79,initial_indent='',subsequent_indent=' ',break_on_hyphens=False)) if len(line)>80 else line for line in long.split('\n'))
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
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).fetchone()
     assert row
     existing=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     assert not existing or existing[0]=='superseded',(name,existing and existing[0])
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).rowcount==1
     ev=dict(package=name,source_sha256=source,candidate_sha256=new,status='local_assistant_compared',
       compared_at=time.time(),independent_account_review=False,manual_note=note,item=item,
       qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')),previous_candidate_sha256=old)
     if existing:
      ev['prior_revision_evidence']=json.loads(existing[1] or '{}')
      assert db.execute("update jobs set status='assistant_compared',item=?,evidence=?,retry=0 where package=? and source=? and candidate=? and status='superseded'",
       (json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False),name,source,new)).rowcount==1
     else:
      db.execute("insert into jobs(package,source,candidate,rank,release,item,status,evidence,retry) values(?,?,?,?,?,?,'assistant_compared',?,0)",
       (name,source,new,item['popcon_rank'],row[0],json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False)))
  evidence=dict(batch=batch.name,batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[
   dict(package=n,source_sha256=s,previous_candidate_sha256=o,candidate_sha256=c,manual_note=note,
    independent_account_review=False,live_submission=False) for n,s,o,c,_,note in jobs])
  (ROOT/'DDTP-nonqt-review-249.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
