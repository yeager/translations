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

TEXT={'libstring-print-perl': ('Modul med alternativ till (s)printf', 'Checked formatting interface terminology.'), 'libtest-sharedfork-perl': ('Modul för att köra tester i flera processer och sammanfoga resultaten', 'Corrected utility module grammar.'), 'samplv1-lv2': ('Polyfonisk samplingssynt – LV2-insticksprogram', 'Corrected sampler terminology and client formats.'), 'xserver-xorg-video-siliconmotion': ('X.Org X-server – bildskärmsdrivrutin för SiliconMotion', 'Corrected driver and chipset family wording.'), 'peek': ('Enkel skärminspelare för animerad GIF med grafiskt gränssnitt (GUI)', 'Checked screen recording formats.'), 'python3-pytest-remotedata': ('Pytest-insticksprogram för att styra åtkomst till datafiler på nätet', 'Corrected pytest extension wording.'), 'node-bl': ('Åtkomst till flera buffertar via Buffer-gränssnittet – Node.js-modul', 'Corrected Buffer API and duplex stream description.'), 'libfungw1': ('Kärnbiblioteket fungw med API:t', 'Corrected core library and binding wording.')}
PINNED={'libstring-print-perl': ('75e710284cae99e3bb07bf05af657e360cc2d81fa9328fdd1ea4c77b98676775', '23443de99e35efeb07ebec7c351993c080b9f8f3d3fa9558e21f43c52a02f2a4'), 'libtest-sharedfork-perl': ('770432bec65186d2d546150bfd86bff7379255f4c8127d0e661b6478ca4db3cf', '9a95df7c8e8cca0683d8353738d1b6e68e76e751c98d87ec0882186daa56972e'), 'samplv1-lv2': ('f7999baf215f2d9ca59ce5cbea4062ca34179b19ecb34b97f466d97f2ce6bda7', 'ea247c9acdc7de167c1cdc78db56fef2491a7e170b631dce4ac07a6ddd4b454c'), 'xserver-xorg-video-siliconmotion': ('9a7497b1c202fbf78b757170cb404f470bea447e319d4eb92cc18649b3f699b2', 'cc416fe998f9127eccef9b96b8e998865db764b089bd283582a728223d3d09f1'), 'peek': ('3a6af9653a728beaad64b5082197cc0ff5b82457fc9a396ba322329065c3bfb3', '529049885bc8713cdd7ea43178a1308eb2599010eb6dbef48ffb24aaf2d8c04e'), 'python3-pytest-remotedata': ('373a7da1902bb3c440f053fa1d5d568dfe322bdd4ad236a8275a6ff18ec9d167', '1c0b73bd2370f86408f903eeea7cabf7df568ccfb4d260d02937730b1407e925'), 'node-bl': ('0069ac95bbe860f4b3bf3465a1df47a0c5023dfd20a229b63def55ae58bd8a69', 'e2f8d3af3a7fd504375a07171f3a7442d5f1164bcbeb78d09611eeba7f575e5d'), 'libfungw1': ('71e5937febcadbf676f8deebbcf50c170e13dde31f1ed27a731da8d41f4b2192', '439ad47f3503bd24da19e18bfac826a46b4c98749e4bffca9df1ca441af5b139')}
LONGS={'libstring-print-perl': ' String::Print infogar värden i (översatta) strängar. Det tillhandahåller\n alternativ till printf() och sprintf() via både ett objektorienterat och\n ett funktionellt gränssnitt.', 'libtest-sharedfork-perl': ' Test::SharedFork är en verktygsmodul för tester som byggts med\n Test::Builder (vilket gäller de flesta testmodulerna på CPAN). Den gör det\n möjligt för utvecklare att köra tester parallellt i flera processer och\n sammanfoga resultaten.', 'samplv1-lv2': ' samplv1 är en gammaldags helt digital polyfonisk samplingssynt med\n stereoeffekter.\n .\n Även om andra samplare som specimen erbjuder fler funktioner kan samplv1\n upplevas som enklare och mer lättillgänglig. Den tillhandahålls både som\n fristående JACK-klient och som LV2-insticksprogram.\n .\n Detta paket tillhandahåller LV2-insticksprogrammet.', 'xserver-xorg-video-siliconmotion': ' Detta paket tillhandahåller drivrutinen för familjerna SiliconMotion Lynx\n och Cougar av kretsuppsättningar, som ofta finns i bärbara datorer.\n .\n Detta paket är byggt från drivrutinsmodulen xf86-video-siliconmotion för\n X.org.', 'peek': ' Peek är en enkel skärminspelare. Den är optimerad för att skapa animerade\n GIF-filer, men kan också spela in direkt till WebM eller MP4.', 'python3-pytest-remotedata': ' Detta paket tillhandahåller ett insticksprogram för pytest-ramverket som\n gör det möjligt för utvecklare att styra enhetstester som kräver åtkomst\n till data från internet.', 'node-bl': ' bl är ett lagringsobjekt för samlingar av Node.js-buffertar som gör dem\n tillgängliga via det huvudsakliga läsbara Buffer-API:t. Det fungerar också\n som en dubbelriktad ström, så att du kan samla buffertar från en ström som\n avger dem och avge buffertar till en ström som konsumerar dem.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'libfungw1': ' Fungw är ett litet, portabelt bibliotek skrivet i C (C89) som hanterar\n dynamiska funktionsanrop mellan olika programmeringsspråk.\n .\n Detta paket installerar kärnbiblioteket fungw som tillhandahåller API:t,\n men innehåller inga bindningar för skriptspråk.'}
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
  (ROOT/'DDTP-nonqt-review-277.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
