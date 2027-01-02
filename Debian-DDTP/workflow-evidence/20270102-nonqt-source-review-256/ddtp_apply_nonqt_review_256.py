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

TEXT={'python3-wcmatch': ('Bibliotek för matchning av filnamn med jokertecken (Python 3)', 'Corrected wildcard and glob matching terminology.'), 'libglfw3-dev': ('Portabelt bibliotek för OpenGL, fönster och inmatning – utvecklingsfiler', 'Clarified GLFW integration and event handling.'), 'node-d3-color': ('Färgrymder för RGB, HSL, Cubehelix, Lab och HCL (Lch)', 'Corrected color spaces and module name.'), 'libverto-libev1t64': ('Abstraktion av händelseslingor för bibliotek – libev', 'Clarified event loop abstraction.'), 'gir1.2-totem-1.0': ('GObject-introspektionsdata för mediespelaren Totem', 'Clarified Totem introspection data.'), 'libecore-audio1': ('Ecore-funktioner för ljuduppspelning och inspelning', 'Corrected Ecore audio and event loop terminology.'), 'python3-stone': ('Gränssnittsbeskrivningsspråk (IDL) för API:er (Python 3)', 'Corrected Stone code generator terminology.'), 'r-cran-maps': ('Visa geografiska kartor', 'Clarified separate map packages.')}
PINNED={'python3-wcmatch': ('592187709ff91033366c13add92415af8003e6e367513e646870626b840f32ba', 'd392739021d5caacd7cccbdb70abefd5e016a92b340963ce2ccb157cbb3d6a04'), 'libglfw3-dev': ('a0e0073a522893170f4257b405e5ec24504fcbc61767ac49cb5d530a5edb19e7', '02d25520a78b8e979411a3170462a484a29540f424334ce4c917e2b6e1487cf9'), 'node-d3-color': ('5ebfd13e7482f4331d0982866d09590d06b3173ac3305b33172a25db3afc0d93', 'f50e7276b6a9c2b7a393de3f75c2414566aeb91d29844f512b3e3c8e678a0319'), 'libverto-libev1t64': ('d0cb68bf739c5f38a95e914c0566f67ea44fe2eb70ef98169bbe49ad5e850229', 'df8de2469264c97749a0407ed277b1c15d599425c7ea8ba7ddee135f647d7f85'), 'gir1.2-totem-1.0': ('af46a87146c4ec92a6f047efa56e500578c3f307687cd10a52d749a10e45299d', 'df52ea9dae70bcbe6733183daac26f10e44ac44fc4af274e716b40f7d500c243'), 'libecore-audio1': ('1aae0133da8ab92db5e883ee9ecbc61bf5ccff2bcaa32953246162efed6b3773', '31b9d4b764293dedae32a3ad71c6550b12fe519a2e722e6c76c66b7152240e6c'), 'python3-stone': ('4b3405616fbffa1753bba7853502738ffb131845281a2faacd66c824b95aff6e', 'e3bded712380c534f51c77b259bfd2238d709a48e1c87fda7a188125adf90143'), 'r-cran-maps': ('071645737741f36c2259cecec925011c4052d44338af45cf69ea49f174fdafe8', 'c67b8b0290c2d270471336e515e4601f93851518724a6c3db0c23d3d2eccab3a')}
LONGS={'python3-wcmatch': ' Wildcard Match ger en förbättrade bibliotek för fnmatch, glob och pathlib för att\n ge filmatchning och globbning som närmare följer funktionerna som finns i Bash.\n På vissa sätt liknar dessa bibliotek Pythons inbyggda bibliotek eftersom de\n tillhandahåller ett liknande gränssnitt för att matcha, filtrera och globba\n filsystemet. Men de innehåller också ett antal funktioner som finns i Bashs\n globbing såsom escape-sekvenser med omvänt snedstreck, expansion av klammerparenteser och grupper med utökade globmönster,\n etc. De lägger också till ett antal nya användbara funktioner, såsom globmatch\n som fungerar som fnmatch, men för sökvägar.\n .\n Wildcard Match lägger också till ett filsökverktyg som heter wcmatch som är\n byggt ovanpå fnmatch och globmatch. Det skrevs ursprungligen för Rummage, men\n delades upp i detta projekt för att användas av andra projekt som kan tycka\n att dess tillvägagångssätt är användbart.\n .\n Bash används som en guide när man fattar beslut om beteende för fnmatch och\n glob. Beteende kan skilja sig mellan olika Bash-versioner, men ett\n försök görs att hålla Wildcard Match med de senaste relevanta ändringarna.\n .\n Detta paket installerar biblioteket för Python 3.', 'libglfw3-dev': ' GLFW är ett plattformsoberoende bibliotek med öppen källkod för att\n skapa fönster med OpenGL-kontext och hantera indata och händelser. Det är lätt\n att integrera i befintliga program och tar inte över huvudslingan.\n .\n Detta paket tillhandahåller utvecklingsfiler.', 'node-d3-color': ' Även om webbläsaren förstår mycket om färger ger den begränsad hjälp med\n att manipulera färger via JavaScript. Modulen d3-color tillhandahåller\n därför representationer av olika färgrymder för angivelse, konvertering och\n manipulering. Se även d3-interpolate för färginterpolering.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'libverto-libev1t64': ' Libverto finns för att isolera bibliotek från den speciella händelseslinga som\n valts av ett program. Libverto tillhandahåller ett asynkront\n programmeringsgränssnitt oberoende av en viss händelseslinga och tillåter\n program att ansluta detta gränssnitt till vilken händelseslinga de än väljer.\n .\n Paketet innehåller stöd för libev-händelseslingaen.', 'gir1.2-totem-1.0': ' Totem är en enkel men ändå funktionsrik mediaspelare för GNOME som kan läsa\n ett stort antal filformat.\n .\n Detta paket innehåller introspektionsdata för mediespelaren Totem.\n .\n De kan användas av paket med GIRepository-formatet för att generera dynamiska\n bindningar.', 'libecore-audio1': ' Ecore är ett bibliotek för bekvämlighetsfunktioner. Det ger abstraktioner för\n hantering av timrar, markeringar, Xdnd, händelseslingor, och mycket mer. Mycket av\n Ecores funktionalitet implementeras i externa moduler.\n .\n Detta paket innehåller Ecore-omslag och bekvämlighetsfunktioner för\n ljuduppspelning och inspelning.', 'python3-stone': ' Det officiella språket för API-specifikationer från Dropbox. Definiera ett\n API en gång i Stone. Använd bakändar, det vill säga kodgeneratorer, för att\n översätta specifikationen till objekt och funktioner i valfria\n programmeringsspråk.\n .\n Detta paket innehåller Python 3-versionen av biblioteket.', 'r-cran-maps': " Visning av kartor. Projektionskod och större kartor finns i separata paket\n ('mapproj' och 'mapdata')."}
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
  (ROOT/'DDTP-nonqt-review-256.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
