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

TEXT={'php-symfony-filesystem': ('Grundläggande filsystemverktyg', 'Preserved Symfony Filesystem Component and clarified the descriptive wording.'), 'monitoring-plugins-standard': ('Insticksprogram för Nagios-kompatibla övervakningssystem (standard)', 'Standardized Swedish terminology while preserving plugin identifiers.'), 'xtrans-dev': ('Transportbibliotek för X – utvecklingsfiler', 'Clarified the transport-independent source-file description.'), 'clamdscan': ('Virusverktyg för Unix – skannerklient', 'Corrected untranslated technical prose and preserved package identifiers.'), 'ipxe-qemu': ('Fast programvara för PXE-start – ROM-avbildningar för QEMU', 'Clarified network boot terminology while preserving protocol names.'), 'pass': ('Resurssnål katalogbaserad lösenordshanterare', 'Clarified the descriptive sentence and preserved gpg and git.')}
PINNED={'php-symfony-filesystem': ('e5a17466ceabfd683dc52949d53a859d5b50ee2d7a3eee1609bf5b769ffdfd9d', '9595db65fa5a27a7e06cf58fe99b307069f528c42b054f3b8c01a9b5e42069fb'), 'monitoring-plugins-standard': ('ddda82de881e06fc50c5c1b8c8df7498c8e3f6dc85703e70d5f05088d7c5596b', '65edb23b6cccbbd159b62204b5c745dabebc9760ca40339c995db669ced54332'), 'xtrans-dev': ('00ebfa71ace235aeebd2050062ba83f85934aff39202eb26a69df03729633d8a', '94955a045d4ad9e4935cffb052d87c99daa7b32187f961c7784dcc9273753262'), 'clamdscan': ('cfd1bac9cff16c701b6d5adb0b96339de718e30523cd4ad7598ea638d11792d0', '113483bdae42b8ae2c079ff28ac65e7d08588ffb056cc5ab07c159f668bcac15'), 'ipxe-qemu': ('0b5ee0182223dce0976e0d9196e36e38f2ada500e45ce040f6ee2e556462124b', 'ae38cc13ffaef8cdfdc619d66fcb2e29a8c15974709cc1179ca42fef763e21b1'), 'pass': ('276140991c38a3a15aaf36e24ed8da648e72562bda2239c684983905531ce77f', '66e0372f4bc55feec6c53df2a394243fe7e8403ce507e07e1594878cbbff631e')}
REPLACEMENTS={'php-symfony-filesystem': [('Symfony Filesystem Component tillhandahåller', 'Komponenten Symfony Filesystem tillhandahåller')], 'monitoring-plugins-standard': [('Plugins för', 'Insticksprogram för'), ('Den\n innehåller', 'Paketet\n innehåller')], 'xtrans-dev': [], 'clamdscan': [], 'ipxe-qemu': [('iPXE är firmware för nätverksstart.', 'iPXE är fast programvara för nätverksstart.'), ('en PXE ROM', 'en PXE-ROM'), ('kedjeladda den från andra uppstartsmetoder', 'starta det via andra startmetoder'), ('qemu-emulerade', 'QEMU-emulerade')], 'pass': [('Lagrar, hämtar, genererar och synkroniserar lösenord säkert med gpg och git.', 'Med gpg och git kan pass lagra, hämta, skapa och synkronisera lösenord på ett säkert sätt.')]}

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
   if name=='clamdscan':
    import textwrap
    paras=long.split('\n .\n')
    paras[0]=textwrap.fill('Clam AntiVirus är en verktygslåda mot virus för Unix. Programvarans främsta syfte är att integreras med e-postservrar för att genomsöka bilagor. Paketet tillhandahåller en flexibel och skalbar flertrådad bakgrundsprocess i paketet clamav-daemon, en kommandoradsskanner i paketet clamav och ett verktyg för automatisk uppdatering via internet i paketet clamav-freshclam. Programmen bygger på libclamav, som kan användas av andra program.',79,initial_indent=' ',subsequent_indent=' ')
    paras[1]=textwrap.fill('Detta paket innehåller clamdscan, kommandoradsgränssnittet till clamav-demonen.',79,initial_indent=' ',subsequent_indent=' ')
    long='\n .\n'.join(paras)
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
  (ROOT/'DDTP-nonqt-review-195.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
