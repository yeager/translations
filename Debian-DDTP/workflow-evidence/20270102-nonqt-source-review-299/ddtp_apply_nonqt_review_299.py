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

TEXT={'libfdt-dev': ('Bibliotek för hantering av platta enhetsträd – utvecklingsfiler', 'Corrected device tree development wording.'), 'libfilehandle-unget-perl': ('Perl-modul för att återföra flera byte till indataströmmen', 'Corrected unget and input stream terminology.'), 'libsdl2-gfx-1.0-0': ('Tillägg för ritning och grafiska effekter i SDL2', 'Corrected drawing and frame-rate wording.'), 'node-combined-stream': ('Sammanfogar strömmar efter varandra – modul för Node.js', 'Preserved Node.js module name and stream concatenation.'), 'node-form-data': ('Skapar multipart/form-data-strömmar – modul för Node.js', 'Preserved module name and multipart format.'), 'planner-data': ('Datafiler för Planner', 'Corrected project management and architecture-independent files.'), 'libeclipse-osgi-java': ('Eclipse OSGi-systempaket', 'Corrected OSGi launcher and bootstrap wording.'), 'libmariadb-java': ('Java-databasdrivrutin för MariaDB och MySQL', 'Corrected JDBC driver wording.')}
PINNED={'libfdt-dev': ('37baaaa20b4a1f89f9534e84c3ce8171ed24c92141b6e4d2b08b7b679f4a1cb8', '663c662ed121ef107e36f3d33a6142b8b0d115dc6513df4e606614c4bac85aac'), 'libfilehandle-unget-perl': ('626e6be6ace4d3b054f563b7697241df73879e0379d69a4baa6e57d75c50b2cb', '4ecb3a67704e462f0a4a0449a5ba3224b654abb916430e969daa7add1455da63'), 'libsdl2-gfx-1.0-0': ('ae19fa278d69d54067e33c25774c0398f1dc1fae9def24ff8bfac0e10e641820', 'cc59f7958c7aba960b6d6a97af405c84db6986d2dba075f8439e30e588343b8a'), 'node-combined-stream': ('5d5c12717aee5725332a3e2e49ce3d57aea9e1c229a1fb5196e682e8c0515c2a', '759f19359c2dc0b4b72904e7474c9a284a728f9ba3624a7b617243cafc24f430'), 'node-form-data': ('a9c56321008f9a89e074859f41cea5354587993c943be59a4fce6129e19a32fb', '2692e1aaeedf8f23156bc37c3efa6684ac0f93d865b9decfb1842c77b84735f3'), 'planner-data': ('5f1a6fdbf435be156934ae7b09d43c8b0a26016c30913b8dad38347c469f16bf', '5682d69d88b57a38e9d10211ef41350ad5de5e252382c8da049e50d20866b24e'), 'libeclipse-osgi-java': ('3952dc289c27345d5f7dba7992c0947070c336fdb65debae51c431ce436e71db', '25da7dd2fe15f59f4a95e5c6ed18224c5ad3ce403aacaa82638e437987250865'), 'libmariadb-java': ('a2126a31586970c5d086a19889fb5707d7b5845702def90fcbd3c61efd0174ee', '43281183d50eeb3bf7e4282db03b3e0dc32ffdd159b0614e67199d9d30a0a1ea')}
LONGS={'libfdt-dev': ' Detta bibliotek innehåller funktioner för att hantera platta enhetsträd.\n .\n Detta paket innehåller de filer som behövs för utveckling mot libfdt.', 'libfilehandle-unget-perl': ' FileHandle::Unget är en Perl-modul som direkt kan ersätta\n standardmodulen FileHandle. Den gör det möjligt att återföra mer än en\n byte till indata. Den tillhandahåller också ungets för att återföra en\n sträng, vilket är användbart om filhandtaget avser en ström där du inte\n bara kan använda seek() för att gå bakåt.', 'libsdl2-gfx-1.0-0': ' SDL2_gfx är ett tillägg till SDL2-biblioteket som tillhandahåller\n grundläggande kantutjämnade ritrutiner för exempelvis linjer, cirklar och\n polygoner, interpolerad rotation och skalning av SDL2-ytor, styrning av\n bildfrekvensen och MMX-bildfilter.\n .\n Detta paket innehåller SDL2_gfx-biblioteket för körning.', 'node-combined-stream': ' node-combined-stream kan användas för att lägga samman flera strömmar\n efter varandra.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'node-form-data': ' node-form-data kan användas för att skicka formulär och uppladdade\n filer till andra webbapplikationer.\n .\n Modulens API är inspirerat av specifikationen w3c XMLHttpRequest.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'planner-data': ' Planner är ett projektledningsprogram med stöd för Gantt-diagram,\n resursfördelning och integration med andra GNOME-program.\n .\n Detta paket innehåller datafiler för Planner, exempelvis bilder, ikoner\n och arkitekturoberoende filer.', 'libeclipse-osgi-java': ' Komponenten Equinox Framework ska vara en fullständig implementation av\n specifikationen OSGi Core Framework R4. Komponenten skapar också\n startprogram, infrastruktur för uppstart och tillämpningsmodeller som\n underlättar användningen av Equinox OSGi i produkter för slutanvändare.\n .\n Detta paket innehåller paketet org.eclipse.osgi.', 'libmariadb-java': ' MariaDB Connector/J är en ren Java-drivrutin som är kompatibel med\n JDBC 4.5 och används för att ansluta program utvecklade i Java till\n MariaDB- och MySQL-databaser.'}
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
  (ROOT/'DDTP-nonqt-review-299.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
