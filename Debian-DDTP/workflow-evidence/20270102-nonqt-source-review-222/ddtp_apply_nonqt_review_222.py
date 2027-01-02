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

TEXT={'librecad': ('System för datorstödd konstruktion (CAD)', 'Corrected CAD drawing and schematic terminology.'), 'librecad-data': ('System för datorstödd konstruktion (CAD) – delade filer', 'Clarified platform-independent shared files.'), 'fonts-ebgaramond-extra': ('EB Garamond-teckensnitt med kapitäler och i TrueType-format', 'Corrected typeface revival and small-cap terminology.'), 'libjson-c-dev': ('Bibliotek för hantering av JSON – utvecklingsfiler', 'Corrected JSON object and header-file wording.'), 'orphan-sysvinit-scripts': ('Övergivna init-skript av System V-typ', 'Clarified conditional installation of init scripts.'), 'php-msgpack': ('PHP-tillägg för gränssnitt mot MessagePack', 'Corrected serialization and default PHP dependency wording.'), 'php-memcached': ('PHP-modul för memcached med libmemcached', 'Corrected library and server terminology.'), 'r-cran-rcolorbrewer': ('GNU R-paket med lämpliga färgpaletter', 'Clarified Color Brewer palettes and chart coloring.')}
PINNED={'librecad': ('27b50a158baa44412e670d16d9972f59e653999c210d481cd18fda0a3533efd7', 'b1f2231a82357df4601ef7f75a4d1eb2848c0b023e7db381fe5affe15013e2ed'), 'librecad-data': ('ab7b1aa214982fd346012473cc07a4d63438dd260480e880b6e99a622ef9466b', 'c17ae9fd7005c22a2ae2a8a69e279c35f93401e31bdcdf93230a37800a313338'), 'fonts-ebgaramond-extra': ('0ca5c1038ca77a3e993d5bae73f6f4f6bfe0b8fecc114740666ef046897307a1', '9dfb6dbaa7be6455cfcd3b5dd9c3591f20752ad6b5958e03462fabbce9f8b8a3'), 'libjson-c-dev': ('1ac3065deaec846fe12f96917661ed8a4c0b9a0f3f9a9579377fd28141829d42', '8ddc3cc9423629ae58b777b07643b8d7222353137b5dfd4eea56848c1908d23a'), 'orphan-sysvinit-scripts': ('2b51c9d956c8e66435c4a4027062cb980185c7a4ea5b4777383164eccd66d88f', '3b1382bf44064cc2243e18a5b624ba7e190adc824cc7449e5cd4cf11ee7985ee'), 'php-msgpack': ('f2a5bc6828fc7fcb688c88bc23b50e08f278c8b8ea985fa384a02433a3ca58aa', '8828c50f101aad37e70b95aae3ee685a87696a08875d84516e5981cd66accd55'), 'php-memcached': ('7d7ca7baf28f17c5fe00d341ba1de0f33c157cdc7fd99f2f7ae51a172517a556', 'a325f8d6500eda847dcf4fd50c9dae8cf2bf8b3c34033a9351e0b0e2298c8eb8'), 'r-cran-rcolorbrewer': ('2d07429559955b407e149c112b95604daa8ec4d7e554460668b9e971d16c70ec', '65f9ae61de9eb107ad3b3d81cf92b919dadf5a88ed6f286639ac477f2920655f')}
LONGS={'librecad': ' LibreCAD är ett program för datorstödd konstruktion (CAD) i två\n dimensioner (2D). Med LibreCAD kan du skapa tekniska ritningar, till\n exempel planer för byggnader och interiörer, ritningar av mekaniska\n delar samt scheman och diagram.', 'librecad-data': ' LibreCAD är ett program för datorstödd konstruktion (CAD) i två\n dimensioner (2D).\n .\n Paketet innehåller plattformsoberoende filer för LibreCAD, däribland\n teckensnitt, mönster och översättningar av gränssnittet.', 'fonts-ebgaramond-extra': ' EB Garamond är ett projekt med öppen källkod som återskapar Claude\n Garamonts berömda humanistiska typsnitt från mitten av 1500-talet.\n Paketet innehåller TrueType-teckensnitt (.ttf), webbteckensnitt (.woff)\n och teckensnitt med kapitäler.', 'libjson-c-dev': ' Biblioteket låter dig enkelt skapa JSON-objekt i C, mata ut dem som\n JSON-formaterade strängar och tolka JSON-formaterade strängar till\n C-representationen av JSON-objekt.\n .\n Paketet tillhandahåller utvecklingsheaderfiler för att kompilera program\n som använder libjson-c.', 'orphan-sysvinit-scripts': ' Paketet tillhandahåller System V-init-skript för paket vars underhållare\n har valt att ta bort dem från distributionen och enbart tillhandahålla\n en systemd-tjänstfil.\n .\n Det lägger bara filer i /etc/init.d/ när det berörda paketet är\n installerat på systemet.', 'php-msgpack': ' Tillägget ger ett API för kommunikation med serialiseringsformatet\n MessagePack.\n .\n Detta är ett tomt paket som beror på standardversionen av PHP.', 'php-memcached': ' Memcached är en cachetjänst som särskilt utformats för dynamiska\n webbprogram för att minska databasbelastningen genom att lagra objekt\n i minnet.\n .\n Tillägget använder biblioteket libmemcached för att tillhandahålla ett\n API för kommunikation med memcached-servrar.\n .\n Detta är ett tomt paket som beror på standardversionen av PHP.', 'r-cran-rcolorbrewer': ' Detta paket med funktioner för GNU R tillhandahåller paletterna\n "Color Brewer" för att rita kartor eller färglägga andra diagram.\n Se http://www.colorbrewer.org för information om Color Brewers\n färgscheman.'}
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
  (ROOT/'DDTP-nonqt-review-222.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
