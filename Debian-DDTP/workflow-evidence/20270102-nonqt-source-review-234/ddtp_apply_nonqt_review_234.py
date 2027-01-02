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

TEXT={'libemail-valid-perl': ('Perl-modul för att kontrollera giltigheten hos e-postadresser på internet', 'Clarified address syntax validation and delivery limitation.'), 'liblocale-codes-perl': ('Samling Perl-moduler för hantering av lokalkoder', 'Clarified ISO code categories.'), 'libudunits2-data': ('Data för hantering av enheter för fysikaliska storheter', 'Corrected physical unit data terminology.'), 'python3-rpm': ('Python 3-bindningar för RPM', 'Clarified package management and bindings.'), 'xfce4-fsguard-plugin': ('Insticksprogram för filsystemsövervakning i Xfce4-panelen', 'Corrected mount point and threshold wording.'), 'libbit-vector-perl': ('Perl-modul för bitvektorer med mera', 'Clarified arbitrary-size integer and matrix operations.'), 'appmenu-gtk3-module': ('D-Bus-exportör för GtkMenuShell (GTK+ 3.0)', 'Preserved GTK menu API names and export semantics.'), 'libappmenu-gtk3-parser0': ('Tolk från GtkMenuShell till GMenuModel (GTK+ 3.0)', 'Clarified GtkMenuShell to GMenuModel conversion.')}
PINNED={'libemail-valid-perl': ('860c60b4b76116ef13deaa99ed26b4c8185a1a511950ba82e263fbd365aadcae', '2395bfc662cb819c84cf996fb14ac8a593159eaf452f7e6d0050b48e7ef37271'), 'liblocale-codes-perl': ('4079424988bea61ce61eb914b748d9c1b050bb318e72df21160fdefe5e38f0bd', '5bfeb6c93f324d640f094aa10d8873128397384f40c3b11fbd7253a07484e7b0'), 'libudunits2-data': ('9dcf3b26a6e0e06f605af78b4e9f643b3576b98f2a4b55a1a22ae22b7d56d26b', '2c53c3d01b3400d8344a603a079b4cf21f82e64ab1fc0fc3c8a80b7d01023c48'), 'python3-rpm': ('0120bf72ea962db0b3b1ad21b900d47b1a6863d594c14fe9803da189c8f2fdad', '24301ae4bae019270d2e02667901afc4b24477af205759bce867292e55607b62'), 'xfce4-fsguard-plugin': ('0540e18aef034431cad33080a32f5031e2d245f93cb457284d914e9bf9c91cba', '9c69387a52fb8a8fcf39e0aa109e491304a3155fff341eb04f2a5715db16556d'), 'libbit-vector-perl': ('9b8a3736868a873427b1dc5561f213d6070b829ca059ed66c37ea22b98c1bb38', '38f0558f82b0b9e463d21a9a57faa72deadd4e5f7dd29231ad7682f1fe12604f'), 'appmenu-gtk3-module': ('cffa5d125c8131df04545bbbeaf2f7b452858c8e3da39151058f8edeb7d01eaf', 'd0f3aaff3c187b6999855f9453e599ec63e0d40b353487a95fa195020164f52d'), 'libappmenu-gtk3-parser0': ('4d5b6ce311b9ca34a1bd284a22dc2060c691edbd320556155185385ed901d92b', '711134160440c14f62f3f1fc3c724639255a8d5f33c6ceb13a344c7da8bfc614')}
LONGS={'libemail-valid-perl': ' Email::Valid avgör om en e-postadress är korrekt utformad och\n kontrollerar vid behov om det finns en e-postvärd för domänen.\n .\n Observera att det inte går att avgöra om en adress når en giltig\n mottagare utan att faktiskt försöka leverera ett meddelande.', 'liblocale-codes-perl': ' Locale::Codes innehåller Perl-moduler som kan behandla ISO-koder för att\n identifiera språk, länder, skriftsystem, valutor och fonder.\n .\n Det består av ett antal moduler för var och en av de olika kodtyperna.', 'libudunits2-data': ' Paketet UDUNITS stöder enheter för fysikaliska storheter, till exempel\n meter och sekunder. Det stöder omvandling mellan sträng- och\n binärrepresentationer av enheter, aritmetiska operationer på enheter\n och omvandling av numeriska värden mellan kompatibla enheter. Paketet\n är skrivet i C.\n .\n Detta paket tillhandahåller datafilerna som biblioteket använder.', 'python3-rpm': ' RPM Package Manager (RPM) är ett kommandoradsbaserat pakethanteringssystem\n som kan installera, avinstallera, verifiera, fråga efter och uppdatera\n programvarupaket.\n .\n Paketet innehåller Python-bindningarna till librpm, så att Pythonskript\n kan hantera RPM-paket och RPM-databasen.\n .\n Detta paket installerar biblioteket för Python 3.', 'xfce4-fsguard-plugin': ' Insticksprogrammet fsguard kontrollerar ofta det lediga utrymmet på en\n vald monteringspunkt och visar ett larm om utrymmet understiger den\n angivna larmgränsen.', 'libbit-vector-perl': ' Bit::Vector är en modul för att hantera bitvektorer, heltalsmängder,\n ”aritmetik med stora heltal” och booleska matriser, alla av godtycklig\n storlek. Den är effektiv vad gäller algoritmisk komplexitet och därmed\n snabb vid körning. Den tillhandahåller också överlagrade operatorer för\n enkel användning.', 'appmenu-gtk3-module': ' GTK+-modul för att exportera äldre menyer som GMenuModels.\n .\n Många program implementerar menyer som GtkMenuShell och GtkMenuItem\n och vill inte migrera till det nyare GMenuModel-API:et.\n .\n GTK+-modulen AppMenu söker efter dessa menutyper och exporterar\n motsvarande GMenuModel-implementation.\n .\n Detta paket innehåller AppMenu-modulen för GTK+ 3.0.', 'libappmenu-gtk3-parser0': ' GTK+-modul för att exportera äldre menyer som GMenuModels.\n .\n Många program implementerar menyer som GtkMenuShell och GtkMenuItem\n och vill inte migrera till det nyare GMenuModel-API:et.\n .\n GTK+-modulen AppMenu söker efter dessa menutyper och exporterar\n motsvarande GMenuModel-implementation.\n .\n Biblioteket konverterar GtkMenuShell till GMenuModel för program som\n använder GTK+ 3.0.'}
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
  (ROOT/'DDTP-nonqt-review-234.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
