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

TEXT={'kile': ('Integrerad LaTeX-miljö för KDE', 'Correct LaTeX editor terminology and file extensions.'), 'python3-trie': ('Implementering av datastrukturen trie i ren Python (Python 3)', 'Use tree and key mapping terminology for tries.'), 'libjs-jquery-ui-theme-south-street': ('Temat South Street för jQuery UI', 'Preserve the theme name.'), 'libjs-jquery-ui-theme-ui-darkness': ('Temat UI Darkness för jQuery UI', 'Preserve the theme name.'), 'python3-git': ('Python-bibliotek för att arbeta med Git-förråd', 'Correct repository and Git object terminology.'), 'python3-trio-websocket': ('Python-bibliotek för WebSocket-servrar och klienter (Python 3)', 'Clarify Sans-IO state machine and I/O terminology.'), 'php-soap': ('SOAP-modul för PHP [standard]', 'Correct PHP module and version wording.'), 'distcc': ('Enkel klient och server för distribuerad kompilering', 'Clarify distributed compilation and requirements.')}
PINNED={'kile': ('f6bbfc76f984c2cb2378b6168440d532b3fee1f36698e4bae5a5504a742b67dc', 'da86e4767afec39c9de980f9d01a76495f591676f9b3de88562e6edd63012e51'), 'python3-trie': ('5c38e391fd230d0df2fc0576137da67c9b944b4498dd828b9622040e0cf6666f', '5ca5f70bf6ec76d73990a34ae58f9a2d1f5b1bc6ed0c6a551ad0b983159daf3a'), 'libjs-jquery-ui-theme-south-street': ('8aff4adbdda26e2c860dd44da8a74b4c0157d4bd830181187887f9e9eb795721', '683c4a020ae6dad7f62100f8107fe7506373ecdd1f2eebb739037a3a9da40782'), 'libjs-jquery-ui-theme-ui-darkness': ('752bd1c58ea8cf35e99f9ed0520763ddafeeda0b56bb83e2a12ef302bd0b0177', '9d2027fcbd0576a338138b77104e65ae7235dd4eb099ad57274d94c9f08460ce'), 'python3-git': ('e99a0c8bdd59073ce8acc028077315680ddb419763a5ea334164151aae349ed0', '6f37eae45a4cb3839cc3b447d032838ed385bccf5311f7e512fcf22340f31645'), 'python3-trio-websocket': ('0fb001db094828c6de5275c1230b21451dd18a6e6f0ccf6c46b053d1d9e73f11', '5f348a77105b744afae80585027331b42f34cdbcbc1e7d04eb267d5f55ac6133'), 'php-soap': ('f26a31b9295c44eedb815c85347a765210193178fade4b88b865ec64ffbb20e1', '13a8d5d2b3e26a51bd9e2cf944a7d556409c2016e1b1666116512b6eab6b6973'), 'distcc': ('3d9319f6e74200833c1af389c0b7b03e9bd9331c49e8629c8c08432ea9a2f2f8', 'd3f76aac97922b5ff0b25b183d1dafb9b888dbf80e2d7ea2d167b23ee4fddf32')}
LONGS={'kile': ' Kile är en användarvänlig LaTeX-källkodsredigerare och ett TeX-skal för KDE.\n .\n Källeditorn är en flerdokumentseditor avsedd för .tex- och .bib-filer. Menyer,\n guider och automatisk komplettering tillhandahålls för att hjälpa till med\n infogning av taggar och kodgenerering. En strukturell vy av dokumentet hjälper till\n med navigering inom källfiler.\n .\n TeX-skalet integrerar de olika verktyg som krävs för TeX-bearbetning. Det\n hjälper till med LaTeX-kompilering, DVI- och visning av PostScript-dokument,\n generering av bibliografier och index och andra gemensamma uppgifter.\n .\n Kile kan stödja stora projekt som består av flera mindre filer.', 'python3-trie': ' En trie är en ordnad träddatastruktur som lagrar en avbildning där nycklarna\n är sekvenser, vanligtvis strängar över ett alfabet. Utöver att implementera\n gränssnittet för avbildningen kan trie-strukturer hitta objekten för ett\n givet prefix och omvänt hitta objekten vars nycklar är prefix till en given\n nyckel.\n .\n Detta är Python 3-paketet.', 'libjs-jquery-ui-theme-south-street': ' Detta paket innehåller CSS-stilar och bildfiler', 'libjs-jquery-ui-theme-ui-darkness': ' Detta paket innehåller CSS-stilar och bildfiler', 'python3-git': ' GitPython-projektet ger tillgång till objektmodellen för ett Git-förråd, så\n Python kan användas för att manipulera det. Förrådsobjekt kan öppnas eller\n skapas, som sedan kan navigeras för att hitta överordnade incheckningar, träd, blobbar\n med mera.\n .\n Detta paket tillhandahåller Python 3.x-modulen.', 'python3-trio-websocket': ' Det här biblioteket implementerar både server- och klientaspekter av\n WebSocket-protokollet och strävar efter säkerhet, korrekthet och ergonomi. Det\n är baserat på projektet wsproto, som är en I/O-oberoende tillståndsmaskin (Sans-IO) som\n implementerar majoriteten av WebSocket-protokollet, inklusive inramning,\n kodekar och händelser. Det här biblioteket hanterar I/O med hjälp av\n Trio-ramverket. Det här biblioteket klarar testsviten Autobahn Test Suite.\n .\n Detta paket innehåller Python 3-versionen av biblioteket.', 'php-soap': ' Detta paket tillhandahåller en SOAP-modul för PHP.\n .\n PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt\n skriptspråk med öppen källkod som är särskilt lämpat för webbutveckling och\n kan inbäddas i HTML.\n .\n Detta paket är ett beroendepaket, som beror på standardversionen av PHP (för\n närvarande 8.6).', 'distcc': ' distcc är ett program för att fördela kompileringen av C- eller C++-kod\n över flera maskiner på ett nätverk. distcc ska alltid generera samma resultat\n som en lokal kompilering, är enkel att installera och använda, och är ofta\n betydligt snabbare än en lokal kompilering. distcc kräver inte att alla maskiner\n delar filsystem, har synkroniserade klockor eller har samma bibliotek eller\n headerfiler installerade.'}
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
  (ROOT/'DDTP-nonqt-review-325.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
