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

TEXT={'libattr1-dev': ('Hantering av utökade filsystemsattribut – utvecklingsfiler', 'Corrected header-file and extended-attribute terminology.'), 'libgoogle-perftools4t64': ('Bibliotek för CPU- och heapanalys samt malloc med trådlokal cache', 'Clarified heap profiling and thread caching.'), 'r-cran-lme4': ('GNU R-paket för anpassning av linjära modeller med blandade effekter', 'Corrected mixed-effects model terminology.'), 'r-cran-statmod': ('Statistisk modellering', 'Clarified statistical methods and distribution families.'), 'r-cran-tibble': ('Enkla dataramar', 'Corrected tibble class and formatting wording.'), 'r-cran-haven': ('GNU R-paket för import och export av SPSS-, Stata- och SAS-filer', 'Preserved statistical file format names.'), 'libcharls2': ('Implementering av JPEG-LS-standarden', 'Corrected lossless and near-lossless compression terminology.'), 'libgtk3-imageview-perl': ('Bildvisningswidget för Gtk3', 'Clarified zoom, pan and extension hooks.')}
PINNED={'libattr1-dev': ('ab8c02f24929ca1dab8edc1b0c8cfd04604a5af6e0dfc048f8c1013628cf9442', '280e7d7e66c1ae8fe967757331de1b4d81fd73d7c9d957848850076f75ade372'), 'libgoogle-perftools4t64': ('d7d2fb521d275c8f5176b319ed2dd15ab5a84be670fbcf772986bca15795c4a5', '094ca3bc930294c22307847eb8d434fc57735c7878157962a73bb807b104a921'), 'r-cran-lme4': ('ec9434bb38b89108c3f986a252e0d0202ccc5d2256f75f423640289ad5f79455', '9bbeca9a5bdb74a4fc75f9c933c84a18eb43b52e6915d483e567b8f55de7ae55'), 'r-cran-statmod': ('ebe74876de002006ce259bbf0390a809f125f1f0c1888f51fc0de47a6eb70fea', 'd1f414b23663baee52dd1293989f6b02ff561b61ca68549d65ae08b898f843a7'), 'r-cran-tibble': ('fd1f0350cfb35d99106969393cc4a3467a647248443c395a482524e957eaf222', 'dcd97801aeec90b8666c1035dac3a3f8822799522b04dfd801a8df86eec10457'), 'r-cran-haven': ('0463b182eb7853af171f6aa0d326290d20848fbfce8af7b8e39a5e55b7c18ae9', '123de817cdf48581789d01d48f44a0cfb4c398191f881010a1e73201e0f8fc62'), 'libcharls2': ('5c5a628b71085396d174040ef2ac1acd99d71311b62006c21481b072da2a3050', 'f1fdb2de49555f8979d39af4e265d1840274b6785acb48cf916ac2057075af65'), 'libgtk3-imageview-perl': ('b9b8cc255b6758ddb10d0638960baa9d5767509d34ab5497692bf09e299ef9f7', 'f905b405c80a233d6fb88b6a21f9710ccac377242a873145901180760dba8842')}
LONGS={'libattr1-dev': ' Paketet innehåller de statiska biblioteken och headerfilerna som behövs\n för att utveckla program som använder utökade filsystemsattribut. För\n POSIX-program är det dokumenterade API:et för systemanrop det\n rekommenderade gränssnittet, men ett kompatibilitetsgränssnitt för SGI\n IRIX finns också.\n .\n De flesta filsystem stöder numera utökade attribut.\n .\n SGI IRIX-kompatibilitets-API:et som bygger på POSIX-systemanropen används\n av program som xfsdump(8), xfsrestore(8) och xfs_fsr(8).', 'libgoogle-perftools4t64': ' Paketet gperftools, tidigare kallat google-perftools, innehåller\n verktyg för att förbättra och analysera prestandan hos C++-program. Det\n innehåller alla funktioner, däribland en optimerad malloc() med\n trådlokal cache samt verktyg för CPU- och heapprofilering.', 'r-cran-lme4': ' Detta CRAN-paket tillhandahåller S4-klasser och metoder för att anpassa\n och undersöka linjära modeller med blandade effekter, även kallade\n flernivåmodeller, paneldatamodeller med mera, samt generaliserade\n linjära modeller med blandade effekter.', 'r-cran-statmod': ' En samling algoritmer och funktioner som stöd för statistisk modellering.\n Den omfattar analys av begränsad utspädning (ELDA), jämförelser av\n tillväxtkurvor, blandade linjära modeller, heteroskedastisk regression,\n invers-Gaussiska sannolikhetsberäkningar, Gausskvadratur och en algoritm\n för säker konvergens hos ickelinjära modeller. Den innehåller också\n avancerade funktioner för generaliserade linjära modeller, däribland\n fördelningsfamiljerna Tweedie och Digamma, säker konvergens och exakta\n fördelningsberäkningar för enhetsdevians.', 'r-cran-tibble': " Tillhandahåller klassen 'tbl_df' (tibble) med striktare kontroll och\n bättre formatering än den traditionella dataramen.", 'r-cran-haven': " Syftet med 'haven' är att importera externa statistikformat till R via\n det inbäddade C-biblioteket 'ReadStat'.", 'libcharls2': ' CharLS är en optimerad implementation av JPEG-LS-standarden för\n förlustfri och nästan förlustfri bildkomprimering.\n .\n JPEG-LS (ISO-14495-1/ITU-T.87) är en standard som härstammar från\n Hewlett Packs algoritm LOCO. JPEG-LS har låg komplexitet, vilket ger\n snabb komprimering, och höga kompressionsgrader liknande JPEG 2000.\n JPEG-LS liknar den äldre standarden Lossless JPEG mer än JPEG 2000,\n men de två olika teknikerna ger mycket olika prestandaegenskaper.', 'libgtk3-imageview-perl': ' Widgeten Gtk3::ImageView låter användaren zooma, panorera och markera\n den angivna bilden. Den tillhandahåller också kopplingar för att skapa\n och använda ytterligare verktyg, till exempel målarverktyg.\n .\n Gtk3::ImageView är en portning av Gtk2::ImageView till Gtk3.'}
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
  (ROOT/'DDTP-nonqt-review-216.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
