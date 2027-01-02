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

TEXT={'libfile-slurp-unicode-perl': ('Perl-modul med Unicode-stöd för paketet File::Slurp', 'Corrected encoding parameters.'), 'libgradle-core-java': ('Kraftfullt byggsystem för JVM – kärnbibliotek', 'Corrected build lifecycle and integration wording.'), 'libjatl-java': ('JATL – Java Anti-Template Language', 'Clarified fluent DSL and snippets.'), 'libtext-wrapper-perl': ('Enkel rutin för radbrytning av text', 'Corrected line wrapping terminology.'), 'python3-ijson': ('Händelsedriven JSON-tolk (Python 3-version)', 'Corrected online versus streaming parsing.'), 'fonts-ebgaramond': ('EB Garamond OpenType-typsnitt', 'Corrected typeface revival and designer name.'), 'liballegro4.4t64': ('Plattformsoberoende bibliotek för spel- och multimediaprogrammering', 'Clarified low-level platform abstraction.'), 'libayatana-ido3-dev': ('Komponenter för Ayatana Indicators – utvecklingsfiler', 'Corrected GTK library grammar.')}
PINNED={'libfile-slurp-unicode-perl': ('fc924d4e91645aa54816d57a00a704361365461c4be04fe8081da5be2da1d9f6', '61233e762acbd367e0b1236ff4dc41fed249967b6c90be97baa6249f2ca495e0'), 'libgradle-core-java': ('21e34b19a6b3e68fcd23d1e314d5eab24737b109455781d8497f652e583c85bc', 'eec162a23e94392c161b15bfb7a6ceadca483e4d9bc2b145f0f4a73fdcc98f97'), 'libjatl-java': ('a0376348eae13d011aba228720872034e337f6896ca2c815d7ae51d60c9b2646', '1755b3d4948fe2c69c9ee1f7ac6434a3b6124f7171a15e11bbed5e03218b74bb'), 'libtext-wrapper-perl': ('e05a46dcafba35feb8cf21643d7759da54ccc5a4038aeae1a3c8a50e2533d408', '12e8cb9657820c63d2a93e93e8fddab8a0b95e0f014da0fa028eb8d7a83c14fe'), 'python3-ijson': ('5e78af78b6beebd28c98da3d39513f6e16d6d1b12d5e6d6046c692e3099a51a6', 'c04c86d2969d68595d92b9fd11b1f759764073c91918b6617d84f56690e69017'), 'fonts-ebgaramond': ('c6a3168d99e0c6779e0e589c6566ccf2cc6bd47fc7721b0d50921c5fc305b7d9', 'e6a6156be53f53aca1869f710ce93d5f490d34bcec982822827eb70ce6e66b77'), 'liballegro4.4t64': ('27e2bb33e7ec532347c42207d54b6ee8c86319b9eb7e4415691cd9ad89a98196', '08691e199862df68e58c5702a9901035978aa8f5fc43a58ba0a817bba999da7f'), 'libayatana-ido3-dev': ('bcf8da96f7a8ab32d952f864e1fe902b54618e1432a32602ffef046a06912fd6', '7edf590c6f66ae4d9ab922f50f6491e3fc9f08e8108be09a44d1635ce0819f46')}
LONGS={'libfile-slurp-unicode-perl': ' Modulen File::Slurp::Unicode omsluter standardpaketet File::Slurp och\n lägger till stöd för teckenkodning (UTF-8 som standard).\n .\n Den exporterar samma funktioner som File::Slurp. De tar samma parametrar\n samt några ytterligare för att hantera kodningen.', 'libgradle-core-java': ' Gradle är ett byggverktyg med fokus på byggautomation och stöd för\n utveckling i flera språk. För att bygga, testa, publicera och distribuera\n programvara på olika plattformar erbjuder Gradle en flexibel modell som\n stöder hela utvecklingscykeln, från att kompilera och paketera kod till\n att publicera webbplatser. Gradle har utformats för att stödja automatiska\n byggen i flera språk och på flera plattformar, däribland Java, Scala,\n Android, C/C++ och Groovy. Det är nära integrerat med utvecklingsverktyg\n och servrar för kontinuerlig integration, däribland Eclipse, IntelliJ\n och Jenkins.\n .\n Detta paket innehåller biblioteket Gradle Core API.', 'libjatl-java': ' JATL är ett mycket lättviktigt och effektivt Java-bibliotek för att\n generera XHTML eller XML med ett litet DSL i kedjbar byggarstil.\n .\n JATL är särskilt användbart för att programmässigt skapa komplicerade\n XML/HTML-kodfragment i Java som kan användas som lambdafunktioner eller\n hjälpfunktioner i jMustache eller Handlebars.java. Det lämpar sig också\n väl för att skapa mycket stora XML-dokument med mycket liten\n minnesanvändning.', 'libtext-wrapper-perl': ' Text::Wrapper tillhandahåller enkel radbrytning av text. Det bryter långa\n rader men ändrar inte mellanrum eller tar bort befintliga radbrytningar.\n För mer avancerad textformatering kan du prova modulen Text::Format.', 'python3-ijson': ' Ijson är en iterativ, händelsedriven JSON-tolk med ett standardgränssnitt\n för Python-iteratorer. Principen liknar en Java SAX-tolk. Användaren kan\n tolka ett dokument löpande utan att lagra hela objektet i minnet.\n .\n Detta paket installerar biblioteket för Python 3.', 'fonts-ebgaramond': ' EB Garamond är ett projekt med öppen källkod för att återskapa Claude\n Garamonts berömda humanistiska typsnitt från mitten av 1500-talet.\n Detta paket innehåller OpenType-typsnitt.', 'liballegro4.4t64': ' Allegro är ett plattformsoberoende bibliotek som främst är avsett för\n programmering av videospel och multimedia. Det hanterar vanliga uppgifter\n på låg nivå, såsom att skapa fönster, ta emot användarinmatning, läsa in\n data, rita bilder och spela upp ljud, och döljer i allmänhet detaljerna\n i den underliggande plattformen.', 'libayatana-ido3-dev': ' Delat bibliotek som tillhandahåller extra GTK-menyalternativ för visning i\n systemet Ayatana Indicators.\n .\n Detta paket innehåller filer som behövs för att bygga GTK+ 3-program med\n stöd för Ayatana Indicators.'}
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
  (ROOT/'DDTP-nonqt-review-279.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
