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

TEXT={'binutils-mingw-w64-i686': ('Korsbinutils för Win32 (x86) med MinGW-w64', 'Clarify cross-toolchain targeting.'), 'isolinux': ('Samling starthanterare (ISO 9660-starthanterare)', 'Use samling for a collection of bootloaders.'), 'fonts-gfs-solomos': ('Antikt grekiskt snedställt typsnitt', 'Correct Swedish agreement and typeface terminology.'), 'libapache2-mod-jk': ('Anslutningsmodul för Apache 2 och Tomcats Java-servletmotor', 'Clarify the Tomcat connector and remote server.'), 'libcivetweb1': ('Inbäddningsbar webbserver med valfritt stöd för CGI, SSL och Lua (bibliotek)', 'Clarify embedded and standalone web server wording.'), 'virtuoso-opensource-7': ('Högpresterande databas – stödfiler', 'Correct the server framework synopsis and compound.'), 'monitoring-plugins-systemd': ('systemd-plugin för Nagios-kompatibla övervakningssystem', 'Use natural Swedish systemd state and timer terminology.'), 'libdb5.3-dev': ('Berkeley v5.3-databasbibliotek (utvecklingsfiler)', 'Use header-file terminology.'), 'php-redis': ('PHP-tillägg för kommunikation med Redis', 'Clarify the persistent key-value store and PHP extension.')}
PINNED={'binutils-mingw-w64-i686': ('52d69d4f2f88e6a297411b45ec8d90171f399992e1979fb6af14a8e5f28f2004', '04c466d1320de5f556330ec46de3894e1d516eec4e7fb7b7b7d3a2c49feec389'), 'isolinux': ('7c1a3701692c2de4cffb2cacb88023ad914d3041a2a252c440a1dda989021e26', 'a4221e354ca79da566d83c7b9b4c672a4ff0c8556dc4b64914b7ddb4cdf4a7ba'), 'fonts-gfs-solomos': ('88d65f91731d45764bae0d48f9e24b123a8bc740504db89a246b8f0e5617078e', '0dd58818fed59e632751d8b815bc27c2ed4bd718909a89f434d233d13d779826'), 'libapache2-mod-jk': ('abb0c795f696ea13624578cdaad40e4d00ae7eaf72145a21d7dae4af8a3a6aa4', '758b9d680a50be87375fdf9f806f4cd8edf861286fd2f0db837cb8d484e6b204'), 'libcivetweb1': ('800755fae3bc3ef14eff1324a444ddba119908667c8d6c4ef531129874c94ba7', '7ca61a8fb07403f10ebd02730a355830becf1aed34aa8aeb4cc123e519f46bd9'), 'virtuoso-opensource-7': ('454ca1a336cdf3f55bb0fb3755cc78f439b4ff1e2c24fd42eb8328a508ed2be8', '3aba8090f18815f5f43242881d9569c0b56ac4635b0bc78aee5a1e4b8583bdde'), 'monitoring-plugins-systemd': ('6047c44c73343e00d735022e8856b992c16f3bebeff339a8174b341eaa377abc', '21c4405c2c1f63c894c6a94c1c90474acfa0e6fed69cb28badedbde6b6e6696a'), 'libdb5.3-dev': ('f0057d557c924baa4c59722de5a1a7b69f9bb3b74ce294d022fa8d679cdf42b2', 'd9a1b19e50e598d32b16d73e72e98f46db0cc793c1ca5dc16ab1786303d29476'), 'php-redis': ('624216a201998c578156993fd0ede1d29c4f953817a47abef55830559a7e3d1f', 'f8304f453a56611adda7984a3c9179c2952bc64f5511b83957e3209e9af51945')}
LONGS={'binutils-mingw-w64-i686': ' MinGW-w64 tillhandahåller en utvecklings- och körtidsmiljö för 32- och\n 64-bitars (x86 och x64) Windows-program med hjälp av Windows API och GNU\n Compiler Collection (gcc).\n .\n Detta paket innehåller binutils-verktygen för 32-bitars Windows.', 'isolinux': ' syslinux är en uppsättning starthanterare som för närvarande stöder DOS FAT-\n och NTFS-filsystem (SYSLINUX), Linux-filsystemen ext2/ext3/ext4, btrfs och xfs\n (EXTLINUX), nätverksstart via PXE (PXELINUX) samt ISO 9660-CD-ROM (ISOLINUX).\n .\n Detta paket innehåller starthanteraren för ISO 9660-CD-ROM (ISOLINUX).', 'fonts-gfs-solomos': ' Från mitten av 1800-talet introducerades ett kursivt typsnitt med många\n kalligrafiska inslag i grekisk tryckkonst. Dess ursprung är okänt, men det var\n nästan säkert en produkt av ett tyskt eller italienskt typsnittsföretag. I\n det första typsnittet som trycktes i Grekland av typsnittsskäraren K.\n Miliadis (1850) listades typsnittet anonymt tillsammans med andra typsnitt på 11 punkter, och i Gr. Doumas odaterade typsnittprov framträdde det som ”11pt\n Greek inclined”. Under större delen av andra hälften av seklet användes\n typsnittet flitigt som kursiv stil för att betona ord, meningar eller utdrag.\n År 1889 inkluderade folioformatet Type Specimen från Anestis Konstantinidis\n förlag, tryckeri och typsnittsföretag också typsnittet som ”Greek inclined [9\n & 12 pt]”.\n .\n Den överdrivet kalligrafiska stilen hos tecknen, i kombination med de branta\n och obekväma sneda versalerna, var dock inte populär under 1900-talet och\n typsnittet överlevde inte den mekaniska typsnittsskärningen och gjutningen.\n Typsnittet har återupplivats digitalt, som en del av vår typografiska\n tradition, av George D. Matthiopoulos och ingår i GFS typsnittsbibliotek under\n namnet GFS Solomos, till minne av den store grekiske poeten Dionisios Solomos\n från 1800-talet.', 'libapache2-mod-jk': ' Apache Tomcat är referensimplementeringen för Java Servlet- och JavaServer\n Pages (JSP)-specifikationen från Apache Jakarta-projektet.\n .\n Det här paketet innehåller en Apache 2-modul (mod_jk) för att vidarebefordra\n förfrågningar från Apache till Tomcat med hjälp av protokollet AJP 1.3 eller\n 1.4. Den kan kommunicera med Tomcat på den lokala datorn eller med en\n fjärrmotor med hjälp av TCP.', 'libcivetweb1': ' CivetWeb är en lättanvänd och kraftfull webbserver i C (C/C++) som kan bäddas in med\n valfritt stöd för CGI, SSL och Lua. CivetWeb har en MIT-licens så att du kan\n vara innovativ utan begränsningar.\n .\n CivetWeb kan användas av utvecklare som ett bibliotek för att lägga till\n webbserverfunktionalitet till en befintlig applikation.\n .\n Den kan också användas av slutanvändare som en fristående webbserver som körs\n på en Windows- eller Linux-dator. Den finns tillgänglig som en enda körbar\n fil, ingen installation krävs.\n .\n Det här paket innehåller det delade biblioteket för civetweb.', 'virtuoso-opensource-7': ' OpenLink Virtuoso är en högpresterande objektrelationell SQL-databas. Den\n erbjuder transaktioner, en smart SQL-kompilator, säkerhetskopiering under\n drift, stöd för SQL:1999 och ett kraftfullt språk för lagrade procedurer med\n stöd för Java eller .NET på serversidan. Den stöder alla större gränssnitt för\n dataåtkomst, däribland ODBC, JDBC, ADO.NET och OLE/DB.\n .\n Detta paket tillhandahåller serverramverket för Virtuoso.', 'monitoring-plugins-systemd': ' Denna systemd-kontroll för Nagios-kompatibla övervakningssystem rapporterar\n ett systemd i degraderat tillstånd till din övervakningslösning. Den kan också användas för\n att övervaka enskilda systemd-tjänster och timerenheter i systemd.', 'libdb5.3-dev': ' Detta är utvecklingspaketet som innehåller headerfiler och statiska bibliotek för\n Berkeley v5.3-databasbiblioteket.', 'php-redis': ' Det här tillägget gör det möjligt för PHP-program att kommunicera med Redis\n beständiga nyckel-värdelager. Modulen php-redis tillhandahåller ett enkelt\n objektorienterat gränssnitt.\n .\n Detta är ett tomt paket som är beroende av standardversionen av PHP.'}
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
  (ROOT/'DDTP-nonqt-review-313.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
