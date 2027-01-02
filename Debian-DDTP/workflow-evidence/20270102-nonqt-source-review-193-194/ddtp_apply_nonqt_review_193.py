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

TEXT={'libcamel-1.2-68': ('MIME-bibliotek för meddelandehantering i Evolution', 'Clarified the backend terminology and preserved the Evolution suite description.'), 'libgedit-gfls-common': ('Bibliotek för inläsning och lagring av filer för gedit – gemensamma filer', 'Corrected architecture-independent file terminology.'), 'libbpfcc': ('Delat bibliotek för BPF Compiler Collection (BCC)', 'Preserved the BCC product name and clarified the userspace library description.'), 'opendkim': ('Milter för signering och verifiering av DomainKeys Identified Mail (DKIM)', 'Corrected milter terminology and retained the DKIM product identifiers.'), 'libgnome-qr-4-0': ('Hjälpbibliotek för QR-koder – körfiler', 'Corrected grammatical agreement in the library description.'), 'lynis': ('Säkerhetsgranskningsverktyg för Unix-baserade system', 'Clarified the descriptive auditing-tool terminology.')}
PINNED={'libcamel-1.2-68': ('81bf68f5caf6f84cb5a4a0b5ffef4afc07916673663696db316cbcec3e26e10a', '0b5ac7ff2974b8cb34a0e1394ec468aa46ec15aa757d4a6963dfb4ff31703807'), 'libgedit-gfls-common': ('ff2c8eb88894600923300f919949d1704ded862598390a2f1950e176e0747398', 'fce6f9b6a81067e3b880022aa9f88cd1daa7b74999230b8599815c96c31cf52a'), 'libbpfcc': ('7e6ad57908f18f645b7652dc4a8adf0a96e0e5e2a5cae3440d42ea7b4f5804f5', '0fd67bb33a8a77c4d853f87758a6c6728d21d23aa3f467d3b5ee907be587ced4'), 'opendkim': ('ef8fa5e27cef9b6b86f186d4fbee1a175872e36679bdf0effe8a5cc7e1055589', '3a3a3d25913880bcd681fb0587238b828ddb6d871bd99335a9bc65509e79f19e'), 'libgnome-qr-4-0': ('6ca03f37d6223d62a42137163a2830efd3b01d1889584cc8cc298092d74112f5', 'fdc42c3edae4e844383d26c94ec0c923cd13757a68e2594fbc358aeac95808ba'), 'lynis': ('3a29e4de7053bd0d45cd710aec2cbbdfb35f4a0ffd4aa3ceedc7f486bbfaba2c', '3181ffcf2e14baac47d128f144a54c5e344e64fee6d507344e6465d18407e7da')}
REPLACEMENTS={'libcamel-1.2-68': [('bakänden för meddelandehantering', 'bakgrundskomponenten för meddelandehantering')], 'libgedit-gfls-common': [('arkitekturoindependenta', 'arkitekturoberoende')], 'opendkim': [('C-bibliotek för att producera DKIM-program och en öppen källkodsgivare för att\n tillhandahålla tjänster för domännycklar (DKIM).', 'C-bibliotek för att utveckla DKIM-medvetna program och en milter med öppen\n källkod som tillhandahåller tjänsten DomainKeys Identified Mail (DKIM).'), ('OpenDKIM e-postfilter', 'OpenDKIM-e-postfiltret'), ('Milter-aware MTAs', 'MTA:er med stöd för milter')], 'libgnome-qr-4-0': [('Denna bibliotek', 'Detta bibliotek')]}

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
  (ROOT/'DDTP-nonqt-review-193.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
