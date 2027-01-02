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

TEXT={'tightvncpasswd': ('Lösenordsverktyg för Virtual Network Computing (VNC)', 'Clarified the VNC product name and password-tool title.'), 'qemu-system-s390x': ('QEMU-systememuleringsbinärer för s390x', 'Corrected system-emulation terminology.'), 'libsdl-image1.2': ('Bildinläsningsbibliotek för Simple DirectMedia Layer 1.2 – bibliotek', 'Clarified the SDL image library title.'), 'gcc-mingw-w64-x86-64-win32': ('GNU C-kompilator för MinGW-w64, Win64/Win32', 'Corrected compiler compound spelling.'), 'gcc-mingw-w64-x86-64-win32-runtime': ('GNU Compiler Collection för MinGW-w64, x86-64/Win32', 'Clarified runtime DLL and threading terminology.'), 'libsdl-mixer1.2': ('Mixerbibliotek för Simple DirectMedia Layer 1.2 – bibliotek', 'Corrected audio-channel and library wording.'), 'stunnel': ('Universell SSL-tunnel för nätverksdemoner', 'Corrected SSL wrapper and client terminology.'), 'libevent-dev': ('Bibliotek för asynkron händelseavisering – utvecklingsfiler', 'Corrected event-notification and callback terminology.')}
PINNED={'tightvncpasswd': ('7c2f47e13b5e4208414315ffe93654a8e60e3ee52ba8b450e06f1bf4ef218f67', '73a0d7833023bb8ffe023730d5a974875f2732c5d7e3a7dab3e1e84e82f06ebd'), 'qemu-system-s390x': ('e9ed631bc3f9096dcb22a7c71e19d3b5dd7b82397fcddc1c89cf2462a19fd21e', 'edb012d0df23c6980c2abe6fb14232b0c0d0c56f5ffe8bf889b9d66d213fb8e1'), 'libsdl-image1.2': ('7fb39cdd205c6ad2c0ac7cf33c9e872448ecbd8c5a97373b2ca97dc204e474bd', 'ded6adf194aba9468a27c2e13e660ef3b0edba9d89f61944c3697ec8d74606d7'), 'gcc-mingw-w64-x86-64-win32': ('dc5b214f509c2f2d3e85ae10fb595b376a97ee52b726684b1280b93b92961009', '5ceeb77441605015ceac11d0ef2c50d67fddc21116ad2eedbca0d2a7ade16865'), 'gcc-mingw-w64-x86-64-win32-runtime': ('f542df1a8f4c4fab5bc2f5da6c924395ea0bf146375c73402a83dbf1c554b3de', '203d2f3edd3b84152467d773b058abce53a4aae665e7249110248918e073f53e'), 'libsdl-mixer1.2': ('115f5fe636d90786fcd16904ed160f239f6560c8dd595d0561ef35a86e274cec', '5f7f202ea082136b15af5a3cc2efed18da836da4a27918ae45cfcdbd19ecd617'), 'stunnel': ('bd4ab991eb820ba023c13802c8ce9cd8e067acadbb370310e5b7dfd3ab3f22a5', '20b8bb29223cdf78b515c073cac104206eb66d5831bb835195e47fea391d797b'), 'libevent-dev': ('237bb19a4cca27edcc5f9faea6a376c7abebb0295e0aea855723133ea430f4f9', '24f420945f2df8dfa77b59cec55bd56d88ffc8fe68ed2465109089a1decc498f')}
REPLACEMENTS={'tightvncpasswd': [("en dator `desktop'-miljö", 'en skrivbordsmiljö')], 'qemu-system-s390x': [('s390x\n emulering', 's390x-emulering'), ('hela systememuleringsbinärer', 'binärfiler för fullständig systememulering')], 'libsdl-image1.2': [], 'gcc-mingw-w64-x86-64-win32': [('Win32-gängmodellen', 'Win32-trådmodellen')], 'gcc-mingw-w64-x86-64-win32-runtime': [('runtime DLLs', 'DLL-filer för körning'), ('Win32 trådmodellen', 'Win32-trådmodellen')], 'libsdl-mixer1.2': [('ett antal\n samtidigt spela kanaler av 16 bitars stereoljud', 'valfritt antal\n samtidigt spelande kanaler med 16-bitars stereoljud'), ('blandas av den populära FLAC, MikMod MOD, Timidity MIDI, Ogg Vorbis, och SMPEG', 'mixad med biblioteken FLAC, MikMod MOD, Timidity MIDI, Ogg Vorbis och SMPEG')], 'stunnel': [('SSL-krypteringspapper', 'ett SSL-krypteringslager'), ('icke-SSL-medvetna daemoner', 'demoner utan stöd för SSL'), ('kommunicera med kunder via säker SSL-kanal', 'kommunicera med klienter via en säker SSL-kanal')], 'libevent-dev': [('asynkront händelseanmälningsbibliotek', 'bibliotek för asynkron händelseavisering')]}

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
   long=item['candidate_long']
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
  (ROOT/'DDTP-nonqt-review-202.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
