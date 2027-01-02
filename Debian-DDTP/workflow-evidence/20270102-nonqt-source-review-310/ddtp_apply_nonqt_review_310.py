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

TEXT={'libnumber-format-perl': ('Perl-modul för att formatera siffror för visning', 'Clarify numeric formatting and locale terminology.'), 'fonts-adf-gillius': ('Gillius-typsnittet från Arkandis Digital Foundry', 'Retain typeface names with consistent spelling.'), 'ruby-optimist': ('Kommandoradsparser för Ruby', 'Clarify option parsing and subcommand completion.'), 'fonts-adf-universalis': ('Universalis-typsnitt från Arkandis Digital Foundry', 'Clarify the typeface attribution.'), 'gir1.2-appstream-1.0': ('Bibliotek för att komma åt AppStream-tjänster (introspektionsdata)', 'Use natural Swedish phrasing for metadata and software centers.'), 'picocom': ('Enkelt program för terminalemulering', 'Clarify terminal emulation terminology.'), 'libxmlrpc-core-c3t64': ('Lättviktigt RPC-bibliotek baserat på XML och HTTP [C-runtime-bibliotek]', 'Use procedure-call terminology for XML-RPC.'), 'libxmlrpc-util4': ('Lättviktigt RPC-bibliotek baserat på XML och HTTP [extra C-runtime-bibliotek]', 'Use procedure-call terminology for XML-RPC.')}
PINNED={'libnumber-format-perl': ('c6ecf38e170bea652bccc6148bead42bc6cf76e263c91fadce46729e8984d09b', 'e338b4e883e539a23e752164e42a927bf89f43381371417b5e109e03b052c0c0'), 'fonts-adf-gillius': ('6bd3ce7babf61137434e894a974e5e268aa6c49c148da2af34b5f73414c04ea7', '15b545f059cb807869db08e03bf8724f8a7ae0049aaa8d6b5dd847499b7e20ae'), 'ruby-optimist': ('2904dc1a8b072a4e908c7c9638949965921f0cf82770eaa8feb6b3388f371cc5', '94dc2a1e115190fb96d7f6dfaa0cb21e71c8f492f90f913a40abd8c5f815bd50'), 'fonts-adf-universalis': ('e067a5cf769b0bb5b878121c851f9ffeb3a07daec2c51a6180deda80be9decb9', '5bc64117242201bb7a7b28f334aa1443cf2aabdf2e4e750dfc29706a2e5d80b5'), 'gir1.2-appstream-1.0': ('a88eaff00d6a6c85f2218d3b777c172492bace401fd8bae7683c12deeadc430e', '4f5f4339e770f5bb9a78022f102c5f0740036c438614253d234774ea0d55b889'), 'picocom': ('c84d65afed775a943a8711e8445996bd1d0bf59103fe6354f9fe96fd6987f6c8', '3c1dc0895bac0263539047783e482574ca903282e2433ee1361d7d18628b8521'), 'libxmlrpc-core-c3t64': ('85a6343ac6c2dbd1a4470a44600a7e6906dea7c1b661a3a4190f7aa21d30bf0d', '04460c5dd733b5c86fd2b7c87545d7f025b9de88a693bd613b907dc5176a51e7'), 'libxmlrpc-util4': ('3c10cf7e0bd686714cd9393e135a32e6311826077bd70146344d8933330cbdaf', 'edeb7ffcf82db8b4fe63fff347b1e8268554f88475fbc3d0a3da2779e1d6bbc5')}
LONGS={'libnumber-format-perl': ' Number::Format är en Perl-modul som formaterar tal enligt\n standardkonventioner, till exempel genom att lägga till tusentalsavgränsare\n och decimaler som är lämpliga för den aktuella lokalen. Den kan också\n omvandla strängar till tal, formatera valutavärden och konvertera\n tal till KB-, MB- och GB-värden.', 'fonts-adf-gillius': ' Det här är Gillius-typsnittet från Arkandis Digital Foundry, en renodlad\n variant av Gill Sans.', 'ruby-optimist': ' Optimist är en parser för kommandoradsalternativ i Ruby som är enkel att använda. Allt du\n behöver skriva är en rad kod per option.\n .\n För det får du en snygg automatiskt genererad hjälpsida, robust optionsanalys,\n komplettering av underkommandon och förnuftiga standardinställningar för allt du inte\n anger.', 'fonts-adf-universalis': ' Det här är Universalis-typsnittet från Arkandis Digital Foundry. Det är ett\n alternativ till typsnittet Futura av Paul Renner.', 'gir1.2-appstream-1.0': ' AppStream är en metadataspecifikation som tillåter programvarukomponenter att\n ge information om sig själva till automatiserade system och slutanvändare\n innan programvaran faktiskt installeras. Detta tillåter informativa visningar\n av nya program för användare i programvarucenter, och låter ett system\n att fatta beslut om vilken ny programvara en användare kan vilja installera\n (t.ex. saknad fast programvara eller mediehanterare).\n .\n Detta paket innehåller introspektionsdata för biblioteket AppStream.', 'picocom': ' picocom har utformats för att fungera som ett enkelt, manuellt verktyg för\n modemkonfiguration, testning och felsökning. Det har också fungerat (ganska\n bra) som ett lågteknologiskt ”terminalfönster” som möjliggör operatörens\n ingripande i PPP-anslutningsskript (ungefär som funktionen ”öppna\n terminalfönster före/efter uppringning” i MS Windows). Det kan också vara\n användbart i många andra liknande uppgifter. Det är idealiskt för inbyggda\n system eftersom det kräver minimalt med minne.', 'libxmlrpc-core-c3t64': ' XML-RPC är ett snabbt och enkelt sätt att göra proceduranrop via Internet.\n Det omvandlar proceduranropet till ett XML-dokument, skickar det till en\n fjärrserver med HTTP, och får tillbaka svaret som XML.\n .\n Detta bibliotek tillhandahåller en modulär implementation av XML-RPC för C.', 'libxmlrpc-util4': ' XML-RPC är ett snabbt och enkelt sätt att göra proceduranrop via Internet.\n Det omvandlar proceduranropet till ett XML-dokument, skickar det till en\n fjärrserver med HTTP, och får tillbaka svaret som XML.\n .\n Detta bibliotek tillhandahåller extra funktioner för verktyg.'}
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
  (ROOT/'DDTP-nonqt-review-310.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
