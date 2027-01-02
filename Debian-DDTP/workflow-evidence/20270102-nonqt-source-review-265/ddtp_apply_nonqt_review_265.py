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

TEXT={'node-busboy': ('Node.js-modul för tolkning av inkommande HTML-formulärdata', 'Corrected Node.js and form parsing terminology.'), 'r-cran-ca': ('Korrespondensanalys – enkel, multipel och gemensam', 'Clarified correspondence analysis.'), 'r-cran-matchit': ('Icke-parametrisk förbehandling för parametrisk kausal inferens', 'Corrected matching and propensity score terminology.'), 'r-cran-contfrac': ('Kedjebråk', 'Clarified continued fractions.'), 'r-cran-posterior': ('Verktyg för att arbeta med posteriorfördelningar', 'Corrected Bayesian posterior and draws terminology.'), 'r-cran-phangorn': ('GNU R-paket för fylogenetisk analys', 'Corrected phylogenetic terminology.'), 'r-cran-stanheaders': ('Headerfiler för C++ i Stan', 'Corrected Stan headers and inference terminology.'), 'libsub-exporter-formethods-perl': ('Tillägg till Sub::Exporter för hantering av metoder', 'Clarified method wrapping and stack traces.')}
PINNED={'node-busboy': ('16ef9bcffe1ab174c85963cc04a63c1439ab9e0056d65e2945a7c3ae10c7d5a1', '48796f55d2fc46f4a418fb51cf0a71ca6a6365e9ff775793324847852686eeb7'), 'r-cran-ca': ('02791dfd4696781b4b12dd45956170b457e7d4361c3b0fa29d2203979cd4cc5e', 'ec437c4091a32b86a77b0fef420085ad23e8d64550e07aeeb8908c7ddf1a22e4'), 'r-cran-matchit': ('82501ee3cc49539dd6a16a67dde96f8bd6ff6c3dd58e3dc84ac135d755f88fad', 'c2c757981a1c561bd832be045ed35d61677fd11080e0193e50d6da4f340b04e0'), 'r-cran-contfrac': ('480d22d2dd7423fb97b10a3824c9297de4616e9a3e5e4c1063d4d7ac0947b329', 'd441931594ede0d5c218b9be69ddd860e32954220f74b52275adf208cd1b4c69'), 'r-cran-posterior': ('62986125e6d7831095ee7270692babf1c971c31fcc9c765c7c275a1699a79fc2', 'f3066a338c6bfa22c634c4f876764faf4b39b810b6282598ca6a812ca42a8293'), 'r-cran-phangorn': ('93a116504f35c2ab04ba6301c820f8e2037571e3ee24c210156774478285d3f0', 'dd52036688622983283fc4b40cdbd2fad12c38cc4e3f2a0eb65c581ad3504ca9'), 'r-cran-stanheaders': ('60e9c9c3d6c2291f2cff0c487fb0ae8bdb8e20e061dbbcb5ceac3316c12d53c9', '95805b68a6fd14b96954ca47de74036cd6be28a753dea708f307379a8d6d64b0'), 'libsub-exporter-formethods-perl': ('b67ff7eb5d2fc69aa52182baeb883dc8f94eff17be256bc5e734bf7639cb3113', '23e28f9c46b8707e92d1c604a407b73a920d01ac2c1acc1baee6ae50fec664e0')}
LONGS={'node-busboy': ' busboy är en flitigt använd och lättanvänd HTML-formulärtolk. Den kan\n tolka formulärdata, inklusive uppladdade filer.\n .\n Node.js är en händelsebaserad serversides JavaScript-motor.', 'r-cran-ca': ' Beräkning och visualisering av enkel, multipel och gemensam\n korrespondensanalys.', 'r-cran-matchit': " Väljer matchade urval av de ursprungliga behandlade grupperna och\n kontrollgrupperna med liknande kovariatdistributioner – kan användas för att\n matcha exakt på kovariater, för att matcha på benägenhetspoäng, eller utföra en\n mängd andra matchningsförfaranden. Paketet implementerar också en rad\n rekommendationer som erbjuds i Ho, Imai, King och Stuart (2007)\n <DOI:10.1093/pan/mpl013>. (Paketet 'gurobi', som inte finns på CRAN, är\n valfritt och levereras med en installation av Gurobi Optimizer, tillgänglig på\n <https://www.gurobi.com>.)", 'r-cran-contfrac': ' Olika verktyg för att utvärdera fortsatta bråk.', 'r-cran-posterior': ' Ger användbara verktyg för både användare och utvecklare av programvara\n för Bayesiansk modellering, med fokus på att manipulera, sammanfatta och\n diagnostisera utdata från Bayesianska modeller. Paketets främsta mål är att\n a) effektivt konvertera dragningar (stickprov) från posterior- eller\n priorfördelningar mellan många användbara format, b) tillhandahålla enhetliga\n metoder för vanliga operationer på dragningar, exempelvis att välja ut,\n sammanfoga eller ändra dem, c) ge olika sammanfattningar av dragningar i\n användbara format och d) tillhandahålla lättviktiga implementationer av\n moderna diagnostikmetoder för posteriorinferens. Referenser: Vehtari et al.\n (2021) <doi:10.1214/20-BA1221>.', 'r-cran-phangorn': ' phangorn är ett verktyg för att rekonstruera fylogenier med hjälp av\n distansbaserade metoder, maximal parsimonitet eller maximum likelihood\n samt för att utföra Hadamard-konjugering. Det erbjuder också funktioner\n för att jämföra träd, fylogenetiska modeller eller uppdelningar, simulera\n teckendata och utföra kongruensanalys.', 'r-cran-stanheaders': ' C++-headerfilerna för projektet Stan tillhandahålls av detta paket, men det\n innehåller lite R-kod eller dokumentation. Huvudreferensen är vinjetten. Det\n finns ett delat bibliotek som innehåller delar av biblioteket CVODES, men dess\n funktionalitet är inte åtkomlig från R. StanHeaders är främst användbart för\n utvecklare som vill använda direktivet LinkingTo i paketets DESCRIPTION-fil\n för att bygga vidare på Stan-biblioteket utan onödiga beroenden. Projektet\n Stan utvecklar ett probabilistiskt programmeringsspråk som implementerar\n fullständig eller approximativ Bayesiansk statistisk inferens med\n Monte Carlo med Markovkedjor eller variationella metoder och implementerar\n skattning med maximum likelihood, med valfri straffterm, genom optimering.\n Stan-biblioteket innehåller ett avancerat system för automatisk\n differentiering, mallbaserade funktioner för statistik och linjär algebra som\n kan hantera automatiskt differentierbara skalartyper, samt double, int med\n mera, och en tolk för Stan-språket. Paketet rstan tillhandahåller R-funktioner\n riktade till användare för att tolka, kompilera, testa, skatta och analysera\n Stan-modeller.', 'libsub-exporter-formethods-perl': ' Sub::Exporter::ForMethods är en Perl-modul som gör det möjligt att enkelt\n importera metoder till ditt namnområde. Den omsluter också metodanrop till en\n transformationsrutin, som infogar en namngiven ram i stackspårningar för att\n underlätta felsökning.'}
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
  (ROOT/'DDTP-nonqt-review-265.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
