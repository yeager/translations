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

TEXT={'festival': ('Allmänt flerspråkigt talsyntessystem', 'Clarified text-to-speech and standalone synthesis description.'), 'libhash-multivalue-perl': ('Modul för flera värden per nyckel i en hash', 'Clarified Perl hash references and multiple values.'), 'r-cran-generics': ('Vanliga S3-generiska funktioner för GNU R utanför bas-R', 'Clarified model-fitting generics outside base R.'), 'libfltk-images1.3t64': ('Fast Light Toolkit – stöd för bildinläsning', 'Corrected image loading and dynamically linked programs.'), 'libxmlrpc-lite-perl': ('Klient- och serverimplementering av XML-RPC-protokollet', 'Corrected XML-RPC module reference and transports.'), 'libdata-section-perl': ('Modul för att läsa datablock från en moduls DATA-sektion', 'Clarified named line-oriented data blocks.'), 'swapspace': ('Dynamisk hanterare av växlingsutrymme', 'Clarified automatic allocation and release of swap space.'), 'libphysfs1': ('Filsystemsabstraktionsbibliotek för spelprogrammerare', 'Preserved PhysicsFS product name and game asset archives.')}
PINNED={'festival': ('912406da8f4ee4aa433c7f79d9231c1b442fb99b374acde47765cd45e27d5c3a', '72b9ad6b4236c380d502bd1d002adf7466c8c281324bab430c677231fcdf2f37'), 'libhash-multivalue-perl': ('3a410fd4db679d43c5624122b8da166ae34e07730d666d5ca01ec8d0f411b720', 'a012ae970bef19bc89960f0ea230aefe40503f13f05646707d967f8a4205f5be'), 'r-cran-generics': ('62b6bfcb854d8506aac3bcedd785551155bf79ecf881496bef5073399927eeba', '4b33a7b604c6ea6ba6a565bacf1718025c2de824769366cda675dd58142458d1'), 'libfltk-images1.3t64': ('e6690b8bf29adc0881bbd9255e71d68df8b576764c8522b3b81a1de78c50dce0', 'a8648650a346aa40c6f1d89fa327d62101add6b45e6a9c798c4d2d21da8a6d6a'), 'libxmlrpc-lite-perl': ('f61e142a638e566f315fe8cb59ec98189f8144d21eccc38e6489920fb8e080f5', '06fc273c4832a4b4009838902d03cc947bee4d8686e2d6d9614a9221f2deb10e'), 'libdata-section-perl': ('57c77671bc96356607e597873ea285e51aed06908a45d21e414527eea464f2ba', '00b58d2ac69350172a8b51cf8065ee419fb9501c5a71d0a8d254d8a871765244'), 'swapspace': ('6006a4cc7f4d239761aab4e212decfa33582368d038143cb399a4c3303049468', 'cc4c8533480f85ec7b57b51a1c5e3ce828790f74bdf51979b271b3e03fd3d42c'), 'libphysfs1': ('0d9b653c624868456a91c223a36ff3321741ed38b353bcae47408e73cd2596a1', '4f4a4a26bafdc409b37507e8e451e272b793c45c6300dac24d6f5c507412ca5a')}
LONGS={'festival': ' Festival erbjuder ett komplett system för text-till-tal med olika API:er, samt en\n miljö för utveckling och forskning inom talsyntesteknik. Det innehåller en\n Scheme-baserad kommandotolk.\n .\n Förutom forskning inom talsyntes är Festival användbart som ett fristående\n talsyntesprogram. Det kan producera tydligt och begripligt tal från text.', 'libhash-multivalue-perl': ' Hash::MultiValue är en Perl-modul som tillhandahåller ett objekt (och en\n vanlig hashreferens) som kan innehålla flera värden per nyckel.\n Hashreferensen fungerar som en hashreferens med ett enda värde, men\n tillhandahåller också ett API för att hämta uttryckligen begära flera värden.', 'r-cran-generics': ' Detta GNU R-paket tillhandahåller ett antal vanligt förekommande S3-generiska\n funktioner som inte tillhandahålls av bas-R:s metoder för\n modellanpassning, i syfte att minska risken för paketberoenden och konflikter.', 'libfltk-images1.3t64': ' Detta paket innehåller de filer som krävs för att köra program dynamiskt länkade till FLTK:s bindningar till bibliotek för bildinläsning.\n .\n Fast Light Toolkit (FLTK) är en plattformsoberoende verktygslåda för grafiska\n gränssnitt som ursprungligen byggde på libForms.', 'libxmlrpc-lite-perl': ' XMLRPC::Lite tillhandahåller ett enkelt gränssnitt till XML-RPC-protokollet på\n både klient- och serversidan. Med SOAP::Lite som grund ger modulen tillgång till\n alla funktioner och transporter som finns tillgängliga i den modulen.', 'libdata-section-perl': ' Data::Section är en Perl-modul som ger ett enkelt sätt att komma åt flera\n namngivna block med radorienterade data i modulens DATA-sektion. Den skrevs för\n att moduler skulle kunna lagra sina egna mallar, men är förmodligen användbar\n även för andra ändamål.', 'swapspace': ' Litet, stabilt systemtillägg som kontinuerligt och automatiskt anpassar\n tillgängligt virtuellt minnesutrymme efter de faktiska minnesbehoven.\n Reserverar diskutrymme för användning som swaputrymme när det behövs och frigör\n det för användning av filsystemet när det inte behövs.', 'libphysfs1': ' Filsystemsabstraktionsbiblioteket PhysicsFS tillhandahåller ett enkelt\n C-gränssnitt som hjälper spelprogrammerare att använda spelresurser som är\n lagrade i många olika typer av arkivfiler.'}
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
  (ROOT/'DDTP-nonqt-review-237.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
