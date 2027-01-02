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

TEXT={'python3-bson-ext': ('C-tillägg till paketet python3-bson', 'Correct Swedish compound and extension terminology.'), 'cachefilesd': ('Stöd för FSCache på redan monterade filsystem', 'Clarify userspace support for CacheFiles.'), 'gnome-packagekit-common': ('Gemensamma datafiler för GNOME PackageKit', 'Correct grammar and D-Bus spelling.'), 'ibrazilian': ('Brasiliansk portugisisk ordbok för ispell', 'Correct Swedish grammar in the dictionary description.'), 'libnetplan1': ('Körningsbibliotek för deklarativ nätverkskonfiguration', 'Use Swedish terms for backend and runtime library.'), 'python3-pymongo-ext': ('C-tillägg till paketet python3-pymongo', 'Correct Swedish compound agreement.'), 'gir1.2-gfls-1': ('Bibliotek för inläsning och sparande av filer i gedit – GObject-introspektion', 'Retain the transitional package meaning.'), 'php-wikidiff2': ('Extern diffmotor för MediaWiki', 'Use natural Swedish phrasing for file loading and saving.')}
PINNED={'python3-bson-ext': ('cffe418b9730bd2f8c61cb6c896e0f20555696ef63a70205811b6666a09e772d', '29c58b366e8d1f343924a84e5933f40f7e102e6fc610cb8beafcc1071d2968b6'), 'cachefilesd': ('da963e474878c5267dea97c15784a90b29112dc0f2c339a5e4203010a6a61772', '61c094e858100bf70efaff39236ab072f445e1675a299e91f52194632cc04de0'), 'gnome-packagekit-common': ('d85bcaf05b3e22a8e68668b07feef89bbf13dc2fcac2d527b057cee36c2eca78', '2b188eb8b72d9e74e88da3ee197b48dff35be657c683e7b73ef8278c88dff423'), 'ibrazilian': ('106b414dc530deb3ab5401004dd507a55867ea19a150dec5811e5420e0a4e5ac', '23ac380553b208751c8af104dba66e1f0fd9842d8efc7bc7eb0018c295236764'), 'libnetplan1': ('faa0a649bdf0e9d60703628940808eeb2f5712aac8f6fcb6eda563474055390d', '3ed37f3cdf4027e9f810a6413e10bc55f85a87c1bcafd0dfadea85ce7f1a79fc'), 'python3-pymongo-ext': ('f77a914948816609b174f22c15dc0b95a3379f95d9c460e26eb16f6acb43dca6', 'e10acb7141b75f007010deba2a53fde72f11ddb0744b7f82741f312560dd0e0d'), 'gir1.2-gfls-1': ('b59b305bf32f10331742caad18cf46f33a11410a0f5df3a47ccd8c645dd5cddb', 'f89ba1ac8b5d8f722204ab543c6d0c6d7a9e798eda705822a241c1315a9681b1'), 'php-wikidiff2': ('5e422135e0fdfd8590ae19bb9ebdb7fbc99e7960b94aa775de8cb6d92c7b65b6', '4e04ae8f822581a31e104e9a115b42f5360b183507623581c2b23c745fa84faa')}
LONGS={'python3-bson-ext': ' BSON Python 3-modulen innehåller all logik för kodning och avkodning av binär JSON\n för MongoDB. Detta paket innehåller ett tillägg skrivet i C för högre\n prestanda.', 'cachefilesd': ' FSCache är en generisk cachehanterare i Linux-kärnan som kan användas av\n nätverk och andra filsystem för att cachelagra data lokalt.\n .\n CacheFiles är en bakände för FSCache som är avsett att användas som cache för en\n katalog på ett redan monterat filsystem av lokal typ (t.ex. Ext3). Det här\n paketet installerar det stöd i användarutrymmet som bakänden CacheFiles kräver.', 'gnome-packagekit-common': ' PackageKit gör det möjligt att utföra enkla programhanteringsuppgifter via ett\n D-Bus-gränssnitt, till exempel uppdatera cachen, uppdatera, installera och ta\n bort programpaket eller söka efter multimediekodekar och filhanterare.\n .\n Det här paketet innehåller gemensamma filer för alla GNOME\n PackageKit-moduler.', 'ibrazilian': ' Det här är den brasilianska portugisiska ordboken för ispell, sammanställd av\n Ricardo Ueda Karpischek <ueda@ime.usp.br>.\n .\n Den nuvarande statusen är tillräckligt bra för att användas för dagliga behov.\n Den här ordboken utvecklas på ett strukturerat sätt. Verb behandlas separat av\n ett särskilt program, en verbkonjugerare (conjugue). Namnen delas in i\n semantiska klasser för att underlätta komplettering och revidering av\n ordförrådet.', 'libnetplan1': ' Netplan läser nätverkskonfigurationsfiler i YAML som skrivs av\n administratörer, installerare, molnavbilder eller andra systeminstallationer.\n Under tidig systemstart genererar det sedan bakändesspecifika\n konfigurationsfiler i /run för att överlämna styrningen av enheter till en\n viss nätverksdemon.\n .\n De bakändar som stöds för närvarande är networkd och NetworkManager.\n .\n Paketet innehåller nödvändiga körningsbiblioteksfiler.', 'python3-pymongo-ext': ' Pymongo tillhandahåller ett gränssnitt för enkel åtkomst till MongoDB från\n Python 3. Detta paket innehåller ett tillägg skrivet i C för högre prestanda.', 'gir1.2-gfls-1': ' libgedit-gfls är ett bibliotek för att läsa in och spara filer i\n textredigeraren gedit.\n .\n Detta paket innehåller bindningen för GObject-introspektion.', 'php-wikidiff2': ' Wikidiff2 är en PHP-modul som tillhandahåller en extern diffmotor för\n MediaWiki. Den utför jämförelser på ordnivå (avgränsade med mellanslag)\n på allmän text och jämförelser på teckennivå på text som består av tecken\n från det japanska och thailändska alfabetet och de enhetliga Han-tecknen.'}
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
  (ROOT/'DDTP-nonqt-review-307.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
