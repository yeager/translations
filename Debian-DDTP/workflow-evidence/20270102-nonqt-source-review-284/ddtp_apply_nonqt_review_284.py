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

TEXT={'libexcel-writer-xlsx-perl': ('Modul för att skapa Excel-kalkylblad i XLSX-format', 'Corrected XLSX support limitations.'), 'libghc-th-abstraction-dev': ('Enklare gränssnitt för information om datatyper i Template Haskell', 'Corrected Template Haskell and datatype terminology.'), 'libgirepository-1.0-dev': ('Bibliotek för hantering av GObject-introspektionsdata – utvecklingsfiler', 'Corrected introspection headers.'), 'libheadius-options-java': ('Java-bibliotek för JVM-konfiguration med egenskaper', 'Corrected property-based configuration and types.'), 'libtree-simple-perl': ('Perl-modul med en enkel trädstruktur', 'Corrected tree hierarchy and contract terminology.'), 'libghc-dlist-dev': ('Haskell-bibliotek för differenslistor', 'Clarified difference list complexity.'), 'libghc-split-dev': ('Haskell-bibliotek för att dela listor', 'Corrected list splitting and combinators.'), 'libghc-parallel-dev': ('Haskell-bibliotek för parallell programmering med GHC', 'Checked parallel programming wording.')}
PINNED={'libexcel-writer-xlsx-perl': ('27caae3d2668aa93bfac3d359024c3f1f7b57c28de0797d9a404ec19fdd466ba', 'd22f48f8cbb717e6a2891b8af7b531efbeb7304b1ded327754047d06aabf589e'), 'libghc-th-abstraction-dev': ('f0222bfe9b43c892a574a7f1ef314760a6de9cbfe428dca5a2055db37f47d6f1', 'bc0915a4e06f7a4977b87e473bb737446f11210932f9a7e95d1515ea578f8926'), 'libgirepository-1.0-dev': ('2f85b3f4d8e968712dd819ac250c3f6a423c4b3d46e99c47f22070254b3060ef', '18be22149d72b6266c37de4971e3eb72735447bb4e563ca8aab5612531bd8570'), 'libheadius-options-java': ('83b8b65ee43649246b264825f8fb9c42015fbf4189a4c4ec605cb4fcaac65a5d', '4ea68ae5775cead95fb307fa7cc3bb23cf7b853d92130089b39792ff4c60c9a3'), 'libtree-simple-perl': ('c4cc9d2cbc26baa92da4b514a021ee4f114854eac82513eddb947e828d7672c7', '13f57f42bbe7a3cca551d368cc0bb4818e2568b9b31390b80c322bcd34c5895e'), 'libghc-dlist-dev': ('2deab79bfc23ef2092349cad902d771071b10566a4f5e8eee5babbc456e851e9', '0b50cb7ec5ed157ddce17fd02c375b99d8124001d91d26bb7f00b3e9f6918a2f'), 'libghc-split-dev': ('04b3f3ae982543ea3fb4f64bdc3df9df153fe6c410fc35080e86b4f3a8717585', '20c1f51961e1e6a610c182143fd100d62438af9e5ece69cac5bef21683e428f5'), 'libghc-parallel-dev': ('04b0133ca7fe233a8516b658b8eab573ed46dc1117f497561b52b9f48143e8a2', '599918f1ba4d948e3872af04014bb6a705112d6e579f4717463d93011b34363d')}
LONGS={'libexcel-writer-xlsx-perl': ' Modulen Excel::Writer::XLSX används för att skapa en Excel-fil i\n XLSX-formatet från 2007 och senare. XLSX är Office Open XML-formatet (OOXML)\n som används av Excel 2007 och senare.\n .\n Modulen kan ännu inte skriva till en befintlig Excel-fil i XLSX-format. Den\n använder samma gränssnitt som modulen Spreadsheet::WriteExcel, som skapar\n binära Excel-filer i XLS-format.', 'libghc-th-abstraction-dev': ' Detta paket normaliserar variationer i gränssnittet för att undersöka\n information om datatyper via Template Haskell. Därmed kan paket stödja en\n enda, mer lättanvänd datatyp för information och samtidigt stödja många\n versioner av Template Haskell.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libgirepository-1.0-dev': ' GObject Introspection är ett projekt för att tillhandahålla maskinläsbara\n introspektionsdata för C-bibliotekens API:er. Dessa data kan användas för\n bland annat automatisk kodgenerering för bindningar, API-verifiering och\n dokumentationsgenerering.\n .\n GObject Introspection innehåller verktyg för att generera och hantera\n introspektionsdata.\n .\n Detta paket innehåller headerfiler för C-biblioteket som hanterar\n introspektionsdata.', 'libheadius-options-java': ' headius-options tillhandahåller en enkel mekanism för att definiera\n JVM-konfiguration baserad på egenskaper för ett program eller bibliotek.\n .\n Alternativ definieras via ett litet DSL-liknande gränssnitt som stöder\n konfigurationer baserade på String, Integer, Boolean och Enum. Alternativ\n som inte är booleska stöder en uppsättning tillåtna värden, och alla\n alternativ kan ges ett standardvärde. Dessutom skapas alternativen med en\n Enum-baserad kategori som användaren tillhandahåller och en\n dokumentationssträng. Det gör det möjligt att gruppera egenskaper och\n skriva ut alla alternativ som en giltig, redigerbar .properties-fil.', 'libtree-simple-perl': ' Tree::Simple är en helt objektorienterad implementation av ett enkelt\n n-ärt träd. Det bygger på relationer mellan föräldrar och barn, så varje\n Tree::Simple-objekt har en förälder och en uppsättning barn som i sin tur\n kan ha barn, och så vidare. Ett Tree::Simple-objekts syskon är barnen till\n dess närmaste förälder.\n .\n Det kan användas för att modellera hierarkisk information som ett\n filsystem, ett företags organisationsstruktur, en objektsarvshierarki,\n versionshanterade filer eller ett abstrakt syntaxträd för en parser. Det\n gör inga antaganden om användningen utan tillhandahåller strukturen och\n sätt att komma åt och traversera den.\n .\n Modulen använder undantag och en enkel form av Design by Contract. Alla\n metodargument är obligatoriska om inget annat anges i dokumentationen. Om\n ett obligatoriskt argument saknas kastas vanligtvis ett undantag. Många\n argument måste också ha en viss typ. Exempelvis måste konstruktorns\n $parent-argument vara ett Tree::Simple-objekt eller ett objekt som härletts\n från Tree::Simple, annars kastas ett undantag.', 'libghc-dlist-dev': ' Differenslistor är en listliknande typ som stöder konkatenering i O(1).\n Det är särskilt användbart för effektiv loggning och snygg formatering,\n exempelvis med Writer-monaden, där sammanfogning av listor snabbt blir\n för kostsam.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-split-dev': ' Detta Haskell-bibliotek tillhandahåller många strategier och ett enhetligt\n ramverk av kombinatorer för att dela upp listor utifrån någon form av\n avgränsare.\n .\n Det kan exempelvis dela en lista efter vart N:e element eller vid element\n som uppfyller ett visst villkor.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-parallel-dev': ' Tillhandahåller ett bibliotek för parallell programmering i Haskell.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.'}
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
  (ROOT/'DDTP-nonqt-review-284.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
