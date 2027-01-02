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

TEXT={'libkissfft-float131': ('Bibliotek för snabb Fourier-transform med blandad radix', 'Corrected FFT and numeric type terminology.'), 'libhamcrest-java': ('Bibliotek med matchare för att skapa testuttryck', 'Clarified matcher objects and testing frameworks.'), 'libcrossguid0': ('C++-bibliotek för UUID', 'Corrected author name and cross-platform terminology.'), 'python3-levenshtein': ('Tillägg för beräkning av stränglikheter och redigeringsavstånd (Python 3)', 'Clarified edit distances and median calculations.'), 'libclass-tiny-perl': ('Minimalistisk modul för att skapa klasser i Perl', 'Corrected class construction and core module wording.'), 'libxml-libxml-simple-perl': ('Perl-modul som använder XML::LibXML-tolkaren för XML-strukturer', 'Clarified XML parser substitution.'), 'libhx509-5t64-heimdal': ('Heimdal Kerberos – stödbibliotek för X509', 'Corrected Heimdal and X509 library terminology.'), 'libwind0t64-heimdal': ('Heimdal Kerberos – implementation av stringprep', 'Preserved stringprep implementation identity.')}
PINNED={'libkissfft-float131': ('623bbf6424bdb126496cbfc61d0823d29112b15e480e584f6ddfc1b446f135b5', '281a760dff9fe6db433e25121e6217acec41354d6fa97f4b70f441e974cce781'), 'libhamcrest-java': ('c3310cf0083f20d6f5ca1f43c3001267554032d6d5485888f74c38f959ce5b1e', '18ebfd714a20b3caae5ac5a6a8ae11e6bdd9b064b65519aaf2c3f4abeea897f1'), 'libcrossguid0': ('e00778bcef74d0cb220f5aa5706387bc3dd023641dc523a263e9c36814a552f9', '0e14a28d9456ba3a178bffb58aff2f1f430f6522dc1a6abbfab369bc0d5ed079'), 'python3-levenshtein': ('e776f56cf6a25225d263cacac9ebabac9feea937eb129edb7c9422e3121be6f9', '5931e2ebc15b1979a498e8afc8ab3fe1e2bd925a7abcb09b4622b6d6eddedcef'), 'libclass-tiny-perl': ('76aa3c7ba894d5c3bd118212114c618ee3d38a3f5c0fcff8924f6d65f4d57ef7', '97fe57cbae99f9a3ab78d32354edca4809921434d472a3cbf78535943c5c894a'), 'libxml-libxml-simple-perl': ('d1d950f62a0cb82e288515cb1df8b6688e65d4a589a46a4a75fb67b17f181dbe', '2682060161c60a08182214a0ee35bd711f9dacecb200b40d92f3ce289f9530b7'), 'libhx509-5t64-heimdal': ('e5fc97c1d193b5abbed3cc20930377039c3cdeaee4f2784dc06f7837e2761810', '43a54bbd5b795f5955e4d09bc1d3f15a2d68378d4f3f26150f53e928ebbe123a'), 'libwind0t64-heimdal': ('56fb5b1604758d15d04edc5b7f991a1dbb99015bdc78f5392a38b41fe2d99ee7', 'dcf7a49d461f2eb881f90e6145902a2b0d2f4e3340f04ac074ff5f4cb83f1088')}
LONGS={'libkissfft-float131': ' Det finns redan många bra FFT-bibliotek. Kiss FFT försöker inte vara\n bättre än något av dem. Det strävar efter att vara en rimligt effektiv\n och måttligt användbar FFT som kan använda datatyper med fast eller\n flytande talrepresentation. Med enkla licensvillkor kan den införlivas i\n ett C-program på några minuter.', 'libhamcrest-java': ' Tillhandahåller ett bibliotek med matchningsobjekt, även kallade\n villkor eller predikat, som låter dig definiera matchningsregler\n deklarativt för användning i andra ramverk. Vanliga användningsområden\n är testramverk, skenobjektsbibliotek och regler för validering av\n användargränssnitt.', 'libcrossguid0': ' Graeme Hills plattformsoberoende C++-bibliotek för UUID.', 'python3-levenshtein': ' Levenshtein-modulen beräknar Levenshtein-avstånd, likhetskvoter,\n generaliserade medianer och uppsättningsmedianer för Unicode- och\n icke-Unicode-strängar. Eftersom den är implementerad i C är den mycket\n snabbare än motsvarande funktioner och metoder i Python-biblioteket.\n .\n Levenshtein-avståndet är det minsta antalet infogningar, borttagningar\n och ersättningar av enskilda tecken som krävs för att omvandla en sträng\n till en annan.\n .\n Det är användbart för stavningskontroll eller ungefärlig matchning av\n gettext-meddelanden.\n .\n Detta paket innehåller Levenshtein för Python 3.', 'libclass-tiny-perl': ' Class::Tiny erbjuder ett minimalistiskt verktyg för att skapa klasser\n på omkring 120 kodrader. Det använder inga moduler utanför kärnan i\n nyare Perl-versioner och erbjuder fler funktioner än Object::Tiny eller\n Object::Tiny::RW.', 'libxml-libxml-simple-perl': ' XML::LibXML::Simple är en direkt omskrivning av XML::Simple (av Grant\n McLean) som använder XML::LibXML-tolkaren för XML-strukturer, där\n originalet använder vanlig Perl eller SAX-tolkare.', 'libhx509-5t64-heimdal': ' Heimdal är en fri implementation av Kerberos 5 som syftar till att vara\n kompatibel med MIT Kerberos.\n .\n Detta paket innehåller stödbiblioteket för X509.', 'libwind0t64-heimdal': ' Heimdal är en fri implementation av Kerberos 5 som syftar till att vara\n kompatibel med MIT Kerberos.\n .\n Detta paket innehåller stringprep-biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-214.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
