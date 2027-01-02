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

TEXT={'libkf6plotting6': ('KPlotting – klasser för att rita diagram', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'ceph-mds': ('Metadataserver för Cephs distribuerade filsystem', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'breeze-icon-theme': ('Förvalt ikontema för Plasma (Breeze)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'thunderbolt-tools': ('Komponenter i användarutrymmet för Intel Thunderbolt', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libqgis-customwidgets': ('Anpassade QGIS-komponenter för Qt Designer', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'qgis': ('Geografiskt informationssystem (GIS)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'kmix': ('Volymkontroll och mixer', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'libkf6plotting6': ('63422eaaaf704ad766268813ef7307ac916421cabf96640ec873c2b22e8eb619', '0c6732c7f23b7763aa806fa2fbdfa063fe44126a33f47fb3371504059b0eafa4'), 'ceph-mds': ('c47972b378485f48cf52a1b94770078d02fa5aefb8a5c45b398ce8ca169b12e0', 'e2ef0d1b858534c605827e82314f6a2e76c22b63ac87a22cef6f73879b792d94'), 'breeze-icon-theme': ('631852ded968633f6fb6579af9027199fec4b9d8a77a918bfc75d73404c13b5d', '7d313d70bf680d660adf0a6494f2bc2d4382c9ce8d81f330b52678774068e4dd'), 'thunderbolt-tools': ('a502c4782dee4059a5bcb19ef6465ec54b939c922c1143afff98799abefac5f2', 'f4924f70ae398588ceb930ef1fd5cfa8e8d1f2f41be4fdb5b634fe0fb0838a8c'), 'libqgis-customwidgets': ('8bd4fd1ec60cff108a486efe981c767ea65e2f5687c0d61fa1456234617d6916', 'fb193e79e59adf795c8fa1b71d9dc244b920605b527352a5e5abb57a115e8c16'), 'qgis': ('ea192bcb45cf083f3272655698cde7e1bdda95934094ab35251d451fd3e5fc23', '16a7c949e30f440e5e1893d115b1c647b4e748be9682b7dd7765af3a2d597b16'), 'kmix': ('1166cced7121b892c425d1b940062309203b5d6122db6ae8868aac83f80033e7', 'a790df792e6b6eee3800d3ced93d753e9d103c2af94f4c9b2f62bf774d97cc0b')}
LONGS={'libkf6plotting6': ' KPlotWidget är en klass som härleds från QWidget och tillhandahåller en\n virtuell basklass för enkel diagramritning. Du behöver bara ange information i\n ”dataenheter”, alltså de naturliga enheterna för de data som ritas upp.\n KPlotWidget konverterar automatiskt allt till skärmpixlar.', 'ceph-mds': ' Ceph är ett distribuerat lagrings- och nätverksfilsystem som är utformat för\n att ge god prestanda, tillförlitlighet och skalbarhet.\n .\n Detta paket innehåller metadatademonen som används för att skapa ett\n distribuerat filsystem ovanpå Ceph-lagringsklustret.', 'breeze-icon-theme': ' Detta är det förvalda ikontemat för skrivbordet KDE Plasma 6.\n .\n Detta paket ingår i Breeze-modulen för teman.', 'thunderbolt-tools': ' Tillhandahåller komponenter för att använda Intel Thunderbolt-styrenheter med\n funktioner för säkerhetsnivåer.', 'libqgis-customwidgets': ' QGIS är ett geografiskt informationssystem (GIS) som hanterar, analyserar och\n visar databaser med geografisk information.\n .\n Paketet innehåller ett bibliotek för att använda särskilda QGIS-komponenter i\n Qt Designer.', 'qgis': ' Ett geografiskt informationssystem (GIS) hanterar, analyserar och visar\n databaser med geografisk information. QGIS stöder visning och redigering av\n shapefiler, lagring av rumsliga data med PostgreSQL/PostGIS, projektion i\n realtid, kartsammanställning och en rad andra funktioner via ett gränssnitt\n för insticksprogram. QGIS stöder också visning av olika georefererade\n rasterformat och format för digitala höjdmodeller (DEM), däribland GeoTIFF,\n Arc/Info ASCII Grid och USGS ASCII DEM.', 'kmix': ' KMix är en mixer för ljudenheter som används för att justera volymen, välja\n inspelningsingångar och ställa in andra maskinvarualternativ.\n .\n Detta paket ingår i KDE:s multimediemodul.'}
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
  (ROOT/'DDTP-nonqt-review-351.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
