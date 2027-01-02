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

TEXT={'libayatana-common0': ('Gemensamma API-funktioner för Ayatana System Indicators (delat bibliotek)', 'Clarified shared API functions.'), 'libicu4j-java': ('Bibliotek för Unicode-stöd och internationalisering', 'Clarified ICU internationalization and portability.'), 'fonts-terminus-otb': ('Terminus – lättlästa OpenType-bitmappsteckensnitt med fast bredd', 'Corrected font weights and fixed-width sizes.'), 'libxmmsclient6': ('XMMS2 – klientbibliotek', 'Clarified client-server model and formats.'), 'liblua5.1-0-dev': ('Utvecklingsfiler för Lua 5.1', 'Corrected Lua C API and development resources.'), 'hyphen-en-us': ('Avstavningsmönster för engelska (USA)', 'Corrected hyphenation terminology.'), 'gir1.2-rb-3.0': ('GObject-introspektionsdata för musikspelaren Rhythmbox', 'Corrected Rhythmbox names and introspection data.'), 'libjava3d-jni': ('Java 3D-API (Java JNI-bibliotek)', 'Clarified Java 3D graphics and JNI library.')}
PINNED={'libayatana-common0': ('e977a98a2d1a107c66280f5081f6bf6f1999f4d125393c2035a0c9c71231c9bc', 'f37bd749629165224e06b27a716d4880fb5dd2be7146bbe0fd0bf40846f93cd7'), 'libicu4j-java': ('644243e4751b3e2ceab40bfb878edf4f52dbb030ab8052876eec466828855615', '85353078c2368a7dbd59b8d26c37740270e329d542fd163346bc2aa2c8f42b9b'), 'fonts-terminus-otb': ('5dff8d2bfca81addea9ae2821763ce045014e1748810b9436b9e4ed9041e02e5', '639395724dac6ac6bbd18425555f40084bd52a569a5dae27186918ec542d98b9'), 'libxmmsclient6': ('8b61eb17b6b505f3e9cafa9e9a2430ac2393515a5528791b667aedf9464aa9b4', '7f9577796b38ecaaa8eda9cd10b92a17227450e490d83bbf4dccf1674730f2a1'), 'liblua5.1-0-dev': ('a5019620862be22a935ff48b99dc7f56119a998f82b3f9e638e87582bb44c6b5', '014a347e8923b694db96112f0a18a0e91cb2454a6525b7383c5a7232c23de61d'), 'hyphen-en-us': ('bab970db77d105f7a664f9c6fc161518c393136586f66134d47619030b06d5e8', '4cbb94b017656ab7c1f05e066bcd04e87dd7c6efc5d00a7aa4e422a4f0ab8da0'), 'gir1.2-rb-3.0': ('4b93f1ae3f6c37e51ca25528aeacc9cdeead78901cd39095a812dd4430ed7320', '5ffb5638f64771383b218474236a2b6d1a890999411eb5941c6d29cc3e68fa2c'), 'libjava3d-jni': ('c15a39f6cb30f0aa7c8c5a257cc4792ae4d3176fb18ec335f31bccc1333d4d75', '3bf0290a9937a8f862b9854ab8904feefdd4e3503ccbb05f7f52637680fda091')}
LONGS={'libayatana-common0': ' Detta paket innehåller gemensamma API-funktioner som används av Ayatana System\n Indicators.\n .\n Paketet innehåller det delade biblioteket.', 'libicu4j-java': ' ICU är en mogen, allmänt använd uppsättning C/C++- och Java-bibliotek för\n Unicode-stöd, internationalisering och globalisering av programvara\n (i18n/g11n). Den växte fram ur JDK 1.1-internationaliserings-API:er, som\n ICU-teamet bidrog med, och projektet fortsätter att utvecklas för det mest\n avancerade Unicode/i18n-stödet. ICU kan användas på många plattformar och ger applikationer\n samma resultat på alla plattformar och mellan C/C++- och Java-programvara.', 'fonts-terminus-otb': ' Dessa är teckensnitt med fast bredd som är lämpliga för terminaler, redigerare\n etc. Om du måste arbeta under längre tid framför bildskärmen (dvs. över åtta\n timmar), kan du finna att användningen av dessa teckensnitt minskar dina\n ögontrötthet.\n .\n Detta paket innehåller normala, feta och sneda teckensnitt i följande\n storlekar: 6x12, 8x14, 8x16, 10x20, 11x22, 12x24, 14x28 och 16x32.', 'libxmmsclient6': ' XMMS2 är en omarbetning av XMMS musikspelare. Den har en klient-server-modell,\n vilket tillåter flera (även simultant!) användargränssnitt, både textbaserade och\n grafisk. Alla vanliga ljudformat stöds med hjälp av insticksprogram. Dessutom finns\n det ett flexibelt mediebibliotek för att organisera din musik.\n .\n Detta paket innehåller ett klientbibliotek skrivet i C.', 'liblua5.1-0-dev': ' Lua är ett kraftfullt, lätt programmeringsspråk utformat för att utöka\n applikationer. Språkmotorn är tillgänglig som bibliotek, med ett C-API som gör\n det möjligt för programmet att utbyta data med Lua-program och även att utöka\n Lua med C-funktioner. Lua används också som ett allmänt, fristående språk\n genom den enkla kommandoradstolk som tillhandahålls.\n .\n Detta paket innehåller utvecklarresurser för att använda Lua-biblioteket.\n Installera det om du utvecklar program som använder Lua:s C-API, i C eller C++.', 'hyphen-en-us': ' Detta paket innehåller avstavningsmönstren för engelska (USA).\n .\n Du kan använda dessa mönster med program som utnyttjar libhyphen, som\n LibreOffice.', 'gir1.2-rb-3.0': ' Rhythmbox är ett mycket lättanvänt program för uppspelning och hantering av musik som\n stöder ett brett utbud av ljudformat (inklusive mp3 och ogg).\n .\n Paketet innehåller introspektionsdata för Rhythmbox kärnbibliotek. Det kan\n användas för att skriva och köra insticksprogram för Rhythmbox i tolkade språk\n som stöder det.', 'libjava3d-jni': ' Med Java 3D API kan man skapa tredimensionella grafikapplikationer och\n Internetbaserade 3D-appletar. Det ger högnivåkonstruktioner för att skapa och\n manipulera 3D-geometri och bygga de strukturer som används för att rendera\n geometrin. Med denna programvara kan du effektivt definiera och återge mycket\n stora virtuella världar.\n .\n Detta paket innehåller Java JNI-biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-255.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
