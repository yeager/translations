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

TEXT={'incus': ('Hanterare för containrar och virtuella maskiner – demon', 'Clarified application containers and metapackage support.'), 'python3-thrift': ('Python 3-bibliotek för Thrift', 'Clarified framework and language bindings.'), 'r-cran-broom': ('Konvertera statistiska objekt till strukturerade tibbles', 'Preserved R function names and model summaries.'), 'aspell-it': ('Italiensk ordbok för GNU Aspell', 'Aligned Swedish dictionary description.'), 'libdbix-class-perl': ('Utbyggbar och flexibel mappare mellan objekt och relationer', 'Corrected relational mapper, result sets and thread safety language.'), 'libio-prompter-perl': ('Perl-modul för att läsa och bearbeta inmatning', 'Clarified removal of trailing newline.'), 'r-cran-rbibutils': ('Läs BibTeX-filer och konvertera mellan bibliografiformat', 'Preserved bibliography formats and upstream link.'), 'python3-grpcio': ('GRPC-system för Python 3', 'Corrected RPC terminology and bindings.')}
PINNED={'incus': ('6c76f6a7742118dcf6eae65859438b2076f61a86c0d297a7cf135ca284bd7d17', '8e971b97e0e4cc0c35bc9023ebef65bc89c5fa8ece5b8d3b8d031df3c4c1d4fe'), 'python3-thrift': ('ce71fcac0da7bc6a3b432f593a97fc2c6d8dea14f3fe4572ebea63d6cbdbafe8', '49186e9f545b9324a4b10df6c0ad537da10d5d71dab2c243239c50cae78cb158'), 'r-cran-broom': ('652dfb4f840e917f45594639bb9ea104bc5c585ac986f12c177ddcda689eb9e6', '8adfa472383c0dda4ea4a783a33da0efc6596ef463f2a87bc1e25817557de5ae'), 'aspell-it': ('670bd150917989863a1a50ad1e255702376c3c3a0ecd1483a504e237ede655d8', '12a05d4afdcaf157ee17127ac64b72e00b8670dc874e4bc1f8a4035886038fd8'), 'libdbix-class-perl': ('41885d481c7d4006c3cd87d3ee9f8231bda82f666e2f947f953a75fd032b2ca8', 'da3098c45b77e8aa8ac70c00e3536386569571d83af92d2f96b30b45a8a17aea'), 'libio-prompter-perl': ('eaf3c050b5556a89870c40e09a912f6e1369b5fc8aff5ca2632888a04b712ddf', '1539361f6a738998290b0b51054e4fc9eb0809938178c29cb3e4d70cd812a26a'), 'r-cran-rbibutils': ('450f79755d02c4bba504d9ea69ec875416036101ba309b08472952f17047dff1', '4df99c548848d71e32bdf56e76224c6ee7834d47d91c67383240959eb38188ca'), 'python3-grpcio': ('3eb65de0d91ccc27a45d1b3e2b3d93dde861bd9913fbcbfa57193f5122961eba', 'b4446c90382c7c5b1a186a59122de0072f2a4e5400884b47e6d2088e169f49d3')}
LONGS={'incus': ' Incus är en modern hanterare för systemcontainrar, programcontainrar och\n virtuella maskiner. Den tillhandahåller en molnliknande miljö, skapar\n instanser från färdiga avbilder eller valfritt Docker- eller OCI-register och\n erbjuder många funktioner, bland annat sömlös klustring av servrar.\n .\n Däri stöds flera lokala eller fjärrbaserade lagringsalternativ och\n traditionell eller helt distribuerad nätverkshantering. Det erbjuder de flesta\n vanliga molnfunktioner, inklusive ett fullständigt REST-API och integration\n med vanliga verktyg som Ansible, Terraform/OpenTofu, Packer och Kubernetes\n Cluster API.\n .\n Detta metapaket kommer att installera allt som behövs för att köra\n systemcontainrar, programcontainrar (Docker/OCI) och virtuella maskiner. Endast\n amd64, arm64, ppc64el och s390x stöds som VM-värdarkitekturer.', 'python3-thrift': ' Thrift är ett mjukvaruframverk för utveckling av tillförlitlig och\n snabb kommunikation och dataserialisering. Det kombinerar en\n programvarustack med kodgenerering för att bygga tjänster som fungerar sömlöst\n mellan flera olika utvecklingsspråk.\n .\n Detta paket innehåller Python 3-bindningar för Thrift.', 'r-cran-broom': ' Sammanfattar nyckelinformation om statistiska objekt i strukturerade tibbles. Detta gör det enkelt att rapportera resultat, skapa diagram och arbeta konsekvent\n med många modeller samtidigt. Broom tillhandahåller tre funktioner som var och en\n ger olika typer av information om en modell. tidy() sammanfattar information\n om modellkomponenter, som regressionskoefficienter. glance() rapporterar\n information om en hel modell, som mått på anpassningsgodhet såsom AIC och BIC.\n augment() lägger till information om enskilda observationer i en\n datauppsättning, som anpassade värden eller inflytandemått.', 'aspell-it': ' Det här paket innehåller alla filer som krävs för att lägga till stöd för\n italienska i GNU Aspells stavningskontroll.', 'libdbix-class-perl': ' DBIx::Class är en mappare mellan SQL och objekt med ett objekt-API inspirerat av\n Class::DBI (och ett kompatibilitetslager som språngbräda för portning) och ett\n resultatuppsättnings-API som möjliggör abstrakt inkapsling av\n databasoperationer. Syftet är att göra representation av frågor i din kod så\n perl-liknande som möjligt, samtidigt som du fortfarande har tillgång till så\n många av databasens funktioner som möjligt, inklusive hämtning av relaterade\n poster från flera tabeller i en enda fråga, stöd för JOIN, LEFT JOIN, COUNT,\n DISTINCT, GROUP BY och HAVING.\n .\n DBIx::Class kan hantera primära och främmande nycklar med flera kolumner,\n komplexa frågor och databasnivå-sidindelning, och gör sitt bästa för att\n endast fråga databasen för att returnera något du direkt har begärt. Om en\n resultatuppsättning används som en iterator hämtar den endast rader från\n satsobjektet enligt begäran för att minimera minnesanvändningen. Den har\n stöd för automatisk inkrementering för SQLite, MySQL, PostgreSQL, Oracle, SQL\n Server och DB2 och är känd för att användas i produktion på åtminstone de fyra\n första, och är säker vid processklyvning och trådning som standard (även om din DBD kanske inte är\n det).', 'libio-prompter-perl': ' IO::Prompter exporterar en enda subrutin, prompt, som skriver ut en prompt\n (men endast om programmets valda in- och utdataströmmar är anslutna till en\n terminal), läser sedan in viss indata, tar bort avslutande radbrytning från den och slutligen returnerar\n ett objekt som representerar den texten.', 'r-cran-rbibutils': ' Läs och skriv BibTeX-filer. Konvertera mellan bibliografiformat, inklusive\n BibTeX, Biblatex, PubMed, Endnote och Bibentry. Innehåller en portning av\n verktygen bibutils av Chris Putnam\n <https://sourceforge.net/projects/bibutils/>. Stöder alla bibliografiformat\n och teckenkodningar som implementeras i bibutils.', 'python3-grpcio': ' Ett modernt ramverk för fjärrproceduranrop med öppen källkod (RPC) som kan köras var\n som helst. Det gör det möjligt för klient- och serverapplikationer att\n kommunicera på ett transparent sätt och gör det lättare att bygga upp anslutna\n system.\n .\n Paketet innehåller Python 3-bindningarna.'}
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
  (ROOT/'DDTP-nonqt-review-239.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
