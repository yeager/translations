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

TEXT={'r-cran-rann': ('Snabb sökning efter närmaste grannar med L2-mått (ANN-biblioteket)', 'Corrected nearest-neighbour and metric terminology.'), 'erlang-p1-yaml': ('Erlang-omslag för C-biblioteket libyaml', 'Clarified Erlang wrapper and split project.'), 'libpanel-1-1': ('Panelbibliotek för IDE-program med GTK', 'Corrected panel widgets and GNOME targeting.'), 'r-cran-multicool': ('Permutationer av multiset i Cool-Lex-ordning för GNU R', 'Clarified multiset permutation and partition terminology.'), 'r-cran-dynlm': ('Dynamisk linjär regression', 'Clarified dynamic models and time series.'), 'r-cran-spacetime': ('Klasser och metoder för spatiotemporala data', 'Corrected spatiotemporal selection and subsetting.'), 'libxalan2-java': ('XSLT-processor (XSL Transformations) för Java', 'Corrected Xalan and XSLT names.'), 'r-cran-gdtools': ('Verktyg för teckensnittsmått och teckensnittshantering för R-grafik', 'Corrected font metrics and embedded font resources.')}
PINNED={'r-cran-rann': ('7949cffd644b18ced85106d7b4b7547ff5131c1da105b9ed57891a3863530b15', '2e72237e685c4b42f8deb2aa1a28acdc19bcdd48bca89893beb27d906fb5f77e'), 'erlang-p1-yaml': ('c6b535737943a75f433c4e30e7973a28786e7f0ab9af33c2047c7a92a9d18193', 'bf1293c6d9dc8609e9ab64a49045855fc2eb0e6208fd86863ba184f23184c233'), 'libpanel-1-1': ('19fa92501785cb497c77799debf112bbb0b5acda4ac613dcea08547137fa6249', 'c7490e51a068ce988e5533db28743294b1b827c54852c2354972c24f12b64516'), 'r-cran-multicool': ('3e6a4d673b598e46aa2d048ee41323fc87895a6ab6f195fa51c855d47d3afed2', '0a2eb0c30a46c546b8ae73e2a4b33566bc58dd756d6e60c85fd896e1d7181269'), 'r-cran-dynlm': ('dbcc01ae92643ece11e51b4b3f6409852f4c3d93e7e2f295b756742649e3a860', '906066b01448fbf1d927ccd85abdaf388327f480a10068117e326d2193d72976'), 'r-cran-spacetime': ('e0f41738ab57b32197ea3a7e6978f88c0fb2606f92dffd5764453576071ab0ca', '9d8bb334b98506f0924e6b3e74fffb3158f8d76b6437b24c99f536a1fc263d81'), 'libxalan2-java': ('0b854e746b9da2b2024e535198015a0d626e3de267c425c75a6903b038d1eb3d', 'fcbea0d2129800b4e3808a975f18859342317ceb4f23f2804c751a32100f4572'), 'r-cran-gdtools': ('4a9f3cc928497bcf45d8e8a687bb45133f4dc011bbb28096c2bb8852bcd70d23', '6e92e83f091af0b6a9cdcd47cbe8427e5517b84fea9ace4a69d8b98ae8b8b68c')}
LONGS={'r-cran-rann': " Hittar k närmaste grannar för varje punkt i en given datauppsättning på tiden O(N log N) med hjälp av Aryas och Mounts ANN-bibliotek (v1.1.3). Det finns stöd\n för ungefärliga såväl som exakta sökningar, sökningar med fasta radier och\n 'bd' samt 'kd' träd. Avståndet beräknas med hjälp av L2-måttet (euklidiskt avstånd).\n Se paketet 'RANN.L1' för samma funktionalitet med hjälp av L1-måttet (Manhattan- eller taxicab-avstånd).", 'erlang-p1-yaml': ' Biblioteket skrevs för ejabberd som fortfarande använder det. Det bröts ut\n till ett eget projekt för att följa Erlang/OTP:s riktlinjer.', 'libpanel-1-1': ' libpanel är en samling GTK-komponenter för IDE-liknande program som riktar sig mot\n GNOME med GTK 4 och libadwaita.', 'r-cran-multicool': ' En uppsättning verktyg för att permutera multiset utan loopar eller\n hashtabeller och för att generera heltalspartitioner. Permutationsfunktionerna\n baseras på C-kod från Aaron Williams. Cool-lex-ordningen liknar\n kolexikografisk ordning. Algoritmen beskrivs i Williams, A. Loopless\n Generation of Multiset Permutations by Prefix Shifts. SODA 2009, Symposium on\n Discrete Algorithms, New York, USA. Permutationskoden distribueras utan\n begränsningar. Koden för stabil och effektiv beräkning av\n multinomialkoefficienter kommer från Dave Barber. Koden kan laddas ned från\n <http://tamivox.org/dave/multinomial/index.html> och distribueras utan\n villkor. Paketet genererar också heltalspartitioner av ett positivt heltal n som inte är noll. C++-koden för detta är baserad på Python-kod från Jerome Kelleher\n som finns här <http://jeromekelleher.net/category/combinatorics.html>.\n C++-koden och Python-koden distribueras utan villkor.', 'r-cran-dynlm': ' Dynamiska linjära modeller och regression av tidsserier.', 'r-cran-spacetime': ' Klasser och metoder för spatiotemporala data, inklusive regelbundna gitter i\n rum och tid, glesa gitter, oregelbundna data och banor; användbara funktioner för\n plottning av data som kartsekvenser (lattice eller animation) eller flera\n tidsserier; metoder för rumsligt och tidsmässigt urval och delmängdsurval, samt\n för rumslig, tidsmässig eller spatiotemporal matchning och aggregering, hämta\n koordinater, skriva ut, sammanfatta, etc.', 'libxalan2-java': ' Xalan-Java är en XSLT-processor för att omvandla XML-dokument till HTML,\n text eller andra XML-dokumenttyper. Den implementerar W3C:s rekommendationer\n för XSL Transformations (XSLT) och XML Path Language (XPath). Den kan användas\n från kommandoraden, i en applet eller en servlet, eller som en modul i andra\n program.', 'r-cran-gdtools': ' Beräkna textmått (bredd, uppstignings- och nedstigningsmått) från teckensnittsfiler med\n "FreeType", oberoende av den aktiva grafiska enheten. Uppslagning av teckensnitt\n delegeras till "systemfonts". Ytterligare verktyg låter användare registrera\n "Google Fonts" eller medföljande "Liberation"-teckensnitt, kontrollera\n tillgången till teckensnitt och montera "htmlDependency"-objekt så att\n teckensnitt är korrekt inbäddade i "Shiny"-program, "R Markdown"-dokument, och\n "htmlwidgets" utdata som "ggiraph".'}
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
  (ROOT/'DDTP-nonqt-review-263.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
