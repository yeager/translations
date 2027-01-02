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

TEXT={'libjgoodies-common-java': ('Gemensamt JGoodies-bibliotek för Java', 'Preserved JGoodies Common name.'), 'libvecmath-java': ('Paket för vektormatematik i javax.vecmath', 'Corrected vector and matrix terminology.'), 'r-cran-covr': ('Kodtäckning för paket', 'Clarified code coverage and supported languages.'), 'libecore-fb1': ('Ecore-funktioner för rambuffertskärmar', 'Corrected Ecore event loop terminology.'), 'libadplug-2.4-0': ('Fritt AdLib-ljudbibliotek', 'Clarified AdPlug playback and hardware.'), 'libsaxon-java': ('XSLT-processor för Saxon', 'Corrected XSLT recommendation terminology.'), 'python3-ttkthemes': ('Teman för ttk-tilläggen till python3-tk', 'Corrected ttk themes and runtime.'), 'node-d3-axis': ('Visar automatiska referenslinjer för skalor', 'Corrected axis component and reference marks.')}
PINNED={'libjgoodies-common-java': ('59717947649e68df40bd01bc0bd9d33fa8adeb2c0480b722fbdd3f938ca528bf', '7a985c30afa349ad4edf47f91e3358c12a1cbcc43e9e237bc4e0f2339f5f044a'), 'libvecmath-java': ('bd78efca54c2c02d7132d935c5db8d8652fd289fc98a4b779d6695d56768c264', 'de4d158e2a5940d9d93a436259b9e192740d85ebfbc5625f552aa6ed381f6a48'), 'r-cran-covr': ('9cf679730810b33bd2c7e59a07579ca3d7c44188b3a6618ab66517df00bf60c3', 'b6b10b0b2432606c926f0ecff200b2652b85c369d30ece586a7563bb21b74b15'), 'libecore-fb1': ('6b9d7610eafdc4d36186b842b50a38fcfb1647efb74e5cc5655ba8e2d945e731', 'f93e420b1d0a295a2792396bbe3fd7ef62d2ea4cb5a88c050edc1f239a394221'), 'libadplug-2.4-0': ('8dcc561f6c020f1fedf7c356a39ba9d3ed756322803ff487bfb65ddeb388d130', '3aea5f8be93202859130a3a8026356b5e5edaef1283a213c7f7e6d4c291e5da1'), 'libsaxon-java': ('f85aeee8ff80521a3b7e92fa0b269bb9bc908b1262c8f6f4924e1f5a434c8aa6', 'a60fbd02b6624486584fc0c2dc770d48bcfc62a57d4f51dcd79cabe3d7eaa5ac'), 'python3-ttkthemes': ('ed1f238f90187b121e90fc7585e8e0e86df0e109737caa79f077eafe9f8a4da6', '6fbe7cbe6726a7c15267686e6d667fc40dc900498379b4eb3d52426228e85215'), 'node-d3-axis': ('3da2d87ef8499a8a904e30aec28e7781cd370d487b9553570e3fabe58e3ee0e4', 'ff7823c739223e93ecb390943f9a32e328fa695b14c889f210cae6aabd41bc04')}
LONGS={'libjgoodies-common-java': ' JGoodies Common-biblioteket ger hjälpkod för andra JGoodies-bibliotek\n och -program.', 'libvecmath-java': ' Detta paket innehåller klasser för 3-dimensionella vektorer och punkter, 4-dimensionella vektorer, 4x4- och\n 3x3-matriser, kvaternioner och axel-vinkel-kombinationer som ofta används för\n matematik för datorgrafik. De flesta klasserna har enkel- och\n dubbelprecisionsversioner. Generiska matriser med LU- och SV-dekomposition finns också.', 'r-cran-covr': ' Spåra och rapportera kodtäckning för ditt paket och (valfritt) ladda upp\n resultaten till en täckningstjänst som "Codecov" <https://about.codecov.io>\n eller "Coveralls" <https://coveralls.io>. Kodtäckning är ett mått på hur stor del av koden som körs av en uppsättning tester. Det är ett indirekt mått på\n testkvalitet och fullständighet. Paketet är kompatibelt med alla testmetoder\n eller ramverk och spår täckning av både R-kod och kompilerad C-, C++-,\n Fortran- och Rust-kod.', 'libecore-fb1': ' Ecore är ett bibliotek för bekvämlighetsfunktioner. Det ger abstraktioner för\n hantering av timrar, markeringar, Xdnd, händelseslingor, och mycket mer. Mycket av\n Ecores funktionalitet implementeras i externa moduler.\n .\n Detta är en del av Enlightenment Foundation Libraries (EFL).\n .\n Detta paket innehåller Ecores funktioner för rambuffertsystem.', 'libadplug-2.4-0': ' AdPlug är en fri, plattformsoberoende, hårdvaruoberoende AdLib-ljudspelarbibliotek, främst skrivet i C++ och ges ut under LGPL. AdPlug spelar\n ljuddata, ursprungligen skapats för AdLib (OPL2) och Sound Blaster (Dual\n OPL2/OPL3) ljudkort, direkt från sitt ursprungliga format med hjälp av en emulator\n eller genom att använda den verkliga hårdvaran. Ingen OPL-chip krävs för\n uppspelning.', 'libsaxon-java': ' Saxonpaketet är en samling verktyg för behandling av XML-dokument och\n implementerar rekommendationen XSLT 1.0, inklusive XPath 1.0, i sin helhet.\n .\n Saxon är känt för att fungera bra för att behandla DocBook XML-dokument med\n DocBook XSL Stylesheets. Relaterade paket gör processen enkel.', 'python3-ttkthemes': ' Detta paket innehåller ett antal teman för ttk-tillägget för Tkinter av olika\n författare. ttkthemes stöder skapandet av anpassade teman baserade på statiska\n teman under körtiden.\n .\n Detta paket tillhandahåller Python 3-versionen.', 'node-d3-axis': ' Axelkomponenten återger referensmärken för skalor som människor kan läsa.\n Det underlättar en av de mer tidskrävande uppgifterna vid visualisering av data.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.'}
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
  (ROOT/'DDTP-nonqt-review-258.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
