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

TEXT={'libpam0g-dev': ('Utvecklingsfiler för PAM', 'Corrected PAM header-file and application authentication wording.'), 'python3-pyuca': ('Unicode-sorteringsalgoritm (UCA) för Python 3', 'Clarified collation and multilevel string comparisons.'), 'libmodule-runtime-conflicts-perl': ('Modul för att ange konflikter för Module::Runtime', 'Corrected module release and conflict-checking wording.'), 'r-cran-ggplot2': ('Skapa eleganta datavisualiseringar med Grammar of Graphics', 'Clarified declarative graphics and aesthetic mappings.'), 'libcairo-perl': ('Perl-gränssnitt till grafikbiblioteket Cairo', 'Corrected graphics operations and affine transformations.'), 'ruby-mini-portile2': ('Enkel portliknande lösning för utvecklare', 'Clarified dependency builds and reproducible environments.'), 'libhtml-fromtext-perl': ('Modul för att märka upp vanlig text som HTML', 'Corrected HTML entities and markup terminology.'), 'r-cran-hmisc': ('Diverse funktioner för GNU R av Frank Harrell', 'Corrected data analysis and statistical utility terminology.')}
PINNED={'libpam0g-dev': ('9f34730bc45b1351b87a6e08592bbf26f5ef8aae0cda59a0e7da3406f5a2e9cd', '4cbfccdcf9bac2b9bb84ed2a9fbcbe0e4509d54d2ed17652eb46a62187ac437c'), 'python3-pyuca': ('75d262ec69feaee0b17a4e29e3301f3cf898f62df0044380406920bc3372d923', '440d71140ed071d349d90340a2c3e9a7b1ea4ad906e74ac74d6573f4373c8877'), 'libmodule-runtime-conflicts-perl': ('e1c8d328aaa871a51a0c2e77e3db17a458341760c5ae394160867eb32e5888a2', '35eca6a01b75fc6fa8cc0472aba29d3282996021ef51733551fe0dc88a4381b1'), 'r-cran-ggplot2': ('b80779f91af58906b9ba48d8bc186aac3991f7b4e07e8632acac548d62e08a51', '24d3f0a601dd4c336707a84ed0abe32f081401132c5df2b33ec7b6c0835d90b8'), 'libcairo-perl': ('bc265cf4bf0e907843397311c045cb5df62b8ddb965c96da85b1683d6ec1f7ce', 'e281cca9e14dbb088a5149ecc5ffad3fef4b4992b4dc02a296b7030f05df28a3'), 'ruby-mini-portile2': ('16295a548434a555946203b648ece98c7f8ce966dbe556d1f30fdca4a9faa5fd', 'f202ea4bf10f854b7551a40934aa5d0751bbb6a96aa61db4e77529135f0f21cf'), 'libhtml-fromtext-perl': ('d85677188ce008e8e20caa09e5a25727f3a81c16ce1021472e2fc1c49f4aa5e8', 'dcb7d2368fe126917505a1021de2c5a9c5728ce9adfae201bee9a1049c7950ef'), 'r-cran-hmisc': ('f8115fd61f992ee1a60c0674706b2004db7c437dfd56682b50a1486d66cb0d9f', '59d295512f3bb5803631335139728283eb23906e0ecc7c19c8fa686c63af9c2a')}
LONGS={'libpam0g-dev': ' Innehåller C-headerfiler och utvecklingsbibliotek för libpam, Pluggable\n Authentication Modules, ett bibliotek som låter den lokala\n systemadministratören välja hur program autentiserar användare.\n .\n PAM skiljer programmen från autentiseringsmekanismen. Det gör det\n möjligt att uppgradera autentiseringssystemet utan att kompilera om\n eller skriva om programmen.', 'python3-pyuca': ' Unicode Collation Algorithm definieras i Unicode Technical Report #10\n (UTR-10). Den anger en anpassningsbar metod för att jämföra två strängar\n som kan användas för att implementera sorteringsordningar för\n Unicode-alfabet.\n .\n Biblioteket är en Python-implementation av UCA som erbjuder särskilda\n funktioner för sortering av icke-engelska Unicode-strängar, såsom\n jämförelse på flera nivåer, kontraktion och expansion.\n .\n Detta paket tillhandahåller Pyuca för Python 3.', 'libmodule-runtime-conflicts-perl': ' Module::Runtime::Conflicts kontrollerar konflikter för Module::Runtime,\n vars senaste utgåva gjorde vissa versioner av Moose inkompatibla. Den\n anropas från Moose::Conflicts och moose-outdated.', 'r-cran-ggplot2': ' Ett system för att skapa grafik deklarativt, baserat på ”The Grammar\n of Graphics”. Du tillhandahåller data och anger för ggplot2 hur\n variabler ska mappas till estetiska egenskaper och vilka grafiska\n primitiver som ska användas. Systemet tar hand om detaljerna.', 'libcairo-perl': ' libcairo-perl ger åtkomst till biblioteket Cairo.\n .\n Cairo är ett 2D-grafikbibliotek med stöd för flera utmatningsenheter.\n Det är utformat för att ge enhetliga resultat på alla utmatningsmedier\n och utnyttjar skärmhårdvarans acceleration när den är tillgänglig,\n till exempel via X Render Extension.\n .\n Cairo-API:et ger operationer som liknar ritoperatorerna i PostScript\n och PDF. De omfattar att dra linjer längs och fylla kubiska\n Bézier-splines, transformera och sammanfoga genomskinliga bilder samt\n rita text med kantutjämning. Alla ritoperationer kan transformeras med\n valfri affin transformation, såsom skalning, rotation och skevning.\n .\n Mer information om Cairo finns på http://www.cairographics.org/.', 'ruby-mini-portile2': ' Det ger ett standardiserat och förenklat sätt att kompilera mot\n beroendebibliotek utan att störa systemet. Det är ingen allmän\n pakethanterare och är inte avsett att ersätta apt, MacPorts eller\n Homebrew.\n .\n Det är främst avsett att låta en biblioteksutvecklare återskapa en\n användares beroenden och miljö genom att ange en viss version av ett\n underliggande beroende som ska användas.', 'libhtml-fromtext-perl': ' Detta är Perl-modulen HTML::FromText från CPAN.\n .\n Som standard omvandlar den HTML-metatecken till motsvarande entiteter.\n Mer avancerade omvandlingar, som att dela texten i stycken eller märka\n upp punktlistor, kan utföras genom att ange lämpliga alternativ.', 'r-cran-hmisc': ' Hmisc-biblioteket innehåller många funktioner för dataanalys,\n avancerad grafik, hjälpoperationer, beräkning av urvalsstorlek och\n statistisk styrka, översättning av SAS-datamängder, imputering av\n saknade värden, avancerat tabellskapande, variabelklustring,\n hantering av teckensträngar, konvertering av S-objekt till LaTeX-kod,\n omkodning av variabler och bootstrap-analys av upprepade mätningar.'}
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
  (ROOT/'DDTP-nonqt-review-225.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
