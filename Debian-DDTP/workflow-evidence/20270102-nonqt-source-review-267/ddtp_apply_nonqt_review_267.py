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

TEXT={'python3-mailmanclient': ('Python-bindningar för Mailman3:s REST-API (Python 3-version)', 'Corrected API and server wording.'), 'r-cran-rlrsim': ('Exakta likelihoodkvottest för blandade och additiva modeller i GNU R', 'Clarified restricted likelihood ratio tests.'), 'r-cran-dials': ('Verktyg för att skapa värden för inställningsparametrar', 'Corrected tuning parameter terminology.'), 'libxsom-java': ('Java-biblioteket XML Schema Object Model', 'Corrected Java library synopsis.'), 'dupeguru': ('GUI-verktyg för att hitta dubblettfiler i ett system', 'Clarified approximate filename matching.'), 'libsdl2-net-2.0-0': ('Nätverksbibliotek för Simple DirectMedia Layer 2 – bibliotek', 'Corrected cross-platform library description.'), 'libimage-size-perl': ('Modul för att bestämma bildstorlekar i flera vanliga format', 'Corrected image format family terminology.'), 'libjson-validator-perl': ('Modul för att validera data mot ett JSON-schema', 'Corrected JSON Schema draft and YAML parsing wording.')}
PINNED={'python3-mailmanclient': ('0f612273f4087831b3723054bb5e3c69a61b713ec185da883683ad206a15bf0e', '6f2d61c6024fbc3fa330603cc38d8e5d22d2ea7bffa2f62394476c90e570dbfd'), 'r-cran-rlrsim': ('38b5c3bdfbfa8c297aa39a828d312395e0326c70e0ec6c84b2fe777353b3d5a3', 'd2dae8038b91e194f3be7f9d1de88301244cc6492cfa65d77f79b5fc58a9b797'), 'r-cran-dials': ('e67d7fc46bafbc9ab7ea9c7d4581814f95b8c3b5c184311ac8f88af6c1562bd7', 'cccf8990bb7499b0b8b5d882544c9f5f801b9348cdecb61dd2961f73a7ad9a2a'), 'libxsom-java': ('a1e6574db2c301eedea03ec0e97176506aeb84a9fe8e2e8d76315fc41fe87748', '719516183d7a9c6b2188e68eda3d2b920db85eb36d32fd95b5952aab1345d6b0'), 'dupeguru': ('3d15592f64f8d1de901e80bbffe54f36e8d302752b8c58f502248373e1457117', '02766dfa6dfcc34ed16c453e3513e138e1624aa2ea871ed9926f0055d494482e'), 'libsdl2-net-2.0-0': ('8985d9d9e6aa6c3983fa6af0b50e13af89206944dcb0cd120f79221cc258a316', 'abeb78439e51ca3913373cfb191bbce7c3b5d89ecdb37b25a2e0a7f258e6dde7'), 'libimage-size-perl': ('5981703ea8d36c295d761557ceda036b0846a21a151ff78d1f87a05c31fdd7e8', 'f10ea6db8f4fb32daf63ded506a2fb798b5f44a3e2858ca37830e318678fd30a'), 'libjson-validator-perl': ('a862ae9d8f01c4b03287879c9f7aca56591e4dec6767b59ecca46a3c79c50f3d', '008c4071558b2fa61c8aeea83c48445cc0af4bee7d75bfd4b36dad9abba5efd6')}
LONGS={'python3-mailmanclient': ' Mailmanclient tillhandahåller det officiella REST-API:et för att interagera\n med Mailman3-servern. Biblioteket krävs av de officiella webbgränssnitten\n för att bläddra i arkiv och administrera en server.\n .\n Detta paket innehåller Python 3-versionen av biblioteket.', 'r-cran-rlrsim': ' Snabba, simuleringsbaserade exakta (restrikterade) likelihoodkvottest\n för att testa förekomsten av varianskomponenter/icke-parametriska termer i\n modeller anpassade med nlme::lme(), lme4::lmer(), lmeTest::lmer(),\n gamm4::gamm4(), mgcv::gamm() och SemiPar::spm().', 'r-cran-dials': ' Många modeller innehåller inställningsparametrar (dvs. parametrar som inte\n kan skattas direkt från data). Dessa verktyg kan användas för att definiera\n objekt för att skapa, simulera eller validera värden för sådana parametrar.', 'libxsom-java': ' XML Schema Object Model (XSOM) är ett Java-bibliotek som gör det möjligt\n för applikationer att enkelt analysera XML Schema-dokument och undersöka\n informationen i dem. Det är avsett för applikationer som behöver ta emot\n XML Schema som indata.', 'dupeguru': ' dupeGuru är ett verktyg för att hitta dubblettfiler på datorn.\n .\n Det kan skanna antingen filnamn eller innehåll. Vid skanning av filnamn\n används en algoritm för ungefärlig matchning som kan hitta dubbla filnamn\n även när de inte är exakt lika.\n .\n dupeGuru kan anpassas så att dess matchningsmotor hittar just den typ av\n dubbletter som du söker.', 'libsdl2-net-2.0-0': ' Detta är ett litet plattformsoberoende nätverksbibliotek på låg nivå som\n kan användas tillsammans med biblioteket Simple DirectMedia Layer.\n .\n Detta paket innehåller det delade biblioteket.', 'libimage-size-perl': ' Image::Size är en Perl-modul som kan bestämma bildstorlekar i flera vanliga\n format. Den hanterar XPM, XBM, GIF, JPEG, PNG, MNG, familjen av\n PPM-format (PPM/PGM/PBM), TIFF, FlashMX (Shockwave Flash version 6),\n WMF/EMF med flera.\n .\n Den stöder ytterligare filtyper via Image::Magick, och det medföljande\n skriptet "imgsize" ger åtkomst till Image::Size från skalet.', 'libjson-validator-perl': ' JSON::Validator är en klass för att validera data mot JSON-scheman. Den\n kan användas i stället för JSON::Schema om du behöver validera data mot\n utkast 4 av JSON-schemaspecifikationen.\n .\n JSON::Validator kan läsa in JSON-scheman i flera format, såsom vanliga\n Perl-datastrukturer eller filer på disk eller webben i JSON/YAML-format.\n JSON tolkas med Mojo::JSON, medan YAML tolkas med valfria moduler som måste\n installeras manuellt. JSON::Validator söker efter YAML-modulerna i följande\n ordning: YAML::XS, YAML::Syck. Ordningen bestäms av vilken modul som\n presterar bäst och kan därför ändras i framtiden.'}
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
  (ROOT/'DDTP-nonqt-review-267.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
