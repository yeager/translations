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

TEXT={'libcommons-daemon-java': ('Bibliotek för att starta Java-program som demoner', 'Corrected shutdown and cleanup wording.'), 'libodbccr2': ('ODBC-markörbibliotek för Unix', 'Corrected ODBC cursor library name.'), 'libxdg-basedir1': ('Implementering av XDG:s specifikationer för baskataloger', 'Clarified base-directory specification.'), 'python3-pecan': ('WSGI-webbramverk med objektdispatch för Python 3.x', 'Corrected WSGI object dispatch and development server terminology.'), 'colordiff': ('Verktyg för att färglägga utdata från diff', 'Clarified diff wrapper and syntax highlighting.'), 'libdata-compare-perl': ('Perl-modul för rekursiv jämförelse av Perls datastrukturer', 'Corrected data structure and overloaded conversion wording.'), 'libva-glx2': ('API för videoacceleration (VA) för Linux – GLX-körtidsbibliotek', 'Corrected hardware acceleration and video processing terms.'), 'libguestfs-tools': ('Hanteringssystem för gästdiskavbildningar – verktyg', 'Preserved exact tool names and guest disk image terminology.')}
PINNED={'libcommons-daemon-java': ('1f6c2eedee7ba4354f0f54c7381862bd8021ce0b46f86824f3670b0de5562663', '51a7bac38810cbcb97d5809d4f69f684f1b070d8f9d32fe398ab07adfc40dee8'), 'libodbccr2': ('c1de2fa6ef24795438f957dc86ec3d6bfff38a1ebb7d52aa04e2c7b4ad1e387a', '5c601667577ee528585b8e4dab3796b3be97c3e67364fdf409505b048f13d784'), 'libxdg-basedir1': ('df2063fad3f58f06d8e2b01fa1e0cfcfd916578390744433d2078d52a1fe3c5c', '24a8620e947b15b3cacaea60471770da7ba6a0317c2c1df10d7b0166293180f9'), 'python3-pecan': ('d229e2b143df5da28ab7fa30a59e8564395144a13019cd88399a6362326d1c54', '42dc797d8ba1e41a2dd509ed660683eb5c650e443451fe1c61bacc88658dfc33'), 'colordiff': ('ea043719f8a1f79fd99150297abc3b9005e85f896a81327d5849eac3ad0c0aea', '0e212a0ac51b9606d923477e8da10a210e229c3b1658f7f20b3028ec88db80f8'), 'libdata-compare-perl': ('ca5fa84aa0eca1e35e867e2522003cb71cfc8df6f5d48970e50613b48cc11837', '5042a3ced125d01ff79eeee3d8135664669082cf7284ce432743111e8baa349f'), 'libva-glx2': ('a5b282d1696339da22739d3cacc961b2042892a35b33a5bd66274fb45c5ea75f', 'ff464f6aedb537b8650d90548ed724103d9a7b4679dcc2083911569c492acb58'), 'libguestfs-tools': ('ece3265116201e1b06bac37a7196af8ec2e64dc488917f1f89bd7905aa704632', 'd9021c4e0810ba6210ddb14b047539bf5cd63ec11f2c54618401ae41b9ef9955')}
LONGS={'libcommons-daemon-java': ' Paketet Daemon från Apache Commons kan användas för att utveckla\n Java-program som kan startas som demoner. Programmet får till exempel\n besked om en avstängning så att det kan utföra städarbete innan\n operativsystemet avslutar dess process.\n .\n Paketet innehåller Java-biblioteket. Du behöver också binärfilen för\n din arkitektur, som tillhandahålls av paketet jsvc.', 'libodbccr2': ' UnixODBC är en implementation av standarden Open Database Connectivity,\n ett abstraktionslager för databaser som låter program använda många\n olika relationsdatabaser via ett enda bibliotek.\n .\n Detta paket tillhandahåller markörbiblioteket för unixODBC.', 'libxdg-basedir1': ' XDG Base Directory Specification anger var användarfiler ska sökas genom\n att definiera en eller flera baskataloger i förhållande till vilka\n filerna ska placeras.\n .\n Biblioteket implementerar funktioner för att lista katalogerna enligt\n specifikationen och tillhandahåller några funktioner på högre nivå.', 'python3-pecan': ' Python-modulen Pecan är ett WSGI-webbramverk med objektdispatch som är\n utformat för att vara litet och snabbt med få beroenden. Pecan levereras\n med en lättviktig WSGI-utvecklingsserver baserad på Pythons\n wsgiref.simpleserver. Pecan-program har också ett interaktivt\n Python-skal för att köra uttryck i en miljö som liknar den där programmet\n körs, med kommandot "pecan shell".\n .\n WSGI står för "Web Server Gateway Interface". Det definierar ett\n enkelt och allmänt gränssnitt mellan webbservrar och webbprogram eller\n ramverk för programspråket Python.\n .\n Detta paket innehåller Python 3.x-modulen.', 'colordiff': ' ColorDiff är ett omslagsprogram för kommandot diff. Det ger samma\n utdata som diff, men med färgmarkeringar som förbättrar läsbarheten.\n Färgschemana kan anpassas.\n .\n Utdata liknar syntaxmarkeringen i Vim eller Emacs när man redigerar en\n programfix som skapats av diff.', 'libdata-compare-perl': ' Modulen Data::Compare jämför två av Perls datastrukturer rekursivt.\n Den hanterar direkt flera inbyggda datatyper, som skalärer, referenser\n till skalärer, arrayer, hashtabeller och underrutiner, kompilerade\n reguljära uttryck och glober. För objekt försöker den göra det rätta\n och jämför den underliggande datatypen.\n .\n Det är dock inte alltid önskvärt, särskilt för komplexa objekt som\n överbelastar sträng- eller talkonvertering. Du kan därför utöka modulen\n med egna insticksprogram för särskilda datastrukturer via\n Data::Compare::Plugins. Det ingår här och är inget separat paket.', 'libva-glx2': ' Video Acceleration API (VA API) är ett bibliotek (libVA) och en\n API-specifikation som ger åtkomst till grafikmaskinvarans (GPU)\n acceleration för videobearbetning på Linux och UNIX-baserade\n operativsystem. Accelererad bearbetning omfattar videodekodning,\n videokodning, blandning av underbilder och rendering.\n Intel utformade ursprungligen specifikationen för sin serie GMA\n (Graphics Media Accelerator) av GPU:er. API:et är dock inte begränsat\n till GPU:er eller Intels maskinvara. Andra tillverkare kan också fritt\n använda det för maskinvaruaccelererad videodekodning.\n .\n Detta paket tillhandahåller biblioteket libva-glx.', 'libguestfs-tools': ' Biblioteket libguestfs ger åtkomst till och möjlighet att ändra\n diskavbildningar för gäster.\n .\n Detta paket innehåller programmen libguestfs-test-tool och\n libguestfs-make-fixed-appliance.'}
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
  (ROOT/'DDTP-nonqt-review-211.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
