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

TEXT={'python3-libdiscid': ('Python 3-bindning för libdiscid', 'Corrected CD table-of-contents and binding wording.'), 'r-cran-rcppparallel': ('Verktyg för parallellprogrammering med Rcpp', 'Clarified serial and parallel loops and aggregate values.'), 'fcitx5-module-fullwidth': ('Fcitx Input Method Framework v5 (modul för fullbreddstecken)', 'Corrected input-method framework terminology and grammar.'), 'libpython3.14-dev': ('Headerfiler och ett statiskt bibliotek för Python (v3.14)', 'Corrected header-file terminology and the split package name.'), 'libpinyin-data': ('Data för inmatningsbiblioteket PinYin/zhuyin', 'Clarified input-method library and mapping terminology.'), 'postsrsd': ('Uppslagstabell för Sender Rewriting Scheme (SRS) för Postfix', 'Corrected the compound lookup-table title.'), 'python3-cloudflare': ('Python-modul för kommunikation med Cloudflares v4-API', 'Clarified the API wrapper and compound title.'), 'evemu-tools': ('Linux Input Event Device Emulation Library – testverktyg', 'Corrected the kernel evdev device wording.')}
PINNED={'python3-libdiscid': ('80bae600169639cf93188a4741c8074bd7fb8b6e58acdd06c8e12442ffb4d4df', '9eb2e96818fd769e9c659dbcf69cfb141ea0393b07a4ce3ed3fcc7503eed2c36'), 'r-cran-rcppparallel': ('b4d7faa57f604e9dd4aec215212cb82093a17999c4cc9738947d56b62b50bd6a', '4032114dfc5f7d6d39e1a3db684fb5d9c2fbcfed918bba7d9efae045804648f1'), 'fcitx5-module-fullwidth': ('351384e91eb26c9ebbde8dc9097047a244af482eedf9ce66f9d34e1a59f1215b', '8049faee92b29667197ca7c68ffb584408eaa907e3722893faa2cb13d24696b6'), 'libpython3.14-dev': ('b950cb42e04d64a470d352c517afc733f78d9819e9022db8b0ca93cbb17557c7', 'a9263c9beb068f88f1eb4985ca6f3923b0d21db56f2979560b186db5f977444c'), 'libpinyin-data': ('3ab030f8cd77040478f4a0bd7428227d506246c9bae6d00d06a5ce8908132a64', 'f81aa241a03a934cc36bfc46fa965d7df9ed37e83c0d2f7b3c779aae0fa46572'), 'postsrsd': ('e805404643147c9a278889e4ae80e40af278eba0b48a67ac4c1281d3e54745f3', 'a0770fe064d472752c1b8d22e4c07132125817f49cd4c8f550ee8f4d6b9757cc'), 'python3-cloudflare': ('c871cb22d4109e317d244c9ba10533c9f7eea2402c703795ced5814d34ed1db6', '2592db919abf5a67a7285063796877209b9c66e2b604c8b084fe67c29dcab50d'), 'evemu-tools': ('faabe213670a8adca708bd8960023d64ca1a8dcbc80c8ca8362e5f63f1b770d0', 'e70bc4f8cb15f11a372edbca94eefbc7aa5409dcdb2b0417c51199b274d020fd')}
LONGS={'python3-libdiscid': ' libdiscid kan skapa MusicBrainz DiscIDs från ljud-CD-skivor. Det läser\n en CD-skivas innehållsförteckning och skapar en identifierare som kan\n användas för att slå upp skivan på MusicBrainz. python-libdiscid ger en\n bindning för att använda libdiscid från Python.\n .\n Detta paket tillhandahåller bindningen för Python 3.', 'r-cran-rcppparallel': ' Högnivåfunktioner för parallellprogrammering med Rcpp (GNU R).\n Funktionen parallelFor() kan till exempel användas för att fördela\n arbetet i en vanlig seriell for-slinga parallellt. Funktionen\n parallelReduce() kan användas för att ackumulera summor eller andra\n värden.', 'fcitx5-module-fullwidth': ' Fcitx5 är nästa generation av inmatningsramverket fcitx. Det ger en\n behaglig och modern inmatningsupplevelse med intuitiva grafiska\n konfigurationsverktyg. Ramverket är mycket utbyggbart och stöder\n verktygslådorna GTK+ och Qt, D-Bus-gränssnitt, ett stort antal\n skrivbordsmiljöer och ett utvecklarvänligt API.\n .\n Bland de nya funktionerna finns stöd för både Wayland och Xorg samt\n möjligheten att efterlikna inmatningsramverket IBus för bättre\n kompatibilitet mellan olika Linuxdistributioner och skrivbordsmiljöer.\n .\n Paketet tillhandahåller modulen för fullbreddstecken. Den förbättrar\n inmatningsupplevelsen för sådana tecken.', 'libpython3.14-dev': ' Headerfiler, ett statiskt bibliotek och utvecklingsverktyg för att bygga\n Python-moduler (v3.14), utöka Pythontolken eller bädda in Python (v3.14)\n i tillämpningar.\n .\n Underhållare av Python-paket bör läsa README.maintainers.\n .\n Paketet innehåller utvecklingsfiler. Det används normalt inte på egen\n hand, utan som beroende till python3.14-dev.', 'libpinyin-data': ' Projektet libpinyin syftar till att tillhandahålla de centrala\n algoritmerna för intelligenta, meningsbaserade kinesiska\n zhuyin-inmatningsmetoder. Libpinyin kan integreras med\n inmatningsramverk som IBus och Fcitx för att ge kinesiska användare\n inmatning baserad på Pinyin och zhuyin.\n .\n Paketet innehåller data som kopplingar mellan zhuyin och ord samt\n n-graminformation som används av libpinyins algoritmer.', 'postsrsd': ' PostSRSd ger Postfix stöd för Sender Rewriting Scheme (SRS) via\n TCP-baserade uppslagstabeller. SRS behövs om e-postservern fungerar som\n vidarebefordrare och e-posten kommer från en server där Sender Policy\n Framework (SPF) är aktiverat.', 'python3-cloudflare': ' python3-cloudflare är ett omslag kring Cloudflares v4-API som låter dig\n utföra de åtgärder som är tillgängliga i Cloudflares kontrollpanel.\n Du kan till exempel lägga till och ta bort zoner, ändra DNS-poster och\n ändra faktureringsuppgifter.', 'evemu-tools': ' Evemu-biblioteket och verktygen används för att beskriva enheter,\n spela in data, skapa emulerade enheter och spela upp data från\n kärnans evdev-enheter (inmatningshändelser).\n .\n Detta paket tillhandahåller testverktyg för evemu-biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-203.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
