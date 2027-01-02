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

TEXT={'libnl-3-dev': ('Utvecklingsbibliotek och headerfiler för libnl-3', 'Corrected header-file terminology and library interface wording.'), 'systemd-cron': ('systemd-generator för cron- och anacron-funktionalitet', 'Clarified systemd timer and service units.'), 'gnome-online-accounts-gtk': ('GUI-verktyg för inloggning på onlinekonton', 'Corrected standalone settings utility wording.'), 'node-define-property': ('Definiera en egenskap på ett objekt', 'Corrected supported JavaScript version wording.'), 'python3-pymongo': ('Python 3-gränssnitt till den dokumentorienterade databasen MongoDB', 'Corrected open-source and database terminology.'), 'libfreenect0.5t64': ('Bibliotek för åtkomst till Kinect-enheter', 'Corrected device interface and bindings wording.'), 'gnome-shell-extension-desktop-icons-ng': ('Stöd för skrivbordsikoner i GNOME Shell', 'Corrected extension grammar and file operations.'), 'libactivation-java': ('Aktiveringsramverk för JavaBeans', 'Clarified standard services and bean instantiation.')}
PINNED={'libnl-3-dev': ('5bd45b5931de5c79121f743bd1fc8f842a7597cdcf2720279e5e41aadad1466a', 'c58d86dfa544f7e3844869d1624f0cde042b028ab58c11ba387d81e49a8124ed'), 'systemd-cron': ('0fff0c292cf2b7c10612bab92835a7027a18faa00fa3671126788d0f5cd37620', 'ff1c15b6ff42021d0184eec478eb2bf4b9f30fea7ad63dedb90b1dde4937d44e'), 'gnome-online-accounts-gtk': ('548bfb9279d99a8e6686da4ca83a746dac6703e12ba23b66051a027cb44d9339', 'a5bcb8ab36e953c9b9a8e828920449a3adde61c730698bbcc1eec1088feefffd'), 'node-define-property': ('9b0b8c69e2cd56b930492019ee49e39051831a9dc4c95da1436e563187181be4', '7ea73863cc4ee8acf8fd277a6d9c6a03940b61202790d99b2c6044a6bf20e09a'), 'python3-pymongo': ('d57ac53a16f5c6151457a7b5199eceb850fb2eae281eef208aae5b8f13b25e5a', 'b8f8945cbad852b93295432f3db77d56b40cc65d6762a40be6bf5d0683d2e0a9'), 'libfreenect0.5t64': ('42b611f46b639126fb548da8336885234ed8cc60a6f27455aafc2dec4aefe756', 'ba82d2e6498930879e93a4f25f059d0bca3b9e10cf48cd8f0ba1c941d0f55836'), 'gnome-shell-extension-desktop-icons-ng': ('86b0ca9b7cac7a49087f26173bc60e9329a54fbe29b725cf08aafca2570afe5c', 'e0674898328950cbcbdc30ba9978c9357b99e616ee5b51237a7a611f95194637'), 'libactivation-java': ('d99a6b6a697beb10211ebd27faeb2f1b46486b1163f5569cf140382e0e8b7171', '2ebce1689f7cd4c427053fa3578a5dbc554d117199f7cf0411fa503775727bf1')}
LONGS={'libnl-3-dev': ' Detta är ett bibliotek för program som använder netlink-socklar.\n Biblioteket ger ett gränssnitt för råa netlink-meddelanden och olika\n familjespecifika netlink-gränssnitt.\n .\n Paketet innehåller de headerfiler som alla biblioteken behöver och de\n filer som behövs för att bygga program med libnl3.', 'systemd-cron': ' Detta är en generator som dynamiskt översätter /etc/crontab,\n /etc/cron.{d|hourly|daily|weekly|monthly|yearly}/* och användarens\n cron-jobb till .timer- och .service-enheter för systemd.\n .\n Kommandonas utdata skickas vanligen med e-post till systemadministratören\n eller den berörda användaren. Du bör därför även installera ett\n e-postsystem så att du kan ta emot meddelandena.', 'gnome-online-accounts-gtk': ' Ange inloggningsuppgifter för vissa onlinetjänster, såsom Google och\n Facebook. Det gör att program kan få åtkomst till onlinetjänster för\n e-post, kalendrar, chatt och dokument.\n .\n Detta är ett fristående program för skrivbordsmiljöer där stödet för\n GNOME Online Accounts inte ingår i motsvarande inställningsverktyg.', 'node-define-property': ' Definiera en icke-enumererbar egenskap på ett objekt. Beroende på vilken\n JavaScript-version som stöds används Reflect.defineProperty om den\n finns, annars Object.defineProperty.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'python3-pymongo': ' MongoDB är ett snabbt, dokumentorienterat datalager med öppen källkod\n och utan fast schema. PyMongo ger ett gränssnitt för enkel åtkomst från\n Python 3. Överväg att installera C-tillägget python3-pymongo-ext för att\n förbättra prestandan.', 'libfreenect0.5t64': ' libfreenect är ett plattformsoberoende bibliotek som ger de gränssnitt\n som behövs för att aktivera och initiera Kinect-enheter och utbyta data\n med dem. Det stöder åtkomst till RGB- och djupvideoströmmar, motorer,\n accelerometer och lysdiod (LED) samt tillhandahåller bindningar för olika språk,\n bland annat C++ och Python.\n .\n Detta bibliotek är lågnivåkomponenten i OpenKinect-projektet, en öppen\n gemenskap för personer som vill använda Xbox Kinect-maskinvaran med\n datorer och andra enheter.\n .\n Paketet innehåller det delade biblioteket libfreenect.', 'gnome-shell-extension-desktop-icons-ng': ' Paketet innehåller ett GNOME Shell-tillägg som visar innehållet i\n ~/Desktop på skrivbordet i Shell. Vanliga filhanteringsåtgärder som att\n starta filer, kopiera och klistra in, byta namn och ta bort stöds.', 'libactivation-java': ' JavaBeans Activation Framework (JAF) är ett standardtillägg till\n Java-plattformen. Det ger tillgång till standardtjänster för att\n bestämma typen på godtyckliga data, kapsla in åtkomsten till dem,\n upptäcka tillgängliga operationer och skapa en instans av rätt bean för\n att utföra operationerna.'}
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
  (ROOT/'DDTP-nonqt-review-210.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
