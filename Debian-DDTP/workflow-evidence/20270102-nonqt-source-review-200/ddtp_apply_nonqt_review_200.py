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

TEXT={'sq': ('Sequoias kommandoradsverktyg för OpenPGP', 'Preserved actual subcommand identifiers rather than translating command names.'), 'kexec-tools': ('Verktyg för snabba omstarter med kexec', 'Clarified the kexec restart description.'), 'putty': ('Telnet/SSH-klient för X', 'Clarified the PuTTY port and Pageant agent wording.'), 'gcc-aarch64-linux-gnu': ('GNU C-kompilator för arm64-arkitekturen', 'Corrected cross-compiler terminology.'), 'python3.15-tk': ('Tkinter – utveckling av Tk-program i Python (v3.15)', 'Corrected portable GUI application terminology.'), 'libvorbis-dev': ('Utvecklingsfiler för Vorbis General Audio Compression Codec', 'Corrected header-file terminology.'), 'automysqlbackup': ('Daglig, veckovis och månatlig säkerhetskopiering av MySQL-databaser', 'Clarified backup frequency and the source safety warning.'), 'libhcrypto5t64-heimdal': ('Heimdal Kerberos – kryptobibliotek', 'Corrected implementation terminology and preserved Kerberos names.')}
PINNED={'sq': ('050886f09475e4c21ec4c10fce49cd7c17404cf1adcb2983bd35ee03cdd35fa5', '21c4d6f054fc48d432bf742b706e88adc2c0fb83b4e80c19373d134825535678'), 'kexec-tools': ('afd09ee47fd8c3647a69c9e38ca30b08944aa283549f6125bee83c5b537e6b8e', '9f8a76ad641a23bb7f805f2310de8fcaaacd518cf91ecc64b40a71fe26248ec3'), 'putty': ('34edf35ea08cb4725012ef2cf0ebef991560bfc8426680ac1a8197a4609eff70', '4437bd2261184fc7753ba36a36b1c8d0e69007786724f5c75deb1080f3b76e95'), 'gcc-aarch64-linux-gnu': ('1e45d96c9e855fdc197131d0ba8754f411384ddfac6eb0091818a8beff23b25b', 'a87f3df4a685de5185934aa0afa304caba6f3bb7528cf49b602d604bf9dc6b84'), 'python3.15-tk': ('8312ad65fde1821fee1ad60c110aeb90c9e7c2a7443b4fa46e00b8f872322cfa', '05842a52cb75101addaa354f09490d56881a873fc1b668af1b2c091fa08dfad6'), 'libvorbis-dev': ('033ca9d6ab47999acd32d16bfdf8407371806ac3bd89f6e5362d301c4c76437b', '87d35a6b3530cc7a64ccf04ac7c1ceaadbd6110040e291ee724a0c36a8193fb8'), 'automysqlbackup': ('ad5e79aaf04244602cd8c77173d71df1410007d657a9d6f0892eaa6f27a31c5e', '0ca38c39d8f8261bbac01217c8efca0b5b1cfdfee282d5686c0b5122fc81d566'), 'libhcrypto5t64-heimdal': ('eac3d4b3883fb223cdb44622bbf3242af855b080c5a86f575f254d92b59440ae', '8f360472d015c027c0320a19c3f17c84931649487c23f969f8aedf4c00680961')}
REPLACEMENTS={'sq': [('hjälp, dekryptera, kryptera, signera, verifiera,\n pansra, avpansra, autokryptera, inspektera, nyckel, nyckelring, certifiera,\n paket.', 'help, decrypt, encrypt, sign, verify, armor, dearmor, autocrypt, inspect, key, keyring, certify, packet.')], 'kexec-tools': [('"starta om" direkt till den kärnan', 'starta om direkt med den kärnan')], 'putty': [('en\n redan körande agent', 'en agent som redan körs')], 'gcc-aarch64-linux-gnu': [('standard-cross-compiler GNU C', 'standardkompilatorn för korskompilering med GNU C')], 'python3.15-tk': [('flyttbara GUI-program', 'plattformsoberoende GUI-program'), ('Kallas även Tkinter.', 'Modulen kallas även Tkinter.')], 'libvorbis-dev': [('huvudfiler och dokumentation', 'headerfiler och dokumentation')], 'automysqlbackup': [('opålitliga användare', 'användare som inte är betrodda'), ('syntaxen i namnen på de här', 'syntaxen i deras namn')], 'libhcrypto5t64-heimdal': [('ett fritt genomförande', 'en fri implementation')]}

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
  (ROOT/'DDTP-nonqt-review-200.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
