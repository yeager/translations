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

TEXT={'xpad': ('Program för klisterlappar i X', 'Corrected sticky-note terminology.'), 'ant-optional': ('Javabaserat byggverktyg liknande make – valfria bibliotek', 'Clarified build targets and optional task libraries.'), 'dselect': ('Gränssnitt för Debians pakethantering', 'Corrected front-end and package-management phrasing.'), 'libboinc7t64': ('BOINC-bibliotek som klienten är beroende av', 'Clarified shared-memory requirements and client-invoked applications.'), 'musl': ('Standardbibliotek för C', 'Corrected C library terminology.'), 'python3-deprecation': ('Bibliotek för automatiserade utfasningsvarningar', 'Clarified deprecation decorators and warnings.'), 'python3-fsspec': ('Specifikation för filsystem i Python (Python 3)', 'Corrected filesystem interface and backend wording.'), 'python3-textdistance': ('Bibliotek för beräkning av avstånd mellan sekvenser', 'Clarified pure Python and optional compiled extensions.')}
PINNED={'xpad': ('875488f2ad33f7597b28e038fd0d171a6e616765cbea5d9ecb10d03ecb72a8c6', '7e3d4abdb29f36a13dfb7496a0d54ce28b5d6994f0fbef91fb566bea9a6273f4'), 'ant-optional': ('09b759d75c84f166cea4f8305ce8f329a122bfc626ec7dc61fae2458ab1f54bc', 'fc5f347810511f219b31e421f96ca73353ac4f75f5ded00725b40cd8c4f62b83'), 'dselect': ('ee722184f55763a9bf9badeee485e62041c25a92d3926240432a46d7402705e4', '14b7255b56d334586502412563a6a9468cf6e37fa96757c3296ab648c8fe9043'), 'libboinc7t64': ('00f1273020f7ad2c8175bcbbdcfc820333f3170061c53ce9f0dbefa70b7a6aa3', '1ca822e30d1339934478836bc2d234995a4e77d3c8aac6e57a1e0e069d9757c5'), 'musl': ('436b88dee6b397b84744e8d5a56f44cd55abddd1658b2ffa2bddbcaaca08d218', '441fc6a700d4e626ea93d354a77ca14490f8835ad06a9bfa5e91200dbcfb1f7b'), 'python3-deprecation': ('64f981a93781f3ec029893f9edf90a1af8f5d6038a7255614e3668ebf485ed44', 'a0ab4c528871f8ae4c9e12347e0baf9d630a7e296c2142c043de3150f8e95a2a'), 'python3-fsspec': ('b5010414aa7f0e3e8dcc4c400bc063416b18cd114b09f2443c638dc9d0a6f910', 'a26d433c76aa7b8fd8892ed4a301408daf77736f3c53e30cf51258a506274430'), 'python3-textdistance': ('4230ec0037cec171e8d77eaf5dc40d33190ad102dfefdebaa56b61bcf1de90a5', 'd3276007f289fc085e50ee8c496dafa13894ad7ccafd20ad25033102843fbd31')}
LONGS={'xpad': ' Programmet består av fristående anteckningsfönster, som i grunden är\n textrutor där man kan skriva anteckningar. Xpad försöker efterlikna\n utseendet på post-it-lappar, men utseendet kan anpassas fritt.', 'ant-optional': ' Apache Ant är ett Java-bibliotek och kommandoradsverktyg som driver\n processer vilka beskrivs i byggfiler som mål och utökningspunkter med\n inbördes beroenden. Ant används främst för att bygga Java-program. Det\n tillhandahåller ett antal inbyggda uppgifter för att kompilera, sätta\n samman, testa och köra Java-program. Ant kan också användas effektivt\n för att bygga andra program, till exempel C- eller C++-program. Mer\n allmänt kan Ant styra alla slags processer som kan beskrivas i termer av\n mål och uppgifter.\n .\n Paketet innehåller biblioteken för de valfria uppgifterna.', 'dselect': ' dselect är ett högnivågränssnitt för att hantera installation och\n borttagning av Debians programpaket.\n .\n Många användare tycker att dselect är svåröverskådligt och nya användare\n kanske föredrar att använda apt-baserade användargränssnitt.', 'libboinc7t64': ' Berkeley Open Infrastructure for Network Computing (BOINC) är en\n programvaruplattform för distribuerad databehandling som använder\n frivilligt tillhandahållna datorresurser.\n .\n Miljön erbjuder ett antal bibliotek som både klienten som användaren\n kör och de vetenskapliga program som klienten startar är beroende av.\n När antalet kärnor per dator ökar och vetenskapliga program ofta startas\n för varje kärna är det viktigt att binärfiler från alla projekt delar så\n mycket minne som möjligt.', 'musl': ' musl är lättviktigt, snabbt, enkelt och fritt och strävar efter att följa\n standarder och vara säkert.\n .\n Paketet innehåller delade objektfiler.', 'python3-deprecation': ' Deprecation är ett bibliotek som möjliggör automatiserade\n utfasningsvarningar.\n .\n Det erbjuder dekoratorn deprecated() för att omsluta funktioner och ge\n tydliga varningar både i dokumentationen och via Pythons varningssystem.\n Dekoratorn deprecation.fail_if_not_removed() för testmetoder säkerställer\n att utfasad kod så småningom tas bort.', 'python3-fsspec': ' Paketet ger en mall eller specifikation för ett filsystemsgränssnitt som\n enskilda implementationer bör följa. Därmed kan program som använder\n dem förlita sig på ett gemensamt beteende utan att behöva bekymra sig om\n de interna implementationsvalen i en viss bakände.', 'python3-textdistance': ' Detta Python-bibliotek kan beräkna avståndet mellan sekvenser eller\n strängar med över 30 algoritmer. Det är implementerat helt i Python men\n kan använda andra bibliotek för ökad hastighet. Dessa anges som\n Suggests, och några av dem innehåller kompilerade tillägg.'}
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
  (ROOT/'DDTP-nonqt-review-207.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
