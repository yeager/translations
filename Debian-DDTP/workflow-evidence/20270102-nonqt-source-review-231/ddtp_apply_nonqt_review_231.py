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

TEXT={'libpstoedit0t64': ('PostScript till redigerbar vektorgrafik – körtidsbibliotek', 'Corrected PostScript and vector graphics terminology.'), 'r-cran-relimp': ('GNU R-paket för inferens om prediktorers relativa betydelse', 'Clarified relative importance of predictors.'), 'gnome-package-updater': ('Uppdaterare för programpaket i GNOME', 'Corrected package update and abstraction wording.'), 'libredis-perl': ('Beständig nyckelvärdesdatabas med nätverksgränssnitt – Perl-klientbibliotek', 'Clarified atomic operations and persistent data.'), 'python3-astropy': ('Kärnfunktioner för astrofysik med Python', 'Corrected astronomy research and affiliated package wording.'), 'libdatetime-calendar-julian-perl': ('Juliansk kalender som komplement till DateTime', 'Preserved DateTime module and manual names.'), 'ruby-pkg-config': ('Implementering av pkg-config för Ruby', 'Clarified native extension dependency discovery.'), 'yq': ('YAML-processor för kommandoraden – omslagsprogram för jq', 'Clarified YAML, XML and TOML conversion pipelines.')}
PINNED={'libpstoedit0t64': ('3b6ebe57e6b2f5eb3f3d1a040142722145f380bbaed063466b055302e8f087f3', '59bbe52cefb5a599c0082decab983b8d3475110ebb272ad71996860f461276df'), 'r-cran-relimp': ('e5e2af393bbf010e3449d9c1b9b06f8f216885208d295b2d546807cfeca27118', '2ca0e3ea64914b73fc7a57215769148e3d6a28f13ea0a1ff4159f5712c898412'), 'gnome-package-updater': ('9c636286052ae7a096cd0b61d5fdb729a89b9d227a2c71a0880b13f5e51d7398', '5eaddbe70d21d1c4a47cf3cdcbe816a838c6be3f34759119a1bc603b18c71873'), 'libredis-perl': ('22eeb95e2a309eed4a510c09fbafba1d99fea18be4e5fc06aecca468cbbf1472', '86b18dc7fe11de2643bc5cb6a1c158672e1cab16ae2e60ee7b14d6db13e35ac1'), 'python3-astropy': ('01617d9944a3788af8027c153089cfc47b483874f895224543c8a4dcc547e660', 'be2a335617766ad5d3d6f46d7822be5bcc4935a04443bb498013b48861e4423d'), 'libdatetime-calendar-julian-perl': ('dbeb001648ca3a0c69e2ad2049024bf281fbbe64c693409aa8f127f0595919fe', '7b8a1c5828f8e521f0cccef38984da39b40e1ad86d5b51f4829dbcb523c4f5f3'), 'ruby-pkg-config': ('b7724ef80f73921f1a9ccc32b67d350c6b33737a4740fe96ed7a9109f4c28987', '4ced65ac4f6ff2febbdcce3489396071b57d26dc2b157b05daee89ab27902f34'), 'yq': ('94fe613068ee72308479a3e15c636d9ce554dd7c131cbbda2d953428b927c870', 'd2ab26428c3bbd1bf8c5fdc0afa73268832ab9131c7d390e12ab706ae163b335')}
LONGS={'libpstoedit0t64': ' pstoedit är ett ramverk för att konvertera PostScript- och PDF-filer\n till olika redigerbara vektorgrafikformat.', 'r-cran-relimp': ' Detta paket tillhandahåller funktioner som underlättar inferens om den\n relativa betydelsen av prediktorer i en linjär eller generaliserad\n linjär modell.', 'gnome-package-updater': ' GNOME Package Updater låter dig uppdatera paket på systemet utan att\n starta om det. Du kan visa detaljer om varje uppdatering och välja vilka\n som ska tillämpas.\n .\n Uppdateringsverktyget använder PackageKit som abstraktionslager för\n pakethantering.', 'libredis-perl': ' Redis är en nyckelvärdesdatabas som liknar memcache, men datamängden är\n beständig. Redis har dessutom inbyggt stöd för att atomärt ändra och\n fråga efter datastrukturer som listor och mängder.\n .\n Detta paket innehåller Perl-klientbiblioteket.', 'python3-astropy': ' Paketet astropy innehåller kärnfunktioner och några vanliga verktyg som\n behövs för astronomisk och astrofysisk forskning med Python. Det kan\n utökas med ett antal anslutna paket som är avsedda att fungera\n tillsammans med kärnpaketet.', 'libdatetime-calendar-julian-perl': ' DateTime::Calendar::Julian implementerar den julianska kalendern.\n DateTime::Calendar::Julian implementerar alla metoder i DateTime. Se\n manualsidan DateTime(3) för samtliga metoder.', 'ruby-pkg-config': ' pkg-config kan användas i extconf.rb för att med hjälp av\n pkg-config-databasen identifiera vilka bibliotek som behövs för att\n kompilera inbyggda Ruby-tillägg. Observera att paketet bara använder\n databasen.', 'yq': ' yq omkodar YAML-dokument till JSON och skickar dem vidare till jq.\n Paketet innehåller också xq, som omkodar XML till JSON med hjälp av\n xmltodict och skickar resultatet till jq, samt tomlq, som använder\n biblioteket toml för att omkoda TOML till JSON och sedan skickar\n resultatet till jq.'}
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
  (ROOT/'DDTP-nonqt-review-231.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
