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

TEXT={'liblog-report-perl': ('Perl-modul för problemrapportering med utbytbara hanterare och språkstöd', 'Corrected logging module grammar.'), 'libspring-oxm-java': ('Modulärt Java/J2EE-ramverk – objekt/XML-mappning', 'Preserved Spring product name and XML binding terminology.'), 'libconfig-model-lcdproc-perl': ('Modul för att redigera och validera LcdProc-konfigurationsfilen', 'Checked configuration editor terminology.'), 'gir1.2-libxfce4ui-2.0': ('Typelib-fil för libxfce4ui', 'Checked introspection data wording.'), 'scilab': ('Vetenskapligt programpaket för numeriska beräkningar', 'Corrected scientific software and Xcos terminology.'), 'chatty': ('Meddelandeprogram för mobila och stationära enheter', 'Corrected messaging application grammar.'), 'deepin-boot-maker': ('Enkelt verktyg för att skapa ett startbart USB-minne', 'Clarified bootable USB and ISO names.'), 'libtime-duration-parse-perl': ('Modul för att tolka en sträng som anger en tidslängd', 'Preserved executable example and corrected duration wording.')}
PINNED={'liblog-report-perl': ('106f3f357873f0746576c41b05ccc08e13b111b8009ab13d2152cb3037ca32e9', 'b05641bd93d5c13fb44abafc41f5897cb53f31ca0a7b63dac89cb8dc754e5132'), 'libspring-oxm-java': ('c57b6afd6a481c0925a05c59ebd4a3fe166bdf1212f30636134af0382478255e', 'e03e6d7c3ab6167e45c520584d18359f19a21200f8ce712cadfaa32e5caf0392'), 'libconfig-model-lcdproc-perl': ('e16bf6bb4031d1cb179ee052cb6f795e682a18f60e849307308658edce0a219c', '2e86baf52074e09adf865d3df12b5254a636c28054175a2c4215384ffa58a2f0'), 'gir1.2-libxfce4ui-2.0': ('5454aed54bcce8d87176db40c98676a0577cf3300443212b8200bbd5a999edd3', '2cfbd8864319f5045bd98c8b0cc98097ac9bc133e2b23329545016096194054b'), 'scilab': ('57078e0a60ac93e09eec5c8362b18407cc2ea4cc48e194014a6ac21429c5e60f', '0f26626dde034e4619ea721bed3d1f79eb17f09baebd76ab2f0c5fc036ea04fc'), 'chatty': ('e9805be25145e9fdedecd1d00b66aeb603e66422e2a8a415e38ce3a9d04c3231', 'dcf13a99fdaa44e9a74a022488f02513d07d2a6f23dca6b5897dd7644050c8f4'), 'deepin-boot-maker': ('06bc6f4bcbd7baf8e04bdf19cf79e48910457ee2060e111968fddb77e00d5543', '5c4d4b402765db06d10bf3658a8257b8f8502da7b78a2f9167429ab4c65d2339'), 'libtime-duration-parse-perl': ('39b78ce4c2ad6c47137276d5a8d833801b921ac3abe0f0330fec83a0ea5aa028', 'b55f1aecbbd3a024e4e518cf1e8bcaacd8ef0259ff22d0ca5b565c4b9e6ba68c')}
LONGS={'liblog-report-perl': ' Det kan vara besvärligt att hantera meddelanden till användare, särskilt\n när samma modul används på kommandoraden och i grafiska gränssnitt och\n samtidigt måste hantera internationalisering. Den här uppsättningen moduler\n försöker förenkla detta.\n .\n Log::Report kombinerar funktioner från gettext med funktioner liknande\n dem i Log::Dispatch. Du kan också använda modulen enbart för översättningar\n eller enbart för att skicka meddelanden.\n .\n Tilläggsmoduler för integration med Dancer, Dancer2, DBIx::Class,\n Log::Dispatch, Log::Log4perl och Mojolicious ingår. Installera motsvarande\n paket för att använda någon av dem.', 'libspring-oxm-java': ' Spring är ett skiktat Java/J2EE-ramverk för programutveckling som ger\n Java-utvecklare stor frihet och samtidigt tillhandahåller väldokumenterade,\n lättanvända lösningar för vanliga arbetssätt inom branschen.\n .\n Detta paket tillhandahåller org.springframework.oxm.jar för serialisering\n och deserialisering av XML med JAXB-kontext och JiBX-bindningsfabriker.', 'libconfig-model-lcdproc-perl': " Config::Model::LcdProc tillhandahåller en konfigurationsredigerare (och\n modeller) för LcdProcs konfigurationsfil, dvs. /etc/LCDd.conf.\n .\n libconfig-model-tkui-perl måste vara installerat för att redigeraren ska ha\n ett grafiskt gränssnitt.\n .\n När det är installerat kan du köra 'cme edit lcdproc' för att redigera\n LcdProc-konfigurationen. Du kan också kontrollera konfigurationen med\n 'cme check lcdproc'.", 'gir1.2-libxfce4ui-2.0': ' libxfce4ui används för att dela vanligt förekommande Xfce-komponenter\n mellan Xfce-programmen.\n .\n Detta paket tillhandahåller introspektionsdata för libxfce4ui.', 'scilab': ' Scilab är ett matrisbaserat vetenskapligt programpaket. Scilab innehåller\n hundratals inbyggda matematiska funktioner, innehållsrika datastrukturer\n (inklusive polynom, rationella tal, linjära system och listor) och levereras\n med ett antal specialiserade verktygslådor för reglering, signalbehandling\n med mera.\n .\n Detta paket tillhandahåller också Xcos, en grafisk redigerare för att\n utforma modeller av hybrida dynamiska system. Modeller kan utformas, läsas\n in, sparas, kompileras och simuleras.\n Xcos är en stabil och effektiv lösning för industrins och akademins behov\n och ger funktioner för modellering av mekaniska system (fordon, flyg),\n hydraulikkretsar (dammar, rörmodellering), reglersystem med mera. Stöd för\n Modelica ingår också.\n .\n För en minimal version av Scilab, installera paketet "scilab-cli".', 'chatty': ' Chatty är en lättanvänd meddelandeapp för 1:1-kommunikation\n och i små grupper med stöd för SMS, MMS och Matrix.\n .\n Det fungerar på stationära datorer men anpassar sig också till små skärmar\n på smarttelefoner och andra mobila enheter.', 'deepin-boot-maker': ' Det är utformat för att stödja Deepins system-ISO men fungerar också för\n Debian- och Ubuntu-ISO-filer.', 'libtime-duration-parse-perl': " Time::Duration::Parse är en modul för att tolka människoläsbara\n tidslängder som 2 minuter och 3 sekunder till sekunder.\n .\n parse_duration '6 Minutes and 3 seconds' == 363 ;"}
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
  (ROOT/'DDTP-nonqt-review-275.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
