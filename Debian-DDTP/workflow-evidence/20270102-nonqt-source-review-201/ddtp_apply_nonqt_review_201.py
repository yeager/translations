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

TEXT={'ydotool': ('Automatiseringsverktyg för Linux kommandorad – CLI', 'Clarified descriptive client and daemon terminology.'), 'libproguard-java': ('Bibliotek för krympning, optimering och obfuskering av Java-klassfiler', 'Corrected Java class-file and JAR terminology.'), 'libacsccid1': ('PC/SC-drivrutin för ACS USB CCID-smartkortläsare', 'Clarified the descriptive smart-card driver wording.'), 'liboobs-1-5': ('GObject-baserat gränssnitt till system-tools-backends – delat bibliotek', 'Preserved the system-tools-backends name and clarified abstraction.'), 'proguard-cli': ('Verktyg för krympning, optimering och obfuskering av Java-klassfiler – CLI', 'Corrected Java class-file and JAR terminology.'), 'sngrep': ('Ncurses-visare för SIP-meddelandeflöden', 'Clarified the descriptive SIP flow-viewer terminology.'), 'digikam': ('Program för hantering av digitala foton för KDE', 'Corrected descriptive photo-management wording and the digiKam name.'), 'libreoffice-l10n-pl': ('Kontorssvit – polskt språkpaket', 'Corrected office-suite and language-package terminology.')}
PINNED={'ydotool': ('082a5bc725d4947f9c38311981cf91f7edc4b4f9d31be279d4fb9ea06ff7643e', 'e77d4ca91b53f821087ada88d08008dcb7645d38afe908460fce2289cd2f04db'), 'libproguard-java': ('4b8bdda875761407176671a215ae9b6bf20bd3a0bdfd3ad5420d0f619a88b894', '7047a9ae591b789a5791a636bd221c4969407f05d677599f04c6db173d5a53bb'), 'libacsccid1': ('efb98af8d25f78586a2f2c84a5ec45f0bb51a6812cfe087d3a2dee51d7f7b916', '0e7d38286a0ef2dd28fbf6f6127d053fc43fc330bae788450b95e89e8f0a47cd'), 'liboobs-1-5': ('31c83a2bd1fa6436e696ed5a14989e2b5bd5f2537a1ece5db5d6a0497d972da9', '4db817f5a8d05790fe22615675ab255c0cbfc7788f4595b95dd1dd40e3dec8f0'), 'proguard-cli': ('9f7c51dd72396ceafca5d5992fed93e7d329f15357dc43ed6b0716caf5622fda', '8eb202938cf86769a8acc219d2a7a382154beb2c273f11444e26f53371559d54'), 'sngrep': ('0742a13a53e699283b459992ae739f79c75f64c3fcfd5f03b1585eee256eee6b', 'c7e9ff792d2aa3b8bb8fb6dd44972e06439eafae8fa352c2f4f59e8a201eff4f'), 'digikam': ('9f7794de52f88a674a00118772ff00a5a3bf3f6af2ee16346cf167bef908ea6d', '03e75f3693d1b70daa78f4d0702d82e7c1ccea19c368ea99051b11ffd42fb30d'), 'libreoffice-l10n-pl': ('ca0e568e05f15ec126576c69a5fec162abdf42831660ab1a5f065fba73fc91aa', 'ca2b9cac74972dde1782716354bbe160cfcf75b6e5d2256a5c63fa4cc27db200')}
REPLACEMENTS={'ydotool': [('Generiskt automatiseringsverktyg för Linux-kommandoraden', 'Allmänt automatiseringsverktyg för Linux kommandorad')], 'libproguard-java': [('gratis Java- klass- fil krympare, optimizer och obfuscator', 'fritt verktyg för krympning, optimering och obfuskering av Java-klassfiler'), ('De resulterande burkarna är mindre och svårare att vända-\n engineer.', 'De resulterande JAR-filerna blir mindre och svårare att baklängeskonstruera.'), ('Proguard Java', 'ProGuard Java')], 'libacsccid1': [('Det här paket behövs', 'Det här paketet behövs')], 'liboobs-1-5': [('systemverktygsbackends', 'system-tools-backends'), ('Det är helt abstrakt av kommunikations- och\n autentiseringsdetaljer', 'Det döljer detaljerna kring kommunikation och autentisering')], 'proguard-cli': [('gratis Java- klass- fil krympare, optimizer och obfuscator', 'fritt verktyg för krympning, optimering och obfuskering av Java-klassfiler'), ('De resulterande burkarna är mindre och svårare att vända-\n engineer.', 'De resulterande JAR-filerna blir mindre och svårare att baklängeskonstruera.'), ('kommandoraden Proguard', 'kommandoradsverktyget ProGuard')], 'sngrep': [('SIP-meddelanden grupperade efter samtals-ID i flödesdiagram', 'SIP-meddelanden i flödesdiagram, grupperade efter Call-Id'), ('offline-pcap-visare eller online-inspelare', 'visare för inspelade pcap-filer eller för direkttagning')], 'digikam': [('Program för hantering av digitala foton', 'Ett program för hantering av digitala foton'), ('ett enkelt gränssnitt som gör det enkelt att', 'ett gränssnitt som förenklar att')], 'libreoffice-l10n-pl': [('en fullfjädrad kontors produktivitet svit', 'en fullfjädrad kontorssvit'), ('en nära\n drop-in ersättning', 'en nästan direkt\n ersättning')]}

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
  (ROOT/'DDTP-nonqt-review-201.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
