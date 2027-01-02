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

TEXT={'libghc-colour-dev': ('Modell för mänsklig färguppfattning', 'Corrected colour model synopsis.'), 'libghc-quickcheck2-dev': ('Bibliotek för automatisk testning med Haskell för GHC', 'Corrected property-based testing terminology.'), 'libghc-ansi-terminal-dev': ('Enkelt ANSI-terminalstöd med Windows-kompatibilitet', 'Clarified terminal operations and compatibility.'), 'libghc-async-dev': ('Kör IO-operationer asynkront och invänta resultaten', 'Clarified asynchronous thread and result types.'), 'libghc-blaze-html-dev': ('Bibliotek med HTML-kombinatorer för Haskell', 'Corrected HTML variants and combinators.'), 'libghc-comonad-dev': ('Komonader för Haskell 98', 'Corrected comonad terminology.'), 'libghc-distributive-dev': ('Distributiva funktorer för Haskell', 'Corrected duality of functors.'), 'libghc-strict-dev': ('Strikta varianter av Haskells standarddatatyper', 'Preserved Haskell type names and IO operations.')}
PINNED={'libghc-colour-dev': ('25dea1ce8217c423c18c6544cf6edbf862915026fec7150b518c1e1b17441da5', '176ffceb96d0db4033833b72b6f6230004d2789f7ed7e6626c6c301b9c4141b9'), 'libghc-quickcheck2-dev': ('6721d7b08d0b4a45577eaa44c142f74b4c60142eab7aed286a3c47a35b6c9540', '6bc0666c075229217f1e8a2ff63904b8cd81aaf4c17a654d497dc1438314ba4e'), 'libghc-ansi-terminal-dev': ('d2bd523f2a329e529d88f06156b7eb0f9a6dc4f8b795fad226011b365cf0cf4e', '704d99fe0b9a5e674cb09b3958188303147be674419c696c1faa453c2983368d'), 'libghc-async-dev': ('335962c0369fa4049f96a58e0270244e6bdbd1fd0be35b9349158c582c73c476', 'b4417e36ac7e335ce0a6c7d2e881aa1ff6c448429d461fbd31238a882e9921bc'), 'libghc-blaze-html-dev': ('b95d7c16333521e6ba7a6cc703ac7e46cbf6fa80cd96797d1f14d17bb8dca40e', 'c9550c0ac6d534c8fd9516861b7d556f3e6640e779d09821b380001a209fb0be'), 'libghc-comonad-dev': ('29fc9bfd82e759573a918fe141943942760d02e707397db9959055dcf76364f1', '125b9afedec0f5abc210bca7cf86a96733322c5440396a84d538bc857989370c'), 'libghc-distributive-dev': ('2ab366e39dc9341f59291495151b8367cd54730f03d3be65f061f4b82afdca75', '5689813b5d6438d8d093ea27e52fa13f1874698cb43c09aa7e88a46234e009a5'), 'libghc-strict-dev': ('426a9883baeda0f3154a209dbb8a8e9edeb962938de85cefa28632e9b0d1c7ce', '92bf68dc7afb51ce86642fdeb5489a64a2a54d3e9efd6c9823ce66c81b2f0588')}
LONGS={'libghc-colour-dev': ' Detta paket tillhandahåller en datatyp för färger och transparens. Färger kan\n blandas och sättas samman. Flera färgrymder stöds. En modul med färgnamn\n (Data.Colour.Names) ingår.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-quickcheck2-dev': ' Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n .\n QuickCheck är ett bibliotek för automatisk testning av Haskell-program.\n Programmeraren ger en specifikation av programmet i form av egenskaper som\n funktionerna ska uppfylla. QuickCheck testar sedan att egenskaperna gäller i\n ett stort antal slumpmässigt genererade fall. Specifikationerna uttrycks i\n Haskell med kombinatorer som definieras i QuickCheck-biblioteket.\n QuickCheck tillhandahåller kombinatorer för att definiera egenskaper,\n observera fördelningen av testdata och definiera testdatageneratorer.', 'libghc-ansi-terminal-dev': ' ANSI-terminalstöd för Haskell möjliggör förflyttning av markören, rensning\n av skärmen, färgutskrift, visning och döljning av markören samt ändring av\n titeln. Det är kompatibelt med Windows och de Unix-system som har\n ANSI-terminaler, men endast GHC stöds som kompilator.\n .\n Detta paket innehåller de vanliga biblioteksfilerna.', 'libghc-async-dev': ' Paketet tillhandahåller ett gränssnitt på högre nivå för trådar, där en\n (Async a) är en samtidig tråd som så småningom levererar ett värde av typ a.\n Paketet ger sätt att skapa Async-beräkningar, invänta deras resultat och\n avbryta dem.\n .\n Detta paket innehåller de vanliga biblioteksfilerna.', 'libghc-blaze-html-dev': ' Med detta Haskell-bibliotek kan du enkelt skapa HTML-kod utan att\n uttryckligen skriva taggar och attribut genom att kombinera de operatorer\n som biblioteket tillhandahåller. Det kan skapa HTML 4 i varianterna Strict,\n Transitional och Frameset samt HTML 5-kod.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-comonad-dev': ' Komonader för Haskell 98\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-distributive-dev': ' Detta paket tillhandahåller en typklass för distributiva funktorer. Dessa är\n duala till traverserbara funktorer.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-strict-dev': ' Detta paket tillhandahåller strikta versioner av vissa av Haskells\n standarddatatyper (par, Maybe och Either). Det innehåller också strikta\n IO-operationer.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.'}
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
  (ROOT/'DDTP-nonqt-review-287.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
