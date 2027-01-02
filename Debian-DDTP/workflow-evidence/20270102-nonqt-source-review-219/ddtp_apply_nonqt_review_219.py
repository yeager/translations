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

TEXT={'libacl1-dev': ('Åtkomstkontrollistor – statiska bibliotek och headerfiler', 'Corrected access-control list and header terminology.'), 'libc6-dev-x32': ('GNU C-bibliotek: utvecklingsbibliotek för X32 ABI på AMD64', 'Clarified X32 development files and architecture.'), 'love': ('Ramverk för utveckling av 2D-spel baserat på Lua och OpenGL', 'Corrected cross-platform game framework wording.'), 'r-cran-nloptr': ('GNU R-paket för gränssnitt till NLopt', 'Clarified nonlinear optimization and open-source licensing wording.'), 'libkunifiedpush1': ('Klientbibliotek för UnifiedPush', 'Preserved UnifiedPush and RFC names.'), 'libbusiness-isbn-perl': ('Perl-bibliotek för internationella standardboknummer', 'Corrected ISBN extraction and checksum wording.'), 'liburi-encode-perl': ('Perl-modul för att koda och avkoda strängar till URI:er', 'Corrected URI encoding and decoding title.'), 'r-cran-cpp11': ('Ett C++11-gränssnitt för R:s C-gränssnitt', 'Clarified header-only and C++ exception semantics.')}
PINNED={'libacl1-dev': ('495703111db011829a96c21f3c6830c8ff3acb54b82a6b89d422775a1c30c334', '2e4a6d4034617e91c872588a6e943c312894e0a9066b377447cbea2a74bf3844'), 'libc6-dev-x32': ('2a876b809d9202e0d2fd745424f9cb82a97d1879de6d4e9ee4a8589453cc993b', '96ae0b15f3330c73cc71da29a702fa231b960b9e366113e798992f7582caf119'), 'love': ('742eb1ea888afde164d864a26e4a134532849e2aca5cc10a8c6b1321be869e93', 'f09e34597dd183bed9272c9c47ca8a16a4521f289e976cdcdc8fd665f6d27d52'), 'r-cran-nloptr': ('3299ced671ca9eca1636146b01db88bbf8edcaf62a6b74bf1f4c86a595fdbe94', '05e5370e0f072b58220d67112d4b91a503cf14432bf13f4fcfb8044f79e547a9'), 'libkunifiedpush1': ('257e9974a6d712d1911d784da8ff55508535786bde64d1a1069948f948566c0a', '9eff6131268289915224447994ccf72d55835ececb3cfc812b22c3fc337d583e'), 'libbusiness-isbn-perl': ('a16d75c72a5eb66c1faeaff98f0ce2d64540846ff5729806cd2750c5ab47d6ed', '1c58d9ac94b491571cec41ec623291ea38722ac47b491a7e7191022aa2de5d4e'), 'liburi-encode-perl': ('82dec49a85e70966282621fc54d1786aff66408c8ed151d4277dc2abf88365ce', 'c447581826c1bc7907804b012de4122dd77b0e8c67a03ec88e500ee28b46eb75'), 'r-cran-cpp11': ('270e4e185579b549278eb5e6b764916e8477f407edc0bbad8b4dbad655ac4005', '1d446fa9ed875c869c2aaddc1befa4ddd7577a8adb3b30e8c6cc9dfec4d0fef2')}
LONGS={'libacl1-dev': ' Paketet innehåller de statiska bibliotek och headerfiler som behövs för\n att utveckla program som använder programmeringsgränssnittet för\n åtkomstkontrollistor enligt POSIX 1003.1e, utkast till standard 17.', 'libc6-dev-x32': ' Paketet innehåller de symboliska länkar och objektfiler som behövs för\n att kompilera och länka program som använder C:s standardbibliotek.\n Detta är bibliotekets X32 ABI-version för amd64-system.', 'love': ' LÖVE skapades som en användarvänlig motor där enkla eller komplicerade\n spel kan skapas utan omfattande kunskaper om system- eller\n grafikfunktioner och utan att behöva utveckla samma motorfunktioner om\n och om igen.\n .\n Motorn är utvecklad med plattformsoberoende i åtanke och använder de\n senaste biblioteken med öppen källkod för att ge en likartad\n spelupplevelse oberoende av operativsystem. Genom skriptspråket Lua för\n spelspecifik programmering kan även en oerfaren spelutvecklare snabbt\n och effektivt utveckla en idé till ett fullt fungerande spel.', 'r-cran-nloptr': ' Paketet nloptr tillhandahåller ett R-gränssnitt till NLopt. NLopt är ett\n fritt bibliotek med öppen källkod för olinjär optimering. Det ger ett\n gemensamt gränssnitt till flera olika fria optimeringsrutiner som finns\n på nätet samt egna implementationer av andra algoritmer. Se\n http://ab-initio.mit.edu/wiki/index.php/NLopt_Introduction\n för mer information om tillgängliga algoritmer.', 'libkunifiedpush1': ' Biblioteket kan användas av program som vill ta emot pushnotiser från en\n UnifiedPush-distributör som KUnifiedPush.\n .\n Biblioteket implementerar Message Encryption for Web Push (RFC 8291) och\n Voluntary Application Server Identification (VAPID) (RFC 8292).', 'libbusiness-isbn-perl': ' Business::ISBN gör det enkelt att extrahera användbar information ur ISBN,\n såsom landskod och förlagskod. Det går också att kontrollera och vid behov\n korrigera kontrollsumman.', 'liburi-encode-perl': ' URI::Encode erbjuder ett enkelt sätt att koda strängar, främst URL:er,\n till ett format som kan klistras in i ren text så att läsaren kan klicka\n på länkarna.\n .\n Om du behöver hög hastighet och vill koda reserverade tecken kan du\n använda URI::Escape::XS.', 'r-cran-cpp11': " Tillhandahåller ett C++11-gränssnitt till R:s C-gränssnitt, helt i\n headerfiler. Jämfört med andra metoder strävar 'cpp11' efter att hantera\n långa hopp från C-API:et och C++-undantag säkert, följa normal semantik\n för R-funktioner och stödja interaktion med 'ALTREP'-vektorer."}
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
  (ROOT/'DDTP-nonqt-review-219.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
