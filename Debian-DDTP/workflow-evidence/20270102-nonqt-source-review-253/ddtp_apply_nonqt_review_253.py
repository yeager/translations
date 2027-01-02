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

TEXT={'libstringtemplate-java': ('Mallmotor för Java – StringTemplate', 'Corrected template engine and model-view separation.'), 'python3-trove-classifiers': ('Validerar klassificerare i paket för PyPI', 'Clarified PyPI classifiers.'), 'libkpim6tnef6': ('Bibliotek för hantering av TNEF-data', 'Clarified TNEF message properties and formatted text.'), 'libktnef-data': ('Bibliotek för hantering av TNEF-data – datafiler', 'Clarified TNEF data files.'), 'elpa-flycheck': ('Modern syntaxkontroll under redigering för Emacs', 'Corrected on-the-fly syntax checking.'), 'python3-skimage': ('Python 3-moduler för bildbehandling', 'Corrected image loading and transformations.'), 'libsdl-ttf2.0-0': ('TrueType-teckensnittsbibliotek för Simple DirectMedia Layer 1.2', 'Clarified TrueType shared library.'), 'r-cran-testthat': ('Enhetstestning för R', 'Corrected testing framework description.')}
PINNED={'libstringtemplate-java': ('262a2f9bac2f72890b34a96d1d51d750de5cba230f2b5a24396488659c567ede', 'd7a0d23b96f5e76a6ddc4050c0e4587f9438b3b4faa4bed9a1d99d11c98ddaab'), 'python3-trove-classifiers': ('6b10c2e272293b1b23b522ecb4c1e05e226ff2cfb68a7c2ffbd62a8f4b701402', 'e474fe0ae1885a0d49cef1c362650670047504dd01b7a10a1355dfebf720957e'), 'libkpim6tnef6': ('2afc1d5ec596760312a4b670e26d551eadbbc5bc0a26c476ae5c3cb967972a30', 'cd2ee0e382f559bd4671c9a8152030a5ba7938696ed1fc81cf2152e2de4cd206'), 'libktnef-data': ('7d8d04c670dfd8b45386e31b1ad3ea22116bccf1dd417f3555ef45c850d916de', 'e7792ce4a18389787cb3d7c3f481ad9d729dfac077c627ad62d43427aaf6faaa'), 'elpa-flycheck': ('ae5bca3229a0a1c040633f0f8f74b04687be85530ef6b2a99d8bb49294e3718b', 'f0cfcdc587a1abb6ff4a8503e9eab81b90fdd0bfbe28d36eec895203b439d71d'), 'python3-skimage': ('5d6bc9ca3484b83ca055dd1abc94402fee726ace41ae4548e81c3dbc3f4f2572', '4c1832391f3982f7dc671e32a3feaecb0e3f41ca0cf4afbb044254b9e8cacc2d'), 'libsdl-ttf2.0-0': ('e2cff53b2e5756f98066b804ff37a5246548aad6d952a7ea8b675afaeb06a8d5', '65fd17e2600d12e2923c2c65d8da76b7f05e975dff937fded513755e6c817ad8'), 'r-cran-testthat': ('63422449668a06b6101000fcfdb860bbea9f6f6b9857f5ee9d8f2767fd6ab278', 'af02764503eb717584134d77b31db5f83f0758fcd6427c8aa794953478bcaf19')}
LONGS={'libstringtemplate-java': ' StringTemplate är en mallmotor för Java för att generera källkod, webbsidor,\n e-post, eller någon annan formaterad textutmatning. StringTemplate är särskilt\n bra på kodgeneratorer för flera mål, flera webbplatsskal, och\n internationalisering och lokalisering.\n .\n Dess utmärkande egenskap är att den strikt upprätthåller modell-vy-separation\n till skillnad från andra motorer.', 'python3-trove-classifiers': ' Paketet tillhandahåller en kanonisk källa för klassificeringar på PyPI.\n .\n Klassificerarna kategoriserar projekt per PEP 301. Använd det här paketet för\n att validera klassificerare i paket som ska laddas upp till eller ned från PyPI.\n .\n Detta paket installerar biblioteket för Python 3.', 'libkpim6tnef6': ' Ktnef är ett bibliotek för hantering av data i TNEF-format (Transport Neutral\n Encapsulation Format, ett proprietärt format för e-postbilagor som används av\n Microsoft Outlook och Microsoft Exchange Server). API:et tillåter åtkomst till\n de faktiska bilagorna, meddelandeegenskaperna (TNEF/MAPI), och tillåter en att\n visa eller extrahera meddelandetext formaterad i Rich Text Format.', 'libktnef-data': ' Ktnef är ett bibliotek för hantering av data i TNEF-format (Transport Neutral\n Encapsulation Format, ett proprietärt format för e-postbilagor som används av\n Microsoft Outlook och Microsoft Exchange Server). API:et tillåter åtkomst till\n de faktiska bilagorna, meddelandeegenskaperna (TNEF/MAPI), och tillåter en att\n visa eller extrahera meddelandetext formaterad i Rich Text Format.\n .\n Paketet innehåller datafilerna.', 'elpa-flycheck': ' Flycheck använder olika syntaxkontroll- och lintverktyg för att automatiskt\n kontrollera innehållet i buffertar medan användaren skriver, och rapporterar\n varningar och fel direkt i bufferten, eller i en valfri lista över fel.\n .\n Den är avsedd att ersätta den äldre Flymake som är en del av Emacs kärna.', 'python3-skimage': ' scikit-image är en samling av bildbehandlingsalgoritmer för Python. Den utför\n uppgifter som inläsning av bilder, filtrering, morfologi, segmentering,\n färgomvandlingar och omvandlingar.\n .\n Detta paket tillhandahåller Python 3-modulen.', 'libsdl-ttf2.0-0': ' Exempelbibliotek som låter dig använda TrueType-teckensnitt i dina\n SDL-program.\n .\n Paketet innehåller det delade biblioteket.', 'r-cran-testthat': ' Programvarutestning är viktig, men kan vara både frustrerande och tråkig. Testthat är ett testramverk för R som är lätt att lära sig och\n använda, och integreras med ditt befintliga "arbetsflöde".'}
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
  (ROOT/'DDTP-nonqt-review-253.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
