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

TEXT={'konqueror-data': ('Datafiler för Konqueror', 'Clarified architecture-independent data files.'), 'monitoring-plugins-basic': ('Insticksprogram för Nagios-kompatibla övervakningssystem (grundläggande)', 'Corrected the Nagios compound and preserved the exact plugin identifiers.'), 'caja-common': ('Filhanteraren Caja för MATE – gemensamma filer', 'Preserved the Caja name and clarified shared architecture-independent files.'), 'libmatemixer-common': ('Mixerbibliotek för MATE-skrivbordet – gemensamma filer', 'Standardized MATE desktop terminology.'), 'mate-screensaver-common': ('Skärmsläckare och skärmlås för MATE (gemensamma filer)', 'Clarified the description of default settings and desktop integration.'), 'marco-common': ('Liten GTK+-baserad fönsterhanterare för MATE (gemensamma filer)', 'Replaced the literal lightweight calque.'), 'mate-panel-common': ('Programstartare och dockningsfunktion för MATE (gemensamma filer)', 'Clarified the central role of MATE Panel.'), 'mate-power-manager-common': ('Energihanteringsverktyg för MATE-skrivbordet (gemensamma filer)', 'Clarified the session daemon and suspend-to-RAM terminology.')}
PINNED={'konqueror-data': ('20a6d5fe93ff45bc518c31290b9be261c566d3f73a85761581b1bf868dfc37de', '6c81ad60dcb0415628c3df930d021718b4cbdcb2b2ed9450af110eae9c661703'), 'monitoring-plugins-basic': ('aad2cecdf0620e4dde530fba6cef6576b394b105ca7226a51239ba88c9f30538', '43d9b9dcb64db8cecb40eccc87bb070f323fd4dcdd1b1eccc2ea0a596b2f8a4f'), 'caja-common': ('73ed52d37c049aea5f5637ecdfe0550fbbb38226eb637be631848887b62e52ef', '8357c50fc2756d85a6a530ecb840a719bca2b71152de25a439177f12bc67495f'), 'libmatemixer-common': ('f8c9e911c088e23e5678c9c87605b120aabb5d1301bf970493d1a4100d3b06f6', '3673a6c89759748d7b06b89e077e1d0e151d1c73b45131a6ed08fed04b6d2b6b'), 'mate-screensaver-common': ('7ab1090146586c9a07861760ce6bdf9edae843012bfa77824620dc25c09d0fe2', 'a38ffb888a28f1c3deff8ecb6aa1a19849a09b9b93e5b6a2325dd12da5210247'), 'marco-common': ('f00250cbf5820a89ad7511643ba24447d4c39581732aa9e8f25865435e6c1898', '2cc29e54bbb9d6c9c304462df51fc21ee43475d04c3105c6aea54a0d3cf0233b'), 'mate-panel-common': ('2f48612e9deb2c3dea0f4b0a7b912522d862e89983d19c46a642eecbf41771e7', 'f321470661e16589db2458d06198db2399c8ec3f12239ce52ef03c3bf479a7c2'), 'mate-power-manager-common': ('3a55a2f933501eeb4c163814febe5844c834c20063aa7975a660d3655a367d64', '724917c8732b8fbc6ca0194bb903dc593b41dfe0f33194fa64a812eefbff8e2c')}
REPLACEMENTS={'konqueror-data': [('datafilerna för Konqueror som är oberoende av\n arkitektur', 'de arkitekturoberoende datafilerna för Konqueror')], 'monitoring-plugins-basic': [('Nagios kompatibla', 'Nagios-kompatibla'), ('Icinga. Den innehåller', 'Icinga. Paketet innehåller')], 'caja-common': [('de filer som är gemensamma för alla arkitekturer', 'de arkitekturoberoende filerna')], 'libmatemixer-common': [('MATE Desktop', 'MATE-skrivbordet')], 'mate-screensaver-common': [('strävar efter enkla,\n rimliga och säkra standardinställningar samt god integration med', 'har som mål att erbjuda enkla, rimliga och\n säkra standardinställningar samt god integration med')], 'marco-common': [], 'mate-panel-common': [('en viktig del', 'en central del')], 'mate-power-manager-common': [('en sessionstjänst för MATE-skrivbordet', 'en bakgrundsprocess i sessionen för MATE-skrivbordet'), ('vänteläge till\n RAM, viloläge eller avstängning', 'vänteläge med innehållet kvar i RAM, viloläge eller avstängning'), ('MATE-\n skrivbordet', 'MATE-skrivbordet')]}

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
  (ROOT/'DDTP-nonqt-review-192.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
