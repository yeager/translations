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

TEXT={'python3-fabio': ('In- och utmatningsbibliotek för bilder från 2D-röntgendetektorer – Python 3', 'Corrected detector image library and array terminology.'), 'libnjb5': ('Bibliotek för Creative Labs Nomad Jukebox', 'Corrected device protocol wording.'), 'icoextract-thumbnailer': ('Skapar miniatyrbilder av Windows-program', 'Corrected thumbnailer and executable wording.'), 'libfixposix4t64': ('Ersättningar för inkonsekventa delar av POSIX (körning)', 'Corrected POSIX behavior across Unix variants.'), 'libcamel1.2-dev': ('Utvecklingsfiler för libcamel', 'Corrected development header and messaging library wording.'), 'libghc-regex-tdfa-dev': ('Haskell-bibliotek för en taggad DFA-motor för reguljära uttryck', 'Corrected regex parsing and lazy input terminology.'), 'libopenhmd0': ('API och drivrutiner för immersiv teknik (delat bibliotek)', 'Corrected head-mounted display terminology.'), 'python3-gphoto2': ('Python-gränssnitt till libgphoto2 (Python 3)', 'Corrected binding and Python terminology.')}
PINNED={'python3-fabio': ('5c7a0f0f6764aa18c91dbb2c6859d4965c345bfd3ed5ecf8f492d410ad2f5252', '6376918f6c689749da79d4d0db599f6cefbef8bf22ef5222e6e525b698dcf00e'), 'libnjb5': ('fef56718c3363eb989f6cdcb15fe663f212c74e2beba2f3a7c941a2988e9f4b4', '71b7c96e893c72d4922bf93fb73429d5993da3bb5e1ec1d027f1594a4f1f3ebb'), 'icoextract-thumbnailer': ('80212ba7650c3d9754f4f82c84256b5edaf528f19c8ffbc42fb5290ec6ab5ed8', '18e259d64473669a19cb799522545dc5583924470009c24dd0fd7256e4e19bb3'), 'libfixposix4t64': ('1f39992a15e5296d4ffc6d28d9776c8b271e4b4d844e9b67e8b0cf6cc2625651', '8ced7534e858acccbb6b200431a17d9fbbdd9c79cab1ee19e074957cd9ca6e2b'), 'libcamel1.2-dev': ('4a74984f7ca1ff1165f87c0a70caebc808d8db719374fa12948b6c285e186ee6', '57f1d8a1f44c39faceaf7614c112ecb18acd90ee6acbed523d7e17e012337891'), 'libghc-regex-tdfa-dev': ('5ed686a68645987586db2d1157e6dc5f4690428f742d823b8425dd40206fc4f3', 'b8dd94a94eedc6face04557cafce5997d0a3da6fdd0162d5978c1fd3d2f06a59'), 'libopenhmd0': ('ecfcb4dcfbabfa66a794150e01ee75c73ddd86cc03c3f28765d7894fa4374f70', '695c0a6162a8ea0d47cd592776fb2d4934443d9c5cbdd18c1426ca41eed4a1f7'), 'python3-gphoto2': ('79e5a2003b82e511f901af9839fab97093d9148ba37037d507f707a59fb9e72d', '8bd052da686f0b731bf324c0ad347ab42c7cc26d0e58246b597c13a781b3bb15')}
LONGS={'python3-fabio': ' FabIO är ett in- och utmatningsbibliotek för bilder från 2D-röntgendetektorer\n och är skrivet i Python. FabIO stöder bilddetektorer från ett dussin företag\n (bland annat Mar, Dectris, ADSC, Hamamatsu och Oxford) och totalt 20 olika\n filformat (som CBF, EDF och TIFF). Det erbjuder ett enhetligt gränssnitt till\n deras huvuddata som en Python-ordbok och deras datamängder som en\n numpy-ndarray med heltal eller flyttal.\n .\n Detta är Python 3-versionen av paketet.', 'libnjb5': ' libnjb är ett C-bibliotek och API för kommunikation med Creative NOMAD\n JukeBox och Dell DJ för digitalt ljud. Protokollet som enheterna använder\n kallas förmodligen PDE (Portable Digital Entertainment protocol) hos\n Creative. Nyare enheter som använder Microsoft MTP (Media Transfer\n Protocol) stöds inte.\n .\n Detta paket innehåller det delade biblioteket.', 'icoextract-thumbnailer': ' icoextract är ett bibliotek som extraherar ikoner ur körbara Windows-filer\n (.exe/.dll/.mun).\n .\n Detta paket installerar en miniatyrbildsskapare för körbara Windows-filer\n för filhanterare som stöder Freedesktop.orgs miniatyrbildsskapare.', 'libfixposix4t64': ' Syftet med libfixposix är att erbjuda ersättningar för delar av POSIX vars\n beteende varierar mellan olika *NIX-varianter.\n .\n Detta paket innehåller det delade biblioteket.', 'libcamel1.2-dev': ' Detta paket innehåller headerfiler och ett statiskt bibliotek för\n libcamel.\n .\n Camel är ett allmänt meddelandebibliotek. Det stöder det standardiserade\n systemet för att ta emot och skicka meddelanden. Det är\n meddelandebakänden för Evolution.\n .\n Evolution är en integrerad programsvit från Novell, Inc. för e-post,\n kalender, uppgifter och adressbok.', 'libghc-regex-tdfa-dev': ' Ett alternativ i ren Haskell till GHC:s modul Text.Regex, med vissa\n förbättringar. Text.Regex-modulen överför data fram och tillbaka till\n C-arrayer för att anropa libc, vilket är alldeles för långsamt och strikt.\n .\n Denna modul tolkar strängar med reguljära uttryck med en Parsec-tolk och\n skapar en intern datastruktur (Text.Regex.Lazy.Pattern). Den omvandlas\n sedan till en DFA-tabell för matchning mot indatasträngen String eller\n FastPackedString. Indatasträngen förbrukas efter hand och kan därför vara\n godtyckligt lång eller komma från en oändlig källa.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libopenhmd0': ' OpenHMD syftar till att tillhandahålla ett API med fri och öppen källkod\n samt drivrutiner för immersiv teknik, såsom huvudmonterade displayer med\n inbyggd huvudspårning.\n .\n Detta paket tillhandahåller det delade biblioteket.', 'python3-gphoto2': ' Python-gphoto2 är ett omfattande Python-gränssnitt, eller en bindning,\n till libgphoto2. Det byggs med SWIG för att automatiskt generera\n gränssnittskoden. Det ger direkt åtkomst till nästan alla funktioner i\n libgphoto2, men ibland på ett sätt som inte är särskilt idiomatiskt i\n Python.\n .\n Detta paket installerar biblioteket för Python 3.'}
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
  (ROOT/'DDTP-nonqt-review-300.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
