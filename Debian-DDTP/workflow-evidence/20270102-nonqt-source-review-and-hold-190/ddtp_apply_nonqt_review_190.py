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

TEXT={'gimp-data': ('Datafiler för GIMP', 'Corrected architecture-independent supporting data terminology.'), 'libsepol2': ('SELinux-bibliotek för binära säkerhetspolicyer', 'Preserved Security-Enhanced Linux as a proper name and clarified descriptive terminology.'), 'opensc': ('Verktyg för smartkort med stöd för PKCS#15-kompatibla kort', 'Corrected the smart-card terminology and preserved the OpenSC and PKCS identifiers.'), 'libc-gconv-modules-extra': ('GNU C-biblioteket: övriga gconv-moduler', 'Clarified additional character-conversion modules and supported encodings.'), 'libpackage-stash-perl': ('Perl-modul för hantering av symboltabeller', 'Translated the generic term stashes as Perl symbol tables while preserving Package::Stash.'), 'hyperv-daemons': ('Stöddemoner för Linux som körs på Hyper-V', 'Clarified host and guest terminology and the VSS service name.'), 'libjxr-tools': ('JPEG XR-bibliotek – kommandoradsprogram', 'Corrected spelling and clarified lossy color and lossless alpha compression.'), 'evolution-plugins': ('Insticksprogram som ingår som standard i Evolution', 'Clarified groupware suite terminology and preserved plugin identifiers.')}
PINNED={'gimp-data': ('f20dddf8015e11f8c3e55e84b2fcf7dbda632c3fad3b84f7d350615442fa2ffe', '6918bd3016bec84109d4165ddad8b08d80116be70ff52785b4b938897d50c274'), 'libsepol2': ('ba76ed613b36796d50ec6254c2512abee4cd45e50cf8f5b5ec7a1a4dce1b0513', 'c1409d6408d5327264a8580d701c86fc1ed50d9f9a4baaed50f59c1d7b5daa90'), 'opensc': ('c447653eb48bcbd6aa7fc05c5f267ce3ec468da159d1ae04129965125d082b03', '67accb85d20f05ac1a7741e5bb240f2b7acc3319ac607e1cacf989a043439cbb'), 'libc-gconv-modules-extra': ('0afaaad81fd6d18f28a12f057c6f3aa81f02a8ce895b129020d082cb832d8f30', 'eaa7b9f0158b53241ebeb23af46a594d95baec2a63b5e6fd7a66c17079b634ae'), 'libpackage-stash-perl': ('16107e5603bb6074b0d33a67efe3c404aaa6836a655ad4b6d0a4843403f13e42', '6d68d160f6de4bc18bb89dd91a6314f89338519c7eefc0ec09ec7dc40fc48eec'), 'hyperv-daemons': ('a02ecd010a488dc4c1bb36958f98cac86ae2cba2dd4d62ed5b79766465146dca', 'ea6555e1f02afeceea586a3b0a213ee033eec3ed90cc4180555c5e744bd4ad2e'), 'libjxr-tools': ('ab3f2deec5a719d72684b2391cadfdfe0d3c221e0e40c809fadf91efd249c04c', 'e6d5a7b7b4b5082e5105f07cd3928cb48432c0d9f59085d3bd16d7daa89fe799'), 'evolution-plugins': ('c0553ca143827d95029e9ab8779ff53fb7a6cb7ef5ae89b6e051bb67cf60510d', '62645a115ef1939aefec44d5bd206b675dfbd95559cf698c066d1a0051f39e31')}
REPLACEMENTS={'gimp-data': [('arkitekturindependenta', 'arkitekturoberoende'), ('stödfiler för användning med', 'stödfiler med data för användning i')], 'libsepol2': [('Säkerhetsförbättrad Linux', 'Security-Enhanced Linux'), ('Den säkerhetsförbättrade\n Linux-kärnan', 'Security-Enhanced Linux-kärnan'), ('SELinux binära policyer', 'binära SELinux-policyer'), ('policy-kompilatorn', 'policykompilatorn')], 'opensc': [('smarta kort', 'smartkort'), ('Kortinitiering', 'Initialisering av kort')], 'libpackage-stash-perl': [('hantera stashes (Perl:s symboltabeller)', 'hantera symboltabeller (Perls symboltabeller)')], 'hyperv-daemons': [('nyckel-värde-par', 'nyckel-värdepar'), ('volymskuggkopior (VSS)', 'volymskuggkopiering (VSS)')], 'libjxr-tools': [('Alfakanal (komprimerar färg med förlust och alfa förlustfritt)', 'Alfakanal (färg komprimeras med förlust och alfa förlustfritt)'), ('intressanta bildområden', 'bildområden av intresse')], 'evolution-plugins': [('grupprogramsvit', 'programsvit för grupparbete')]}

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
   long='\n'.join('\n'.join(textwrap.wrap(line,79,initial_indent='',subsequent_indent=' ')) if len(line)>80 else line for line in long.split('\n'))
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
     assert row and not db.execute('select 1 from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).rowcount==1
     ev=dict(package=name,source_sha256=source,candidate_sha256=new,status='local_assistant_compared',
       compared_at=time.time(),independent_account_review=False,manual_note=note,item=item,
       qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')),previous_candidate_sha256=old)
     db.execute("insert into jobs(package,source,candidate,rank,release,item,status,evidence,retry) values(?,?,?,?,?,?,'assistant_compared',?,0)",
       (name,source,new,item['popcon_rank'],row[0],json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False)))
  evidence=dict(batch=batch.name,batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[
   dict(package=n,source_sha256=s,previous_candidate_sha256=o,candidate_sha256=c,manual_note=note,
    independent_account_review=False,live_submission=False) for n,s,o,c,_,note in jobs])
  (ROOT/'DDTP-nonqt-review-190.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
