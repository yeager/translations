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

TEXT={'python3-h11': ('HTTP/1.1 i ren Python med användartillhandahållen I/O (Python 3)', 'Clarified caller-provided I/O without changing the source joke.'), 'libguava-java': ('Samling av Googles allmänna bibliotek för Java', 'Corrected library, concurrency and dependency wording.'), 'python3-smbus': ('Python 3-bindningar för Linux SMBus-åtkomst via i2c-dev', 'Clarified kernel and bus adapter requirements.'), 'yamllint': ('Lintverktyg för YAML-filer', 'Clarified repeated keys and formatting checks.'), 'libtcmalloc-minimal4t64': ('Effektiv malloc med trådlokal cache', 'Clarified thread caching in the allocator.'), 'libwin-hivex-perl': ('Perl-bindningar till hivex', 'Corrected low-level tool and registry hive terminology.'), 'libgitlab-api-v4-perl': ('GitLab API v4-modul och kommandoradsklient', 'Corrected compound title and retained API identifiers.'), 'libpinyin15': ('Bibliotek för Pinyin', 'Corrected Pinyin compound spelling.')}
PINNED={'python3-h11': ('f6976ecd8e2396c56a5c493c61ad2778d6eca00699b6f2a7549a143da450b71b', '42c64c448053a10834e6c1714aaf274aa397bd9e894d712a7609fcdd5733f9fa'), 'libguava-java': ('9f0798047d5c65abe4e97bc5e444802f2391c108dd5bceb764587aff4c7c4470', '83ccf915f3f4cfbd9d20db942ca7ce1fc8c9fa4182c452ab64a1d8b7f49cffd2'), 'python3-smbus': ('3a393d62c09a12ae55334135309e08ebee54cfdb4a7708b1cae698fec5bc6f96', 'bf230f3a679226949d7320319b3b42926ecc3d750a9eb56619d5784f9141524b'), 'yamllint': ('8e1243bb45c814c05b7113d88e887815b154176db5d8c263100fb640a6825484', '95d9a42e3dc85cbc6034e73719e78cd67afdc9b3a86a0da7eee9b0908bbf1fd9'), 'libtcmalloc-minimal4t64': ('2a984ca2e6b53ef4bc4670221f6f09640aba4693e642b118d0fdfde88ea5131e', '6ee13c1e0db29079380f7bab8b523ca0d0793e6bde4b60753a0beda8e5469bf7'), 'libwin-hivex-perl': ('a2c7c977b1663a92cdd2387353e2c0f000d9fbd0bd36dd19bd9899471d99c9f5', 'ce6f8e28d2e7516f4df5c2fb52335ef80323c79c4da98a0f7f4805cf35b11a05'), 'libgitlab-api-v4-perl': ('078e7a3164541b3dc90fd43d0e52016dbedea8f6c4df1caa577947121cf9f502', 'c7d9a069096e836c746b789ce2c12e7e1c512e0118e89dbce93bf7213f7026e1'), 'libpinyin15': ('0c952fd6aae37365061b48c2370d49d5d4e17163418e48e713a298cb07e2d580', 'e085ce065a1dcfd6227b070ae8e79d7189819615d56e3a40a6306094c7eaaf28')}
LONGS={'python3-h11': ' HTTP/1.1-bibliotek skrivet från grunden i Python, starkt inspirerat av\n hyper-h2.\n .\n Det är ett bibliotek där du själv tillhandahåller I/O. h11 innehåller\n ingen I/O-kod alls. Du kan koppla h11 till ditt föredragna nätverks-API,\n oavsett om det är synkront, trådbaserat, asynkront eller din egen\n implementation av RFC 6214 – h11 har inga invändningar.\n .\n Detta är paketet för Python 3.', 'libguava-java': ' Guava är en samling grundläggande och utökade bibliotek som omfattar\n verktygsklasser, Googles samlingar, I/O-klasser, stöd för samtidighet\n och andra funktioner.\n .\n Guava har två kodberoenden, javax.annotation enligt JSR-305 och\n javax.inject enligt JSR-330.', 'python3-smbus': ' Denna Python 3-modul ger åtkomst till SMBus via I2C-gränssnittet i\n /dev på Linux-värdar. Värdens kärna måste ha stöd för I2C och dess\n enhetsgränssnitt samt en drivrutin för bussadaptern.', 'yamllint': ' yamllint kontrollerar syntaxens giltighet och upptäcker även avvikelser\n som upprepade nycklar och formateringsproblem som radlängd,\n avslutande blanksteg och indrag.', 'libtcmalloc-minimal4t64': ' Paketet gperftools, tidigare kallat google-perftools, innehåller verktyg\n för att förbättra och analysera prestandan hos C++-program. Detta är en\n del av paketet och innehåller en optimerad malloc med trådlokal cache.', 'libwin-hivex-perl': ' Perl-bindningar till libhivex, ett bibliotek för att läsa och skriva\n binära hive-filer från Windows-registret.\n .\n Paketet innehåller även hivexregedit, ett kommandoradsverktyg på låg nivå\n för att bearbeta och dumpa registerhives.', 'libgitlab-api-v4-perl': ' GitLab::API::v4 tillhandahåller ett en-till-en-gränssnitt till GitLab\n API v4. Detaljerad information om GitLabs API finns på\n http://doc.gitlab.com/ce/api/README.html.\n .\n Paketet innehåller även kommandoradsgränssnittet (CLI) gitlab-api-v4.', 'libpinyin15': ' libpinyin är en uppsättning centrala algoritmer för intelligenta,\n meningsbaserade kinesiska Pinyin-inmatningsmetoder.\n .\n Paketet tillhandahåller biblioteksfilerna.'}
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
  (ROOT/'DDTP-nonqt-review-204.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
