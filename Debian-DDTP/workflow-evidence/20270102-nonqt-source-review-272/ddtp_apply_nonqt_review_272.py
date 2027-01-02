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

TEXT={'libij-java': ('Java-bibliotek för ImageJ', 'Corrected Java library compound.'), 'libobject-realize-later-perl': ('Perl-modul för uppskjuten skapelse av objekt', 'Clarified deferred object data realization.'), 'libstring-rewriteprefix-perl': ('Modul för att skriva om strängar utifrån kända prefix', 'Clarified known prefixes in synopsis.'), 'csound': ('Kraftfull programvara för flexibel ljudsyntes', 'Corrected synthesis comparison and spelling.'), 'libclass-returnvalue-perl': ('Returvärdesobjekt som kan behandlas som booleskt värde, matris eller objekt', 'Corrected return-value synopsis.'), 'libpod-simple-perl': ('Ramverk för att tolka filer i märkspråket Pod', 'Corrected POD parsing synopsis.'), 'r-cran-otel': ('OpenTelemetry-API för R', 'Clarified telemetry and observability wording.'), 'libplexus-container-default-java': ('Plexus-behållare för invertering av kontroll', 'Corrected software stack and container terminology.')}
PINNED={'libij-java': ('d4d8721764ce3ad4e7f584d0cdf90119cf4468bb7cd0f0f8cf370e02c42b8cff', '24db1f33ad6b4e3f57084ecedeacfbe41710f207fd6cb84f2e95b93a96d64a35'), 'libobject-realize-later-perl': ('e4792588179a4032777354a04845753603610b45624688c6d267363e9b599e36', 'e800bb92eb65e10ee5b03d7afddc975710c9cab08857f5e7b0d687734e3982a5'), 'libstring-rewriteprefix-perl': ('4c9449e47d81df3a2fdb910499e42cd90610f320b5efbdca1648aa9497de5dfa', '3ceae38ec835f3c1d8a4238fe19b89f6f95996005e34bf9adcece7103b885273'), 'csound': ('62b612c294632ac10b55f6215a03e31b7e816c800d84a24b0e1f95889656952a', 'f8b7a4fd480f951aca1e3dd6b17e93b8555814ac6fba3a93585e4474208b8c4d'), 'libclass-returnvalue-perl': ('f52a127e6d4a6062bafe15e1c40948bb5a99202d1b6e5fd4db048dca99fdf47e', '1399e8bf14027a9c3404d10517daf00db0bc2aeb0ed78a89c6155c63ffa42bc7'), 'libpod-simple-perl': ('3afd30536c3d5872f2189af66f0afb9180cf9f489997ee77bb079876c389cb8f', '62c3d14131d9a89089403f024325f5be52a917c3111897c890657ca6496597f4'), 'r-cran-otel': ('60cfb75bf8f0cb5aab22ac2c797719e37658b4e928ff9ed15266783dce013651', 'a1e08c5c5f13225101557ec26a9efc712e2f209624abdcc826cec1cb08ea13bb'), 'libplexus-container-default-java': ('706d54a091abdb210e5fee6110ebdf72810ec27b2af0f69106314db5bbced955', '10adfaf4a6137d8644d347014b2988e23ccb069b86016488d530c170892127af')}
LONGS={'libij-java': ' ImageJ är ett program för bildanalys och bearbetning, med fokus på\n mikroskopibilder.\n .\n Detta paket innehåller Java-biblioteket för att använda ImageJ.', 'libobject-realize-later-perl': ' Klassen Object::Realize::Later hjälper till att implementera transparent\n framställning av objektdata på begäran. Detta är besläktat med teknikerna för\n automatisk laddning av data, den mindre kända motsvarigheten till automatisk\n laddning av funktionalitet.\n .\n Framställning på begäran handlar om att förbättra prestandan. Varför lägga\n kostbar tid på att skapa ett objekt när dess data aldrig (eller ännu inte)\n används? I interaktiva program kan uppskjuten framställning påskynda\n uppstarten. Objekten skapas när de används, så arbetet fördelas över tid.', 'libstring-rewriteprefix-perl': ' String::RewritePrefix skriver om alla angivna strängar baserat på en\n användardefinierad uppsättning regler.', 'csound': ' Csound är ett system för ljud- och musiksyntes. Med hjälp av över 450\n signalbehandlingsmoduler kan det modellera praktiskt taget vilken synt\n eller multieffektprocessor som helst. Det kan fungera antingen i realtid\n eller som kompilator.\n .\n Csound för ljudsyntes är vad C är för programmering.', 'libclass-returnvalue-perl': ' Class::ReturnValue är ett ”smart” returvärdesobjekt som gör att kod som\n anropar din rutin kan förvänta sig ett booleskt värde (misslyckades det?)\n eller en lista (vilka är returvärdena?)', 'libpod-simple-perl': ' Pod::Simple är en Perl-modul som tillhandahåller användbara verktyg för att\n analysera text i markeringsspråket POD (Plain Old Documentation), som\n vanligtvis används för att skriva dokumentation för Perl-moduler och skript.', 'r-cran-otel': ' Telemetri med hög kvalitet, bred tillgänglighet och portabilitet möjliggör\n effektiv observerbarhet. OpenTelemetry är en samling verktyg, API:er och\n SDK:er för att instrumentera, generera, samla in och exportera telemetridata\n (mätvärden, loggar och spår) för analys av programvarans prestanda och\n beteende. Detta paket implementerar OpenTelemetry-API:t:\n <https://opentelemetry.io/docs/specs/otel/>.\n Använd paketet som beroende om du vill instrumentera ditt R-paket för\n OpenTelemetry.', 'libplexus-container-default-java': ' Plexus-projektet ger en komplett programvarustack för att skapa och genomföra\n programvaruprojekt. Med Plexus-behållaren som utgångspunkt kan applikationerna\n använda komponentorienterad programmering för att bygga modulära,\n återanvändbara komponenter som enkelt kan monteras och återanvändas.\n .\n Paketet innehåller modulen plexus-container-default.'}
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
  (ROOT/'DDTP-nonqt-review-272.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
