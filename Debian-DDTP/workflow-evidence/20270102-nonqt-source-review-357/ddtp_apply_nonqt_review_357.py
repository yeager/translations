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

TEXT={'avahi-discover': ('Användargränssnitt för tjänsteupptäckt med Avahi', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'vdr-plugin-vnsiserver': ('VDR-insticksprogram för bakändestjänster för PVR i Kodi', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libnet-daemon-perl': ('Perl-modul för att enkelt bygga portabla demoner', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'python3-fiat': ('Tabellering av funktionsrum för finita element (Python 3)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'quassel-core': ('Distribuerad IRC-klient – kärnkomponent', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'janus': ('WebRTC-server och -gateway för allmänt bruk', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libemail-find-perl': ('Modul för att hitta e-postadresser enligt RFC 822 i oformaterad text', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'kbreakout': ('Spel med boll och platta', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libemail-outlook-message-perl': ('Modul för att läsa Outlook-filer i MSG-format', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'avahi-discover': ('1cca12c492647aee7482bba59c7004d17d0406350ecf84f3498eafca371cbf23', '5fca7969854434565d97cea7149303000efc949a6c62025aa7579032d5d7cf8f'), 'vdr-plugin-vnsiserver': ('588ecb6a6b820d6dded8f82e22e08fbbf334760ec1b14f88f3f4fff5be21a1f7', '63227c68231a195862f26c9819a5ec6c2eb7bc565087f37e3fa48d4052e9bba6'), 'libnet-daemon-perl': ('4a6baa376664bc8e85e1851506bb6daa8ab5cabddca720875dfbf75a1e9505af', '7ab839aa0001d1df71bf4676cf342615b473505f25c4eef6d1fd8ab0f829c4c3'), 'python3-fiat': ('95e75dcad62f49422151bdaa6847f3cfe911484f938ba93ea29222e825616a03', 'd23dcf29f78d2f5a12a1152f39f76ccddd3eb87208b6d4a1a7ec97c487f59d6c'), 'quassel-core': ('b74d74efe8987b5331777cca213bdc494074800717d62c8e73e483e622279fbb', '9cdd174e6dab72c3634e05b57990645f388b10f399cad33c5084636045a8dcc4'), 'janus': ('4da567c65337da65c71b26ec2a8448e63daec5728396cd5f8797b7e805ac9471', 'b859c88708a124be382c93b9fd9d095eb9103def212f37e670c8cd7948b7b6bc'), 'libemail-find-perl': ('99001d9836ceb00c925fd8cd14acf8b53834f6ee12cd2bb5d6dfa18c0b0d81ae', '149a3d9632919aadae1f9c6255be1f0fd8dba23e3b1b3453f58831552dabffb8'), 'kbreakout': ('4a0a87dfab213b13354f093bcdedd34a89bf0d4ca80eb4ba531c297da5cb7727', 'dec24ac5909c6611f2e8bb243b1cc87e3016e54c9e4d040ef97a9b97e5a59cf0'), 'libemail-outlook-message-perl': ('96df03170d3e530ac6779f3f977720715b62cdd85a75c33fbe1dac55286f7476', '9fa3cb1bc41dd29566f449a07c6f73c7bd61b96012366e3856a46dded7136a6d')}
LONGS={'avahi-discover': ' Avahi är ett helt LGPL-licensierat ramverk för tjänsteupptäckt med Multicast\n DNS. Det gör det möjligt för program att publicera och upptäcka tjänster och\n värdar på ett lokalt nätverk utan särskild konfiguration. Du kan till exempel\n ansluta till ett nätverk och genast hitta skrivare att skriva ut på, filer att\n titta på och personer att prata med.\n .\n Detta paket innehåller ett användargränssnitt för tjänsteupptäckt.', 'vdr-plugin-vnsiserver': ' vdr-plugin-vnsiserver tillhandahåller bakändestjänster för PVR åt\n Kodi-klienter som använder tillägget kodi-pvr-vdr-vnsi. Via VNSI\n (VDR-Network-Streaming-Interface) ansluter Kodi till insticksprogrammet och\n får åtkomst till VDR-funktioner som timer, kanaler, strömning av direktsänd TV\n och inspelningar.', 'libnet-daemon-perl': ' Net::Daemon är en abstrakt basklass för att på ett mycket enkelt sätt\n implementera portabla serverprogram. Modulen är utformad för Perl 5.005 och\n trådar men kan även fungera med fork() och Perl 5.004.', 'python3-fiat': ' FIAT (FInite element Automatic Tabulator) stöder generering av instanser av\n Lagrange-element av godtycklig ordning på linjer, trianglar och tetraedrar.\n Andra element som stöds är Raviart–Thomas-element av godtycklig ordning,\n Brezzi–Douglas–Marini-element och några till.\n .\n Detta paket installerar biblioteket för Python 3.', 'quassel-core': ' Quassel är en modern, plattformsoberoende och distribuerad IRC-klient där en\n eller flera klienter kan ansluta till och koppla från den centrala kärnan. Det\n liknar den populära kombinationen av screen och en textbaserad IRC-klient som\n WeeChat eller irssi, men med grafiskt gränssnitt.\n .\n Detta paket innehåller endast kärnkomponenten.', 'janus': ' janus är en WebRTC-server och -gateway för allmänt bruk med litet\n resursavtryck.\n .\n Den tillhandahåller grundläggande funktioner för att upprätta\n WebRTC-mediekommunikation med en webbläsare eller ett program, utbyta\n JSON-meddelanden med den via olika transporter och vidarebefordra RTP/RTCP och\n meddelanden mellan klienterna och serverprogramlogiken som de är anslutna\n till. Specifika funktioner och program tillhandahålls av insticksprogram på\n serversidan, som webbläsarna kan kontakta via servern för att använda\n funktionerna.\n .\n Exempel är insticksprogram för ekotester, konferensbryggor, medieinspelare och\n SIP-gateways.', 'libemail-find-perl': ' Email::Find är en modul för att hitta en delmängd av e-postadresserna enligt\n RFC 822 i godtycklig text. Adresserna den hittar garanteras inte finnas eller\n ens faktiskt vara e-postadresser, men de har giltig syntax enligt RFC 822.\n .\n Email::Find använder heuristik för att undvika några av de mer uppenbara\n villospåren och falska adresserna, men utan en människa finns det gränser för\n vad som går att göra.', 'kbreakout': ' KBreakout liknar klassikerna Breakout och Xboing och har ett antal ytterligare\n grafiska förbättringar och effekter. Du styr en platta längst ned på\n spelplanen och ska förstöra tegelstenarna högst upp genom att studsa bollar\n mot dem.\n .\n Detta paket ingår i KDE:s spelmodul.', 'libemail-outlook-message-perl': ' Email::Outlook::Message läser e-postmeddelanden lagrade som .msg-filer, till\n exempel sådana som Microsoft Outlook skapar, och konverterar dem till\n Email::MIME-objekt.\n .\n Alla data i .msg-filen konverteras inte. Betydelsen av vissa delar är okänd,\n medan andra delar saknar mening utanför Outlook och Exchange.\n .\n För närvarande behandlas varken GPG-signerad e-post eller bilagor av typen\n \'appledoublefile\' korrekt.\n .\n Paketet innehåller också verktyget "msgconvert" (känt från\n http://www.matijs.net/software/msgconv/) för att konvertera Microsoft\n Outlook-filer i ".msg"-format direkt på kommandoraden utan att behöva\n programmera i Perl. Verktyget kräver att det rekommenderade paketet\n libemail-address-perl är installerat.'}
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
  (ROOT/'DDTP-nonqt-review-357.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
