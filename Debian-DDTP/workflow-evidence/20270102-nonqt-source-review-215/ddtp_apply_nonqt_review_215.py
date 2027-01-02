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

TEXT={'fdupes': ('Identifiera eller ta bort dubblettfiler i angivna kataloger', 'Corrected byte-by-byte comparison wording.'), 'fonts-clear-sans': ('Läsligt sans-serif-teckensnitt för skärm', 'Corrected on-screen legibility terminology.'), 'libgflags2.2': ('Modul för kommandoradsflaggor i C++ (delat bibliotek)', 'Clarified flag processing and getopt replacement.'), 'libpath-class-perl': ('Modul för plattformsoberoende hantering av sökvägar', 'Corrected path specification and object model wording.'), 'node-find-up': ('Hitta en fil genom att söka uppåt i överordnade kataloger', 'Preserved CLI name and corrected directory traversal wording.'), 'r-cran-viridislite': ('GNU R-paket med matplotlib-färgkartor (lättversion)', 'Corrected perceptual uniformity and matplotlib link punctuation.'), 'libaec-dev': ('Utvecklingsfiler för biblioteket Adaptive Entropy Coding', 'Corrected integer width and entropy wording.'), 'fonts-go': ('TrueType-teckensnitt av hög kvalitet för Go-projektet (WGL4)', 'Clarified proportional and fixed-width font faces.')}
PINNED={'fdupes': ('236ab72d1fd94924eb89e17894d5dbe46aafd2520b474493784d76e715e2dc0d', '672f6914ec92444f480731164a99fb8da617dad32549691200bbfc642ca6aad4'), 'fonts-clear-sans': ('ee222e0e5e87b0aa8df1adbb785aff2b0f9361d7fcc4f7a58c2f241cb49c8f3a', '988360f2987fbbcd3b5495e2c2bde4c49221c86ed304c714a2ea2b63990aaed1'), 'libgflags2.2': ('57c1be133fb00ab15a520ff178db7dfaa6116dcb888bd7eaa65a8d284a2adb57', 'f98db4e931958bdc05b6474277d822f35c57cf9bb70e09993ec90ec72d776033'), 'libpath-class-perl': ('834a5427aa9858283b4ef2c6e95594f018e858f84d9a65771ac93aa31a5047dc', '9653df215f8f7f008e12e35cfcd37bac8f0c0047b5073d0c33c2e4a018ac21a7'), 'node-find-up': ('dd0372da74689e7a0984aae680accd871daccfbea0f117401a57b59cddd263af', 'c9f5013ad9005d64a801f0ce32727d7650a7e6b79032a6e9f0633926231d0b03'), 'r-cran-viridislite': ('1b1723d7e7174f4e135111e8e27f8bc22442fa518d4e7d68734154bc347ed836', '735efebd1ca2b9e544894b0f84567a8a9b61dcfc3a20646629afa09fadcd141c'), 'libaec-dev': ('498ea8630456c24db5f3bb8f5fb9efd37672a00faa993cd59647a644de599b3d', 'b3d6df2212eaf4afc3aa3abf949b42c894cab71623f55b705e1b7a7dc75bd386'), 'fonts-go': ('636c0818abc0a644393948b36670a9f68b4835d689cd35e2b466b8e39ab796dc', '4843d0345da8c553d5397c58ce867b586fbaa77e81a5bfdf83761ff8a0b0a9d7')}
LONGS={'fdupes': ' FDupes hittar dubblettfiler i en uppsättning kataloger genom att jämföra\n filstorlekar och MD5-signaturer och därefter jämföra filerna byte för byte.\n Det kan lista, sammanfatta eller ta bort dubbletterna och har flera\n användbara alternativ, däribland rekursiv sökning och uteslutning av\n filer som matchar ett mönster.', 'fonts-clear-sans': ' Clear Sans, även kallat Intel Clear, är ett mångsidigt teckensnitt för\n skärm, tryck och webb. Det är utformat med läsbarhet på skärm i åtanke.\n .\n Det används bland annat av Firefox på Android.', 'libgflags2.2': ' gflags är ett bibliotek som hanterar kommandoradsflaggor. Det kan\n därför ersätta getopt(). Det är mer flexibelt, med inbyggt stöd för\n C++-typer som string och möjlighet att definiera flaggor i den källfil\n där de används.\n .\n Detta paket innehåller delade bibliotek.', 'libpath-class-perl': " Path::Class är en modul för plattformsoberoende hantering av fil- och\n katalogspecifikationer, alltså strängar som beskriver deras platser,\n till exempel '/home/ken/foo.txt'. Den stöder nästan alla plattformar\n som Perl körs på, bland annat Unix, Windows, Mac, VMS, Epoc, Cygwin,\n OS/2 och NetWare.\n .\n Path::Class använder File::Spec internt och döljer detaljerna så att du\n kan koncentrera dig på programkoden. Path::Class tillhandahåller en\n objektmodell för sökvägsspecifikationer och deras semantik. Den skapar\n objekt som representerar filer och kataloger och tillhandahåller\n metoder som relaterar dem till varandra.", 'node-find-up': ' find-up hjälper till att hitta en fil eller katalog genom att söka\n uppåt i överordnade kataloger. Det finns också relaterade verktyg.\n Modulens kommandoradsverktyg (CLI) är find-up-cli.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'r-cran-viridislite': ' Paketet viridis innehåller en portning av matplotlibs nya färgkartor\n viridis (standard), magma, plasma och inferno till R. matplotlib\n (http://matplotlib.org/) är ett populärt ritbibliotek för Python.\n Färgkartorna är utformade för att vara analytiskt helt perceptuellt\n enhetliga både i vanlig form och vid konvertering till svartvitt. De är\n också utformade för att kunna uppfattas av personer med den vanligaste\n formen av färgblindhet.', 'libaec-dev': ' Libaec ger snabb förlustfri komprimering av signerade eller osignerade\n heltal med en bredd på 1 till 32 bitar (sampel). Biblioteket ger bäst\n resultat för data med låg entropi, som ofta förekommer i data från\n instrument för rymdavbildning eller i utdata från numeriska väder- och\n klimatmodeller. Flyttalsrepresentationer stöds inte direkt, men kan\n kodas effektivt genom att gruppera exponenter och mantissor.', 'fonts-go': ' Teckensnittsfamiljen Go innehåller proportionella och fastbreddade\n varianter i normal, fet och kursiv stil. Den är utformad för teknisk\n användning, särskilt programmering.'}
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
  (ROOT/'DDTP-nonqt-review-215.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
