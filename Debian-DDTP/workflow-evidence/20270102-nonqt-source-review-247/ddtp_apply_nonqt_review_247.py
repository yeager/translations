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

TEXT={'python3-erfa': ('Python-bindningar för ERFA-rutiner', 'Corrected NumPy and array terminology.'), 'r-cran-tidyr': ('Ordna röriga data', 'Clarified reshaping and rectangular data frames.'), 'fonts-lobstertwo': ('Uppdaterad och förbättrad teckensnittsfamilj för Lobster', 'Clarified font weights and upright styles.'), 'libscope-guard-perl': ('Lexikalt avgränsad resurshantering', 'Clarified scope-based cleanup.'), 'stress': ('Verktyg för att belasta och stresstesta ett datorsystem', 'Preserved distinction from benchmarks.'), 'hugo': ('Snabb och flexibel statisk webbplatsgenerator skriven i Go', 'Preserved Hugo rendering and documentation details.'), 'qhull-bin': ('Beräkna konvexa höljen och relaterade strukturer (verktyg)', 'Corrected geometric terminology and furthest-site structures.'), 'texmaker': ('Plattformsoberoende LaTeX-redigerare', 'Clarified LaTeX editor features.')}
PINNED={'python3-erfa': ('3a79a10ae44f8c40e67b3d24c145a465438bd77a39265018cb91a314785a361f', '2c8069703b55c13855145bbdad0351b0eed8ad395d3284711ce655b100a5c995'), 'r-cran-tidyr': ('c7b5330fe3bf1bb647f42efe4ee8864548ed2c6e18b5a9748ae0e5b10ca95184', '7c5e1cbc01acb61d44348b5bdd17f65b2815fc3d6c11db7f9b60c585dc3948d0'), 'fonts-lobstertwo': ('d18d4e3d7b3986c09eb3ea8b11848e0ca54c9df0148aa0b1ddc90374f0d7cf89', '277ef3f4e8955ac5b7cf6cd7b2c1967ae96821d506c5b4d082ebecfc49570549'), 'libscope-guard-perl': ('2d28ec6944de80c071668ca974440b6f81a4a004a69fbb0e9d57000624916619', 'f6aab3ffe3126ff02cacd10164e9f362b071b506415d6d0f40fce8b2d1098189'), 'stress': ('e76f8e343fa2d973f871f55817f341f41c58f49a2b3128f7facc76b16904f276', '4804125dcc662f1d877ef63ffc83157c1f04738c172f475ab4fb5a3573d76f31'), 'hugo': ('99110d658a62da20894e78c06a87318ebde2ab25caa62176da6f765041e41902', '1f75ed61b6e165937fd3078b7e126f6435562a19cd1a1bd893b421065e34df3a'), 'qhull-bin': ('08bd5d7b3e288d9aad00eb8a4f96debde8bd2c19e0e2ed87d1283aacd27dbf9d', '4f2524c265fa751eb0a86f9ebab628081a13ff86340132c1e318c6173971c840'), 'texmaker': ('af66b40ca8dbb9560e3decf294038dbf04f77be57784b16e769b24c1f7db2e6f', 'ffae8db8a83cb0f07045efdfb79daba25d0bfb083dacbf44c8f89690c7744dd6')}
LONGS={'python3-erfa': ' PyERFA tillhandahåller Python-bindningar för ERFA-biblioteket (Essential\n Routines for Fundamental Astronomy), ett C-bibliotek som innehåller viktiga\n algoritmer för astronomi, baserat på SOFA-biblioteket som publicerats av\n Internationella astronomiska unionen (IAU). Alla C-rutiner är inlindade som\n NumPy-universalfunktioner, så att de kan anropas med skalära eller\n matrisindata.', 'r-cran-tidyr': ' Verktyg som hjälper till att skapa strukturerade data, där varje kolumn är en\n variabel, varje rad en observation och varje cell innehåller ett enda värde.\n tidyr innehåller verktyg för att ändra en datauppsättnings form, pivotering\n och hierarki genom nästling och avnästling, för att omvandla djupt nästlade listor\n till rektangulära dataramar (rectangling), och extrahera värden ur\n strängkolumner. Det innehåller även verktyg för att arbeta med saknade värden,\n både implicita och explicita.', 'fonts-lobstertwo': ' Lobster Two är den uppdaterade och förbättrade familjeversionen av The Lobster\n Font, med en ny lättare viktvariant och två nya upprätta varianter.\n .\n Original Lobster är nu LobsterTwo Bold Italic.', 'libscope-guard-perl': ' Scope::Guard är en Perl-modul som erbjuder ett bekvämt sätt att utföra\n rensning eller andra former av resurshantering när ett lexikalt räckviddsområde avslutas. Det är\n särskilt användbart när man hanterar undantag.\n .\n För mer information, se: <URL:http://www.drdobbs.com/cpp/184403758>', 'stress': ' "stress" är ett verktyg som belastar ett POSIX-kompatibelt operativsystem med\n en konfigurerbar CPU-, minnes-, I/O- eller diskbelastning och rapporterar\n alla fel som det upptäcker.\n .\n "stress" är inte ett riktmärke. Det är ett verktyg som används av\n systemadministratörer för att utvärdera hur väl deras system kan skalas, av\n kärnprogrammerare för att utvärdera upplevda prestandaegenskaper och av\n systemprogrammerare för att avslöja de typer av buggar som endast eller oftare\n uppträder när systemet är under tung belastning.', 'hugo': ' Hugo är en statisk webbplatsgenerator skriven i Go. Den är optimerad för\n hastighet, användarvänlighet och konfigurerbarhet. Hugo tar en katalog med\n innehåll och mallar och renderar dem till en fullständig HTML-webbplats.\n .\n Hugo använder Markdown-filer med metadata i filernas inledande avsnitt. Du kan köra Hugo\n från valfri katalog. Det här fungerar bra för delade värdar och andra system\n där du inte har ett privilegierat konto.\n .\n Hugo renderar en typisk webbplats av måttlig storlek på en bråkdel av en\n sekund. En bra tumregel är att varje del av innehållet renderas på cirka 1\n millisekund.\n .\n Hugo är avsett att fungera bra för alla typer av webbplatser, inklusive\n bloggar, tumbleloggar och dokument.\n .\n Fullständig dokumentation finns tillgänglig på https://gohugo.io/', 'qhull-bin': ' Qhull beräknar konvexa höljen, Delaunay-trianguleringar,\n halvrumsintersektioner om en punkt, Voronoi-diagram, Delaunay-trianguleringar\n och Voronoi-diagram för den mest avlägsna punkten. Det körs\n i 2-d, 3-d, 4-d och högre dimensioner.\n .\n Detta paket innehåller den körbara filen qhull som ger ett rörgränssnitt till\n vissa av bibliotekets funktioner. Det innehåller också rbox, ett användbart\n verktyg för att generera indata för Qhull. Det genererar hyperkuber,\n diamanter, koner, cirklar, simpliser, spiraler, gitter och slumpmässiga\n punkter.\n .\n Qhull producerar grafisk utdata för Geomview. Detta underlättar förståelsen av\n utdata (http://www.geomview.org).', 'texmaker': ' Texmaker är en överskådlig, mycket konfigurerbar LaTeX-editor med bra stöd för\n snabbtangenter och omfattande LaTeX-dokumentation. Texmaker integrerar många\n verktyg som behövs för att utveckla dokument med LaTeX, i en enda applikation.\n Den har några trevliga funktioner såsom syntaxmarkering, infogning av 370\n matematiska symboler med bara ett klick och "strukturvy" av dokumentet för\n enklare navigering.'}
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
  (ROOT/'DDTP-nonqt-review-247.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
