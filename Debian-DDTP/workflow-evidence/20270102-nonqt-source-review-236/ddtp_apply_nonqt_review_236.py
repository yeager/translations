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

TEXT={'r-cran-rcpparmadillo': ('GNU R-paket för Armadillos C++-bibliotek för linjär algebra', 'Corrected linear algebra and licensing terminology.'), 'libatk-wrapper-java': ('ATK-implementation för Java med JNI', 'Clarified Java Swing to ATK event conversion.'), 'libgudev-1.0-dev': ('Utvecklingsfiler för libgudev-1.0', 'Corrected development file description.'), 'luanti-data': ('Sandlådespel med oändlig blockvärld för flera spelare (datafiler)', 'Clarified Luanti client/server data and licensing.'), 'uim-xim': ('Universal Input Method – XIM-kompatibilitetsgränssnitt', 'Corrected input method names and XIM bridge.'), 'libcontextual-return-perl': ('Modul för att skapa kontextberoende returvärden', 'Clarified context-sensitive return blocks.'), 'libset-scalar-perl': ('Perl-gränssnitt för operationer på ändliga mängder', 'Corrected finite-set operations terminology.'), 'xfce4-timer-plugin': ('Timerinsticksprogram för Xfce-panelen', 'Clarified countdown and panel progress display.')}
PINNED={'r-cran-rcpparmadillo': ('6d4293c2123e395c560bf4d27439ab0cdb0c2b9ac25a3e1a869c18e1ab43aa4f', 'dc986a027826daed46778950d688b81d89d9560a3bb67baee07a892a6ff8b521'), 'libatk-wrapper-java': ('4c655407f31bc9b40f1bcdb46d5fd7573a6f5a7a3cbea13ab9734b35f89d4db9', '3fb7d290fa6f788222b73d1bff01942dd2c3c940e86c091f1c24d8a217dc6905'), 'libgudev-1.0-dev': ('b94ab4ce985ede690685ac75e83f44f8abb27d5193979ebbea7929925232060a', '7e5ff1712fc97870c9a5301182ce638707e10ccb78b11568a44d3e4e91a3b0a9'), 'luanti-data': ('72e609ecadf298cef0bb690154936ee892ae05a79e20c6933d1ad607b80b9310', '68b02d0871694ce9af248d788672702ff894f617047991cecbfe44ab54988d91'), 'uim-xim': ('2bedaa3590c5725134fc52199bf7f2fdcc68e248cea93f7bcee4946f5ad26f66', '3d88056d5671de2fdcec08906831189390cd6e37d801e99db9161edbaf75ce6d'), 'libcontextual-return-perl': ('9f6d08f24129c1ee6c00febf6b4ac57c681d2e5257cb37349de7e8967bc1d03a', 'e8a7e682ef1d7d801709ef4486ca4de8e2de872c443520806fec8b5cfe38e8bd'), 'libset-scalar-perl': ('40c5202c3dcb4962c86fe22aace32553f8d4377874011a801677f95d0bfd3056', '4a0aa9455cf01a85ea8729dbab2711e56c55be4703a2b0895f15b52f9229cd6b'), 'xfce4-timer-plugin': ('7b48252bcacc2a3f3a1e6c20667c3a4fc30d45cdd25afeba665c4495c600dd5e', '1bde225d0cbc1a44a285e49d0fcbca49338169d744adfa6138b011f18531ffb9')}
LONGS={'r-cran-rcpparmadillo': ' Armadillo är ett mallbaserat C++-bibliotek för linjär algebra som\n eftersträvar en god balans mellan hastighet och användarvänlighet. Det\n har syntax och funktioner på hög nivå som avsiktligt liknar Matlab.\n Det är användbart för algoritmutveckling direkt i C++ eller snabb\n omvandling av forskningskod till produktionsmiljöer. Det tillhandahåller\n effektiva klasser för vektorer, matriser och kuber med stöd för täta och\n glesa matriser. Heltal, flyttal och komplexa tal stöds. En avancerad\n uttrycksutvärderare, baserad på metaprogrammering med mallar, kombinerar\n automatiskt flera operationer för ökad hastighet och effektivitet.\n Dynamisk utvärdering väljer automatiskt optimala kodvägar utifrån\n identifierade matrisstrukturer. Matrisdekompositioner tillhandahålls via\n integrering med LAPACK eller en av dess högpresterande direkta ersättare,\n såsom MKL eller OpenBLAS. Det kan automatiskt använda OpenMP-flertrådning\n för att påskynda beräkningstunga operationer.\n .\n Paketet RcppArmadillo innehåller Armadillo-bibliotekets headerfiler.\n Användare behöver inte installera Armadillo separat för att använda\n RcppArmadillo. Från och med version 15.0.0 krävs minst C++14 vid\n kompilering.\n .\n Sedan version 7.800.0 är Armadillo licensierat under Apache License 2.\n Tidigare versioner hade MPL 2.0 från version 3.800.0 och dessförinnan\n LGPL-3. RcppArmadillo, bindningarna mellan Rcpp och Armadillo, är\n licensierat under GNU GPL version 2 eller senare, liksom resten av Rcpp.', 'libatk-wrapper-java': ' Java ATK Wrapper är en implementation av ATK som använder JNI. Det\n konverterar Java Swing-händelser till ATK-händelser och skickar dem\n till ATK-Bridge.', 'libgudev-1.0-dev': ' Detta paket innehåller de filer som behövs för att utveckla program som\n använder libgudev-1.0.', 'luanti-data': ' Luanti är ett Minecraft-inspirerat spel som skrivits från grunden och\n licensieras under LGPL, version 2.1 eller senare. Det stöder både\n överlevnads- och kreativa spellägen samt flerspelarläge, dynamisk\n belysning och en ”oändlig” kartgenerator.\n .\n Dessa filer används av både klient- och serverpaketen och omfattar\n texturer, andra grafikfiler och standardmodifikationerna.', 'uim-xim': ' Uim är ett bibliotek med inmatningsmoduler som stöder olika\n skriftsystem och kan fungera som gränssnitt till flera\n inmatningsmetoder, däribland Anthy, Canna och SKK för japanska, Pinyin\n för kinesiska, Byeoru för koreanska och M17n för många andra språk.\n De flesta funktionerna är implementerade i Scheme, vilket gör det\n enkelt och flexibelt.\n .\n Detta paket tillhandahåller en brygga som låter program som bara kan\n använda X Input Method arbeta med uim.', 'libcontextual-return-perl': ' Contextual::Return tillhandahåller en samling namngivna block som låter\n en return-sats ge olika värden beroende på i vilket sammanhang den\n anropas.', 'libset-scalar-perl': ' Set::Scalar ger ett gränssnitt för att arbeta med ändliga, oordnade\n mängder av element. Det stöder att skapa, ändra, visa, jämföra och\n härleda mängder samt beräkna potensmängder och kartesiska produkter.\n Det tillhandahåller också överlagrade operatorer för de flesta\n operationerna.', 'xfce4-timer-plugin': ' Med detta insticksprogram kan du lägga till timers, antingen larm eller\n nedräkningar, i Xfce-panelen. Du kan visa ett varningsfönster och/eller\n köra ett eget kommando när larmet ljuder samt upprepa larm.\n Timerns förlopp visas som en förloppsindikator i panelen och den\n återstående tiden visas i ett verktygstips.'}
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
  (ROOT/'DDTP-nonqt-review-236.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
