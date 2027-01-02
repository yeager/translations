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

TEXT={'lib3mf1t64': ('Lib3MF är en C++-implementering av 3D Manufacturing Format', 'Corrected 3MF adoption and integration wording.'), 'python3-pylint-venv': ('Pylint-krok för samma Pylint-installation i olika virtuella miljöer', 'Clarified Pylint initialization hook and virtual environments.'), 'liblirc0t64': ('Stöd för infraröd fjärrkontroll – körtidsbibliotek', 'Corrected runtime library terminology.'), 'libnfc6': ('NFC-bibliotek (Near Field Communication)', 'Corrected low-level device and runtime library wording.'), 'exuberant-ctags': ('Skapa taggfiler med index över källkodsdefinitioner', 'Corrected language-construction spelling and index terminology.'), 'libc6-x32': ('GNU C-bibliotek: delade X32 ABI-bibliotek för AMD64', 'Clarified standard C and math shared libraries.'), 'printer-driver-splix': ('Drivrutin för Samsungs och Xerox laserskrivare med SPL2 och SPLc', 'Corrected printer model and Ghostscript wording.'), 'liberror-prone-java': ('Upptäck vanliga Java-fel vid kompilering', 'Clarified static analysis at compile time.')}
PINNED={'lib3mf1t64': ('b6e10c05748ed472caa030eab2e2bb9fa5411d237d7468d9c857f70789c8bacb', '8702745f14fe5963fd8ce4a264c6dd49f26975d482ad4ebb736f87047bcc8db4'), 'python3-pylint-venv': ('0654889994deca267def0b6f2af0e7f41d894d6403b7976e9ff7d9a4087c37b0', '428f6da6201bf56b022c177572bc81954ad319df149b78fe30a57fbb99d7da18'), 'liblirc0t64': ('a9e010aca1af63d54da65336ccdf7ee09651ccb6fbc2002d7a59b937f7a3a81b', '17430d12628e6fd48ec083fb2f9651a8714f6f662fe6f51017e97a2cbdae2c51'), 'libnfc6': ('9e0e97027d0550906ee3a8d97ac9e9f2900f10216e19b7f31113e759448cbb63', '316b0a650d0f7079afa6d3aecca8a38c56d2b230d61820842e370cb26ecbe15b'), 'exuberant-ctags': ('aa163303dbbce4df48ef0766eeab366185043df9402d7b704853a84d066f08dd', 'eb28f91364a0efeda8ab002d7ad1028a74afa6dace70a104651665bb599a101c'), 'libc6-x32': ('ac8b6c4e28b219fa0f470fe41b3c3d13c2c376ed3ffb21c7bfef87b2fa376203', '26f9a1751a6850642fe92429429548344f19f72d567e6289c76eaeda86c9015e'), 'printer-driver-splix': ('6a1a961e9b66d0bdc1efc3faba4cf52f9f5a616dc4aa6d7ec9575ea1536b4fab', 'd39a26ad76b9254ddef16ab39872641848281e4a9de9b9e0ca5288983ddd2abf'), 'liberror-prone-java': ('889d4b7499b022f059a54a4cc52672802b4b95c4b6357a47dcb110600d9e6abd', 'ae62a2419f3751bae1aae732c64c57c10048699db90e0816aeb25266cb4adf18')}
LONGS={'lib3mf1t64': ' För att 3MF ska bli en universell standard för 3D-utskrifter är det\n mycket viktigt att den snabbt tas i bruk. Biblioteket ska undanröja\n hinder för införandet hos alla tänkbara användare, vare sig det gäller\n programvaruleverantörer, maskinvaruleverantörer, tjänsteleverantörer\n eller mellanprogramvara. Specifikationen kan hämtas på\n http://3mf.io/specification/\n .\n Syftet är att erbjuda ett sätt med öppen källkod att integrera läs- och\n skrivfunktioner för 3MF samt verktyg för konvertering och validering av\n in- och utdata. 3MF-biblioteket ska tillhandahålla ett rent och\n lättanvänt API för att påskynda utvecklingen och hålla\n integrationskostnaderna så låga som möjligt.', 'python3-pylint-venv': ' Pylint tar inte hänsyn till den aktiverade virtuella miljön om det inte\n är installerat separat i varje miljö. Modulen tillhandahåller en\n initieringskrok för Pylint så att samma installation kan användas i\n olika virtuella miljöer.', 'liblirc0t64': ' LIRC står för "Linux Infra-red Remote Control".\n .\n Paketet innehåller interna LIRC-körtidsbibliotek som används av externa\n program (liblirc_client.so*), drivrutiner (liblirc_driver.so*) och interna\n LIRC-program (lirc_private.so*).', 'libnfc6': ' libnfc är ett bibliotek för Near Field Communication. Det döljer\n lågnivådetaljerna i kommunikationen med enheterna bakom ett lättanvänt\n högnivå-API. Det stöder de flesta enheter som bygger på NXP:s\n styrkretsar PN531, PN532 eller PN533.\n .\n Paketet innehåller de körtidsbiblioteksfiler som behövs för att köra\n programvara som använder libnfc.', 'exuberant-ctags': ' ctags tolkar källkod och skapar ett slags index som kopplar namnen på\n viktiga objekt, till exempel funktioner, klasser och variabler, till de\n platser där de definieras. Redigeringsprogram som vi och emacsen\n använder indexet för att gå till definitionen av ett angivet objekt.\n .\n Exuberant Ctags stöder alla konstruktioner i C och flera andra språk,\n såsom assembler, AWK, ASP, BETA, Bourne/Korn/Z-skal, C++, COBOL, Eiffel,\n Fortran, Java, Lisp, Lua, Makefile, Pascal, Perl, PHP, Python, REXX,\n Ruby, S-Lang, Scheme, Tcl, Verilog, Vim och YACC.', 'libc6-x32': ' Paketet innehåller delade versioner av C:s standardbibliotek och\n matematikbibliotek samt många andra bibliotek. Detta är bibliotekets\n X32 ABI-version för AMD64-system.', 'printer-driver-splix': ' Stöd för utskrift till SPL2- och SPLc-baserade skrivare. Hit hör de\n flesta billigare Samsung-laserskrivarna som inte förstår\n standardiserade språk som PostScript eller PCL. Både monokroma\n (ML-15xx, ML-16xx, ML-17xx, ML-2xxx) och färgmodeller (CLP-5xx,\n CLP-6xx) stöds. Även vissa Samsung-skrivare med andra varumärken, som\n Xerox Phaser 6100, fungerar med drivrutinen.\n .\n Observera att äldre SPL1-baserade modeller (ML-12xx, ML-14xx) inte\n fungerar. Använd dessa skrivare med den äldre "gdi"-drivrutinen som är\n inbyggd i GhostScript.', 'liberror-prone-java': ' Statiskt analysverktyg för Java som upptäcker vanliga programmeringsfel\n vid kompilering.'}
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
  (ROOT/'DDTP-nonqt-review-209.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
