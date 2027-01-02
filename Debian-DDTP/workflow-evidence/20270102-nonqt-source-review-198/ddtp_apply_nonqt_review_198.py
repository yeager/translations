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

TEXT={'openipmi': ('Intelligent Platform Management Interface (IPMI) för servrar', 'Preserved the IPMI name and clarified the interface description.'), 'nethogs': ('Nätverksövervakare för bandbredd per process', 'Corrected the title and clarified per-process bandwidth reporting.'), 'apache2-suexec-pristine': ('Apache HTTP Server: standardprogrammet suexec för mod_suexec', 'Clarified the helper program and preserved the package names and paths.'), 'iputils-tracepath': ('Verktyg för att spåra nätverksvägen till en fjärrvärd', 'Clarified path MTU terminology; descriptive review only.'), 'zoneminder': ('Säkerhets- och övervakningslösning för videokameror', 'Corrected the Swedish description of camera monitoring and supported uses.'), 'privoxy': ('HTTP-proxy för ökad integritet', 'Clarified the proxy description and retained product names.'), 'python3-yubico': ('Python 3-bibliotek för kommunikation med Yubico YubiKeys', 'Clarified descriptive authentication-token terminology.')}
PINNED={'openipmi': ('444ad7586632737dcb2e3147059edd773a15eaa0f240fa85558e9a6ff33fe832', '4e115001dfa1d3b761c1d649f3fcd62d04350d8da33225afcebffb2dae97f9be'), 'nethogs': ('a0d80b9f80ec5886506b3ca177ce8900371aaa7df98e4eaf65f13c4af279ebdf', '122114597a3210b980e52f7ab20d7c9814236de1f1e846d5da9ef6d3aec0083f'), 'apache2-suexec-pristine': ('263505d1ca3cb738bed0c2c00132e79bad64422937743fff67b1b0e45f237423', 'c3d68e2968f5298e45b817bbb47ce0a6ec54b150d0c013c0de4e574d1f285cf1'), 'iputils-tracepath': ('d1f9e1f1d0efa353a4f05a52faaf3cb23250c780dd03209a1f652b077d8caedb', '1a374f575bfff4f42e5fee013c6dc990c363399bf8ac2bea86a5395ff871959c'), 'zoneminder': ('8d841d67c38c9c0840bf9e842b42475a50b4a3d697038e547b9e592b64419ca6', '32f1c045040e1acc5a41c5089a3fe0959706bee03d414cc3212fdac8bdc53dec'), 'privoxy': ('6b852e12e79d195d4275266e69158076c7ec1a25f6278cbedaa8ad47ad6b9793', 'b95294b0256bee08c6855dca070b889701d4f65f470b96572d1a3d34d4113ef3'), 'python3-yubico': ('8ca3c7082a2946585dd2c2d5d9901e54f900cc3682a812a6c5a9c5460840014b', '569a1ab89c15514b7af68b96fc19b5b99b2a0c09d38779d833e4aac6012c595f')}
REPLACEMENTS={'nethogs': [('Istället för att dela\n upp trafiken', 'I stället för att dela upp trafiken')], 'apache2-suexec-pristine': [('standardprogrammet suexec helper', 'hjälpprogrammet suexec'), ('dokumentroot', 'dokumentrot'), ('userdir suffixen', 'userdir-suffixet')], 'iputils-tracepath': [('MTU för sökvägen', 'sökvägens MTU')], 'privoxy': [('Privoxy har applikationer för\n både fristående system och nätverk med flera användare.', 'Privoxy kan användas både i fristående system och i nätverk med flera användare.')], 'python3-yubico': [('Python3-bibliotek för interaktion med YubiKeys', 'Python 3-bibliotek för kommunikation med YubiKeys'), ('Vanliga användningsområden är\n att upptäcka, konfigurera (anpassa) eller utfärda utmaningssvar till YubiKeys.', 'Det kan identifiera och konfigurera YubiKeys samt hantera svar på utmaningar.')]}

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
   if name=='zoneminder':
    import textwrap
    paras=long.split('\n .\n')
    assert len(paras)==1
    paras[0]=textwrap.fill('ZoneMinder är avsett för videosäkerhet och videoövervakning med en eller flera kameror, exempelvis vid kameraövervakning (CCTV) i företag och hem för att förebygga stöld eller övervaka barn, familjemedlemmar och bostäder. Det stöder insamling, analys, inspelning och övervakning av videodata från en eller flera video- eller nätverkskameror anslutna till ett Linux-system. ZoneMinder stöder också webbaserad och halvautomatisk styrning av kameror med panorering, lutning och zoom (Pan/Tilt/Zoom) via olika protokoll. Det kan användas för kommersiell och professionell videoövervakning och integreras i hemautomationssystem via X.10 eller andra protokoll.',79,initial_indent=' ',subsequent_indent=' ')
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
  (ROOT/'DDTP-nonqt-review-198.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
