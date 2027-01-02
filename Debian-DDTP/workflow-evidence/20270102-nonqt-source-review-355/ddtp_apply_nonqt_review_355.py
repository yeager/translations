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

TEXT={'compiz-plugins-extra': ('Insticksprogram för Compiz Reloaded – extra samling', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'icinga-php-library': ('Icingas PHP-bibliotek för Icinga Web 2', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'ntsync-autoload': ('Laddar kärnmodulen NTSYNC vid uppstart', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libsofia-sip-ua0t64': ('Sofia-SIP-bibliotek – körningsfiler', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libpocl2-common': ('Gemensamma filer för PoCL-biblioteket', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libkeduvocdocument5abi2': ('Bibliotek för att läsa och skriva ordlistefiler', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'compiz-plugins-extra': ('f7b1364be37b794927ea1496f3bc301432466c7e411cb67bab1d20c90bf9dfd9', '4d1177047932d3cdbd17b0326c698bedadfa05bec8204be7743c73b7f5a5bb74'), 'icinga-php-library': ('9abb555dbc1726dd75183a9773c1a7d5b76148738dc9a2f82a62dbb5f4e6763b', '56a6a78f13e5553e9bc17ba3fb03dc572cfd1beba8e413e7e4ce16ad1ff651e8'), 'ntsync-autoload': ('1b479c48b40f2809b43a936459a4017adae5b4caede03ba0a5dd5ca51f8c0929', '874aa5ceac547cb7b91a9da7930c991f3e3df872d9ffda5c0937aabea7cbfb9e'), 'libsofia-sip-ua0t64': ('9965a11d59baa7a3cd64c2f49b55f0a3fb10f63844e8b000af69fd1464bc4da0', 'd7108e7be54888ee7fdb7704cb418cf4e1a4dec9fddb5affa7c9db2e85d4ef71'), 'libpocl2-common': ('de5e5698553bc8e250073b174b696f04a85ccdbed6cd2f853ba6794afa41d279', 'df8ef6e26821fb4f73a9b969f3a6cc4c843656a9af6d6cb0acb137191e716fe8'), 'libkeduvocdocument5abi2': ('31a702b304149d3e806e044d0535fe8c54ef7dd36cf53621a8a458430848390b', 'dc2a50b008773de3c6815e15792d1be5595e3efe324b91e960c20de51459c4a9')}
LONGS={'compiz-plugins-extra': ' Compiz Reloaded är resultatet av att Beryl-projektet och gemenskapen kring\n fönsterhanteraren Compiz återförenades. Det strävar efter att ge en lättanvänd\n och underhållande fönstermiljö som utnyttjar grafikhårdvaran för imponerande\n effekter, hög hastighet och oslagbar användbarhet.\n .\n Detta paket innehåller insticksprogram som inte är lika vältestade och\n välunderstödda som huvudinsticksprogrammen i Compiz-projektet.', 'icinga-php-library': ' Icinga Web 2 är ett mycket modulärt, snabbt och enkelt webbgränssnitt för din\n Icinga-övervakningsmiljö.\n .\n Programmet ger dig ett webbgränssnitt för övervakningslösningen och kan köra\n ytterligare moduler som utökar övervakningsdata eller tillför nya funktioner\n till webbgränssnittet.\n .\n Detta paket tillhandahåller Icingas PHP-bibliotek.', 'ntsync-autoload': ' Detta paket ställer in systemet så att modulen ntsync laddas vid uppstart.\n Modulen implementerar synkroniseringsprimitiver från Windows NT för\n kompatibilitetslager som Wine och Proton.\n .\n Paketet kräver en körande kärna som tillhandahåller modulen ntsync.', 'libsofia-sip-ua0t64': ' Sofia-SIP är ett SIP User-Agent-bibliotek med öppen källkod som följer IETF:s\n specifikation RFC3261. Det kan användas som byggsten för SIP-klientprogram för\n bland annat VoIP, direktmeddelanden och många andra realtidsbaserade\n personliga kommunikationstjänster.\n .\n Biblioteket är implementerat i ANSI C och tillhandahåller många funktioner för\n att implementera SIP/SIMPLE-agenter. Det har bland annat fullständigt stöd för\n UDP/TCP/TLS och IPv4/6, stöd för närvaro och meddelanden med SIMPLE, en motor\n för SIP:s erbjudande- och svarsförhandling samt flera mekanismer för passage\n genom NAT och brandväggar.\n .\n Detta paket tillhandahåller huvudbibliotekets körningsfiler.', 'libpocl2-common': ' Portable Computing Language är en implementation av OpenCL-standarden med\n öppen källkod som enkelt kan anpassas till nya målplattformar. Ett av\n projektets mål är att förbättra prestandaportabiliteten för OpenCL-program och\n undvika behovet av manuella, målplattformsberoende optimeringar.\n .\n Detta paket tillhandahåller de arkitekturoberoende filerna för\n PoCL-biblioteket.', 'libkeduvocdocument5abi2': ' Detta paket innehåller ett bibliotek för att läsa och skriva ordlistefiler.\n Det stöder flera filformat. KVTML (version 2) är standardformatet. Biblioteket\n används av Parley, Kanagram, KHangMan och KWordQuiz.\n .\n Detta paket ingår i KDE:s utbildningsmodul.'}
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
  (ROOT/'DDTP-nonqt-review-355.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
