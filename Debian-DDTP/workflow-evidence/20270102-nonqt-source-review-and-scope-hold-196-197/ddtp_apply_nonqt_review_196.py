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

TEXT={'libu2f-server0': ('C-bibliotek för U2F-serverkommunikation', 'Clarified U2F server and runtime library terminology.'), 'wireshark': ('Nätverkstrafikanalysator – grafiskt gränssnitt', 'Corrected title capitalization and punctuation; descriptive review only.'), 'libfreeradius3': ('Delat bibliotek för FreeRADIUS', 'Clarified the shared-library description and preserved identifiers.'), 'razor': ('Skräppostfilter med ett samarbetsbaserat filtreringsnätverk', 'Corrected Swedish countable nouns and identifier terminology.'), 'openocd': ('Felsökningsverktyg för inbyggda enheter med JTAG/SWD', 'Clarified descriptive hardware-debugging terminology without adding procedures.'), 'gnome-mines': ('Populärt pusselspel med minröjning för GNOME', 'Clarified the puzzle-game description.'), 'aide': ('Avancerad miljö för intrångsdetektering – dynamiskt länkad binärfil', 'Corrected the expansion of AIDE and message digest terminology.')}
PINNED={'libu2f-server0': ('dbad65315df9f0084ebf752f03d27349eb37afea9f53e7961b7439a3c830c378', '8aba0ab8ea469020a577795815caf21bd78e1b79ed11148bc247cca8268456ec'), 'wireshark': ('ed3321edee242bad389adf6dbc872319a073708295976482e15d8fa3928441ce', 'd755d0ef58584bd316515c992b1989cef9fd701d9ec6dbee6aaea49436ff14e9'), 'libfreeradius3': ('d1edb7797592bfcf7f9c914f95e62c894d9307fe2234ad241dd44e522a13a55c', 'e531f260535631a06d420e6d385a01c33f95d165d5d51add5409aaa29ca30082'), 'razor': ('9ea1de3a51f6c1c55d181440675c53a8d6f464f7c146a1a04ed609dd3ff82245', '492266f23fbec78ba57be9386e4add9b862e490ec6b90413c212b21f38c6f272'), 'openocd': ('72c4ccde15290b09f60680189011a2bad355a03318f7441de897645e9df26e3d', '7092c840d6ad645ecd834923cccff0a4af83cf400d23bce310d85d7ead078ad8'), 'gnome-mines': ('457fad8aa76af5ee29d6151c025dedca692fd5b9126ec510eb417f018d63b7fc', '5b11cf93d31ffccd55f016080edd7f394091d58548f68fdb0f56de59142363ae'), 'aide': ('b27a152eb14994c97a86de82192d5fd844b361eb373531a0ecd727daafd1da79', '494bdcc585e3ce9818ddd11320096fabb37d9f778507982fe2c608ae77878488')}
REPLACEMENTS={'libu2f-server0': [('Libu2f-server är ett paket för att göra Universal 2nd Factor (U2F)\n serverkommunikation och har funktionalitet för registrerings- och\n autentiseringsåtgärder.', 'Libu2f-server tillhandahåller funktioner för serverkommunikation, registrering\n och autentisering enligt Universal 2nd Factor (U2F).')], 'libfreeradius3': [('FreeRADIUS-projektens', 'FreeRADIUS-projektets')], 'razor': [('När en skräppost tas emot', 'När skräppost tas emot'), ('unik identifiering av', 'unik identifierare för')], 'openocd': [('inbyggd programmering och\n gränssnittstestning', 'programmering i systemet och\n gränsskanning')], 'aide': [('algoritmer för\n meddelandesammandrag', 'algoritmer för\n meddelandedigest')]}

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
  (ROOT/'DDTP-nonqt-review-196.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
