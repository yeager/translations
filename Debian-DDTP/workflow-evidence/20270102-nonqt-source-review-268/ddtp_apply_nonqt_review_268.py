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

TEXT={'ruby-mail': ('Ruby-bibliotek för att skapa, tolka och skicka e-post', 'Corrected Ruby library wording.'), 'libsql-translator-perl': ('Bibliotek för SQL-översättning', 'Clarified schema conversion and serialization.'), 'libgccjit16': ('GCC-kompilering i just-in-time – delat bibliotek', 'Corrected embedded shared library wording.'), 'pdfchain': ('Grafiskt gränssnitt (GUI) för PDF Tool Kit', 'Clarified PDF operations and GUI.'), 'libmarc-file-mij-perl': ('Läs radavgränsade MARC-in-JSON-filer', 'Clarified newline-delimited MARC records.'), 'libcpan-meta-check-perl': ('Kontrollera krav i ett CPAN::Meta-objekt', 'Corrected requirements synopsis.'), 'libparse-pmfile-perl': ('Modul för att tolka .pm-filer som PAUSE gör', 'Clarified PAUSE code provenance and scope.'), 'libjetbrains-annotations-java': ('Annoteringar för stöd vid kodinspektion och dokumentation', 'Corrected annotation terminology.')}
PINNED={'ruby-mail': ('7d9737aa376f3cacdda7fe64d722589be17ae1dda41b2130d3f5b98b9ae9b5db', '482eca3da7abbfafb292e4d7fa271e2ba22a856756f0aa00018cf6942401bdaf'), 'libsql-translator-perl': ('215a121813ad52abeb64b2f60dba8ad8e95d83d9360980d36718f02ef90a2b01', '46ab531fcab30f00cff75c698a203a43b1ee2d5b42269c76110bd91e51a03346'), 'libgccjit16': ('b627dcc511284c1117b96ca6df780e9630e372d21fa5b521529d273f7d6211ba', '419cfc7bac4dc06b3f01e1c7d1abf66ce6c644b5643c8e7712a37b11f9746e1f'), 'pdfchain': ('063260761e221dcb3b546cc1aedf90f06a96f2542e994e8d6520506814d1d91a', 'a5930db59d81afad9638d8c4100d2c4d13c958350982d61e1edf347f8664fb9c'), 'libmarc-file-mij-perl': ('073e83f0e0211e7281eae1f59dcac00f860ee3ce2030b4ed6adcdc46a9638cd9', '75555f1862eb636cb74aa7d60f0176366b0b4efe0a1721e48091cbde191f7ddf'), 'libcpan-meta-check-perl': ('e094613dcff75171d59000be2fb08f7dc4d57231db8189b33ee04450cbba8801', 'c9fb9983c6db26373f2b95d54ca62b0d59706f34439880fce5da71cb808abe7c'), 'libparse-pmfile-perl': ('0485c8ac9b5af94ea39b9928569424044cf2b8c2cb2f0aece2e0081a28735ed7', '12ad343a89fea98e6dd8eaca9a72aa808c1ee70320073b1b8366dbd577a27a54'), 'libjetbrains-annotations-java': ('cacf5df38fcf84944841c3c53b693093b6e8f1a2baed7a9475bfaf36253d3dee', '446fe94d5b4b6495987fcb2a555aec3bf22b13dda2ecbb5ac17e96fd533f3bc3')}
LONGS={'ruby-mail': ' Syftet med detta bibliotek är att ge en enda åtkomstpunkt för alla\n e-postfunktioner, inklusive att skicka och ta emot e-post. Alla\n nätverksåtgärder utförs via proxymetoder till Net::SMTP, Net::POP3\n med flera.\n .\n Med erfarenheterna från TMail som grund har det utformats som en ren\n Ruby-implementation som gör det enkelt att skapa, skicka och tolka\n e-postmeddelanden.\n .\n Slutligen har Mail utformats med ett mycket enkelt objektorienterat system\n som ger tillgång till de e-postmeddelanden du tolkar. Om du vet vad du gör\n kan du ändra varje liten del av din e-post direkt.', 'libsql-translator-perl': ' SQL::Translator (även känt som SQL Fairy) är en samling Perl-moduler för att\n manipulera strukturerade datadefinitioner (främst databasscheman). Det kan\n bland annat konvertera mellan olika SQL-datadefinitionsdialekter (DDL),\n visualisera scheman (pseudo-ER-diagram skapade med GD eller GraphViz),\n konvertera filer utanför RDBMS till SQL-scheman (xSV-textfiler,\n Excel-kalkylblad), serialisera tolkade scheman (via Storable, YAML och XML),\n skapa dokumentation med mera.', 'libgccjit16': ' libgccjit tillhandahåller ett inbäddningsbart delat bibliotek med ett API\n för att lägga till kompilering till befintliga program med hjälp av GCC.', 'pdfchain': ' Paketet innehåller funktioner för att enkelt hantera PDF-filer. Det kan\n slå ihop och dela upp filer, lägga till bakgrunder eller stämplar och\n bifoga bilagor. Det finns också verktyg för mer avancerade behov.\n .\n Det grafiska gränssnittet (GUI) är skrivet i GTKmm, ett C++-bibliotek för GTK+.', 'libmarc-file-mij-perl': ' MARC::File::MiJ är en underklass till MARC::File för att läsa MARC-poster\n kodade som radavgränsad marc-in-json, vilket stöds av\n pymarc/ruby-marc/marc4j.', 'libcpan-meta-check-perl': ' CPAN::Meta::Check verifierar om de krav som beskrivs i ett CPAN::Meta-objekt\n är uppfyllda.', 'libparse-pmfile-perl': ' Merparten av koden i denna modul är hämtad nästan ordagrant från\n PAUSE-koden från april 2013. Därför bör kärnan i Parse::PMFile vara\n ganska stabil.\n .\n Parse::PMFile tillhandahåller avsiktligt inga funktioner för att extrahera\n en distribution eller tolka metafiler.', 'libjetbrains-annotations-java': ' JetBrains Annotations är en uppsättning annoteringar som används som stöd\n för kodinspektion och koddokumentation. Den ingår i IntelliJ IDEA Community\n Edition och kan bland annat användas för att annotera String-fält, lokala\n variabler, metodparametrar och metoder som returnerar String-värden.'}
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
  (ROOT/'DDTP-nonqt-review-268.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
