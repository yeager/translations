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

TEXT={'libopus-dev': ('Utvecklingsfiler för Opus-kodekens bibliotek', 'Corrected Opus library headers, ranges and codec feature terminology.'), 'libgif-dev': ('Bibliotek för GIF-bilder (utvecklingsfiler)', 'Clarified GIFLIB development files.'), 'librlottie0-1': ('Bibliotek för rendering av vektorbaserade animationer och konst', 'Corrected designer and JSON-backed animation wording.'), 'libjs-jquery-cookie': ('Insticksprogram för jQuery-cookies', 'Corrected cookie plugin terminology.'), 'python3-pyls-spyder': ('Spyder-insticksprogram för Python Language Server', 'Preserved Spyder and Python Language Server names.'), 'python3-pyscard': ('Python 3-omslag för PC/SC-API:et', 'Corrected wrapper and example code wording.'), 'python3-qstylizer': ('Python-paket för stilmallar i PyQt/PySide', 'Clarified stylesheet creation and modification.'), 'silversearcher-ag': ('Mycket snabbt grep-liknande program, ett alternativ till ack', 'Corrected filename patterns and search performance wording.')}
PINNED={'libopus-dev': ('0810be2eea1b51dface641931a7728aa6d8d6ab9629f7703ce91164983130db1', '419235f20adc118fdf6fc24110bda5b87f9207179a7a6115e750aec3f92e1f9b'), 'libgif-dev': ('c092706731a391cbb06237a8b289f5c4aca5f3d668343f59d99f111fcd481027', '7ef627ae866521ee81f37949f3f7dea37bf8130342ea3f19314bb42fd790f27f'), 'librlottie0-1': ('035127237d1d8072d0d905d6d0bf2e88112a1dbfc1036894b533afa535661bf9', 'd31b53176830a8b9de303008f9213b4ac80663a65935b52fe53e5a2dd691f3b6'), 'libjs-jquery-cookie': ('ba720769a71027258f45693ef2211135fbe88270fbb5a2a5ac93d13ea57b09bb', 'e244d55ce76b1c88290f834272e91c38a8663a200f03f5e313ff17df2f31516b'), 'python3-pyls-spyder': ('409926e221845094c4ad0584ed7cf8ddc4eafcbd0571f8da04fac3d0bd65b8f2', 'fc01ae772f64c06bdc7f588b694df45bfba3cd5e70c3e809ce962dceff49fa9e'), 'python3-pyscard': ('8a27799462cf12c2405f9c510c8c3cc4fe05373b33af1fd3c22d202fa1db6cf3', 'a42222b5620b70faa668835846da69a10e049231058dbb686657b4345fb18334'), 'python3-qstylizer': ('5fe612fc61b9d91b918e32aa5338de13ab550127219bbfa60162c3ca5829e39c', '53a4237eebc964e26483b670d3dfab02a61b1659b1ad03f797c0b52366809ddf'), 'silversearcher-ag': ('b0152c480f2fb80a39c90502a852570d7d9fbe7f1d029706bb595a98ee469d97', '37b7ecdac31e873adc685d91319c42f6dc6ba4c27af59fcc3dc893c676aac9b1')}
LONGS={'libopus-dev': ' Opus-kodeken är utformad för interaktiv överföring av tal och ljud via\n internet. Den togs fram av IETF:s Codec Working Group och innehåller teknik\n från Skypes SILK-kodek och Xiph.Orgs CELT-kodek.\n .\n Den är avsedd för många interaktiva ljudtillämpningar, bland annat\n IP-telefoni, videokonferenser, spelchatt och direktsända musikframträdanden\n på distans. Den kan hantera allt från smalbandstal med låg bithastighet\n till stereomusik med mycket hög kvalitet. Funktionerna omfattar\n .\n Bithastigheter från 6 kb/s till 510 kb/s\n Samplingsfrekvenser från 8 till 48 kHz\n Ramlängder från 2,5 till 60 ms\n Stöd för både konstant (CBR) och variabel (VBR) bithastighet\n Ljudbandbredd från smalband till fullband\n Stöd för tal och musik\n Stöd för mono och stereo\n Stöd för upp till 255 kanaler (flerströmsramar)\n Dynamiskt justerbar bithastighet, ljudbandbredd och ramlängd\n God tålighet mot förluster och döljning av paketförluster (PLC)\n Implementation med flyttal och fastpunkt\n .\n Paketet innehåller headerfiler och utvecklingsfiler för Opus-biblioteket.', 'libgif-dev': ' GIFLIB är ett paket med portabla verktyg och biblioteksrutiner för\n arbete med GIF-bilder.\n .\n Paketet innehåller utvecklingsfilerna.', 'librlottie0-1': ' Lottie laddar och renderar animationer och vektorer som exporterats i\n bodymovins JSON-format. Sådan JSON kan skapas och exporteras från After\n Effects med bodymovin, från Sketch med Lottie Sketch Export och från\n Haiku.\n .\n Formgivare kan nu skapa och leverera vackra animationer utan att en\n ingenjör mödosamt återskapar dem för hand. Eftersom animationerna lagras\n i JSON är de mycket små men kan vara komplexa.', 'libjs-jquery-cookie': ' Ett enkelt, lättviktigt insticksprogram för att läsa, skriva och radera\n kakor.', 'python3-pyls-spyder': ' Detta paket innehåller ett insticksprogram som Spyder behöver.', 'python3-pyscard': ' Detta paket innehåller ett omslag för att använda PC/SC från ett\n Python 3-program. PC/SC (eller winscard eller pcsc) är ett API för\n kommunikation med smartkort och smartkortläsare.\n .\n Paketet innehåller också några kodexempel.', 'python3-qstylizer': ' qstylizer gör det möjligt att både skapa nya stilmallar och enkelt\n ändra befintliga med idiomatisk Python-kod.', 'silversearcher-ag': ' The Silver Searcher är ett grep-liknande program implementerat i C.\n Målet är att erbjuda ett bättre alternativ till ack.\n .\n Det söker efter mönster ungefär 3–5 gånger snabbare än ack.\n Det ignorerar filmönster från dina .gitignore- och .hgignore-filer.'}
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
  (ROOT/'DDTP-nonqt-review-212.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
