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

TEXT={'libsfcgal2': ('Bibliotek för ISO 19107:2013 och OGC SFA 1.2 för 3D-operationer', 'Corrected 3D operation terminology.'), 'gnome-shell-pomodoro': ('Övergångspaket för fokustidtagaren', 'Clarified transitional package.'), 'libsql-abstract-classic-perl': ('Modul för att generera SQL från Perl-datastrukturer – klassisk version', 'Corrected SQL abstraction and statement handles.'), 'r-cran-metafor': ('Paket för metaanalys i R', 'Corrected statistical meta-analysis and plot terminology.'), 'r-cran-plotmo': ('Rita modellens residualer, respons och partiella beroendediagram', 'Corrected partial dependence plots.'), 'erofs-utils': ('Verktyg för filsystemet EROFS', 'Corrected read-only filesystem and compression terminology.'), 'r-cran-earth': ('Multivariata adaptiva regressionssplinor', 'Preserved cited paper titles and DOI.'), 'r-cran-emmeans': ('Skattade marginalmedelvärden, även kallade minsta kvadratmedelvärden', 'Corrected estimated marginal means and citation.')}
PINNED={'libsfcgal2': ('9c2e549faf1cbf3f9f769e23e7b7502a6440ab941e267ac6e86a07a8fc12e700', '0786a7317a1776fa297e83f3748d61e5b15eba24f71f2fbb58567767c8fac29b'), 'gnome-shell-pomodoro': ('ccba66aa5a54cb048a54adffc6be928512d70cf7641f0ae810b1de98fc04030f', '6a040c25931704b3548fc11db4ca42f119b437c1847f3dd11650c33db9a82e5e'), 'libsql-abstract-classic-perl': ('525ceaa806e5c30ad52c998ee86125687ba82708d3eae56c5711301e11d02712', 'b0b1e0f9399b0a431d84f88883b1f61a510c6012daf9b6f77237ea5a70a9cfae'), 'r-cran-metafor': ('1ed4286dfe35d98e6454d64391caebb2b22d7fd154606e1fd2806ff9a976b389', '760e3165f350a7688700973a0c6dd0f30ad5a1816892af006b56697bbbd97e2e'), 'r-cran-plotmo': ('be75aaad305511f80f7a5be2ff69e96fd159b16c9c8b5c87cae2df19571416ff', '80fad48c991a705931fb27b9bbd161ecf5d772c0685bc8c6b249f6b1b7795a6f'), 'erofs-utils': ('756a9da4ea23f090c295fd19065590e8586dceccc85dc3b0bef8bd8dbd10b04a', 'd199ba06f9f64c09de4bb5bf467e28a5ab242b082ef2f7f748fe3a5c26a39d6e'), 'r-cran-earth': ('841143d190efff9fba5b99a929bda746e278dd3a3d7dc6c85a1896c7390b420b', '9a57e13e33960c85035a52f1e3f844109639dc781fe1a844b8fe9ca301cad6ef'), 'r-cran-emmeans': ('6775a79f41df012b4639ea32b00a8df2e8fa7770901151225508eb1ab26d8cdd', '2a50a3ff3a4cbd4877092ab0df537069daf7c96e951d79f48de18599a36f1294')}
LONGS={'libsfcgal2': ' SFCGAL är ett C++ omslagsbibliotek runt CGAL med syfte att stödja ISO\n 19107:2013 och OGC Simple Features Access 1.2 för 3D-operationer.\n .\n SFCGAL tillhandahåller standardkompatibla geometriska typer och operationer,\n som kan nås från dess C eller C++-API. PostGIS använder C-API, för att\n exponera vissa SFCGAL-funktioner i rumsliga databaser (jfr PostGIS-manualen).\n .\n Detta paket tillhandahåller det delade biblioteket.', 'gnome-shell-pomodoro': ' Det här är ett övergångspaket som säkert kan tas bort.', 'libsql-abstract-classic-perl': ' SQL::Abstract::Classic är en varsamt ändrad avknoppning av SQL::Abstract v1.81 och\n nästan identisk med den. Denna modul finns för att bevara användarnas\n möjlighet att välja det nya sättet att göra saker i den snabbt utvecklande\n SQL::Abstract i sin egen takt.\n .\n SQL::Abstract och SQL::Abstract::Classic är Perl-moduler som gör det möjligt\n för utvecklare att generera SQL från Perl-datastrukturer, inspirerade av\n DBIx::Abstract. Syftet med dessa moduler är att tillhandahålla abstrakta\n metoder för SQL-generering, vilket gör det möjligt att generera SQL samtidigt\n som man behåller fullständig kontroll över satshandtagen.', 'r-cran-metafor': " En omfattande samling funktioner för att utföra metaanalyser i R. Paketet\n innehåller funktioner för att beräkna olika effektstorlekar eller\n utfallsmått, anpassa modeller med lika, fasta, slumpmässiga och blandade\n effekter till sådana data, utföra moderator- och metaregressionsanalyser\n samt skapa olika slags metaanalytiska diagram, exempelvis skogs-, tratt-,\n radial-, L'Abbe-, Baujat-, bubbeldiagram och GOSH-diagram. För\n metaanalyser av binomial- och persontidsdata tillhandahåller paketet även\n funktioner för specialiserade metoder, däribland Mantel-Haenszel-metoden,\n Petos metod och flera lämpliga generaliserade linjära modeller med blandade\n effekter, såsom logistiska regressionsmodeller och Poissonmodeller med\n blandade effekter. Det kan också anpassa multivariata modeller och\n flernivåmodeller för metaanalys som tar hänsyn till icke-oberoende\n skattningsfel och/eller sanna effekter, exempelvis vid flera behandlingar,\n utfallsmått eller andra former av kluster. Det går även att utföra\n nätverksmetaanalyser och metaanalyser som tar hänsyn till kända\n korrelationsstrukturer, exempelvis fylogenetiskt släktskap. En introduktion\n till paketet finns i Viechtbauer (2010) <doi:10.18637/jss.v036.i03>.", 'r-cran-plotmo': ' Plotta modellytor för ett brett utbud av modeller med hjälp av diagram över partiellt beroende och andra tekniker. Det kan också rita modellens residualer och annan information om modellen.', 'erofs-utils': ' EROFS (Enhanced Read-Only File System) är ett lättviktigt, skrivskyddat\n filsystem med modern utformning, exempelvis sidstora block och inbäddade\n utökade attribut och data. Det är avsett för användning som kräver snabb\n läsåtkomst, exempelvis Android på smarttelefoner och live-cd-skivor.\n .\n Det stöder även komprimering med fast utdatalängd, vilket förbättrar\n lagringstätheten och ger relativt höga kompressionsförhållanden. Det är\n användbart för hög prestanda i inbyggda enheter med begränsat minne.', 'r-cran-earth': ' Bygg regressionsmodeller med hjälp av teknikerna i Friedmans artiklar "Fast\n MARS" och "Multivariate Adaptive Regression Splines"\n <doi:10.1214/aos/1176347963>. (Begreppet "MARS" är varumärkesmärkt och används\n således inte i paketets namn.)', 'r-cran-emmeans': ' Hämta skattade marginalmedelvärden, EMM:er, för många linjära, generaliserade\n linjära och blandade modeller. Beräkna kontraster eller linjära funktioner av\n EMM:er, trender och jämförelser av lutningar. Diagram och andra visningar.\n Medelvärden enligt minsta kvadratmetoden diskuteras, och termen ”skattade marginalmedelvärden”\n föreslås, i Searle, Speed och Milliken (1980), Population marginal means in\n the linear model: An alternative to least squares means, The American\n Statistician 34(4), 216–221 <doi:10.1080/00031305.1980.10483031>.'}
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
  (ROOT/'DDTP-nonqt-review-262.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
