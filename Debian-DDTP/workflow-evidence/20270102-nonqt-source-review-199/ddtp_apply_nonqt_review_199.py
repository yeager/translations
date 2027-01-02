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

TEXT={'libhttp-cookiejar-perl': ('Enkelt cookielager för HTTP-användaragenter', 'Clarified cookie storage terminology and grammatical agreement.'), 'tinyproxy-bin': ('Resurssnål HTTP-proxy utan cache, med valfri anonymisering (endast körfil)', 'Clarified resource usage and HTTP terminology.'), 'libpcap0.8-dev': ('Utvecklingsbibliotek och headerfiler för libpcap0.8t64', 'Corrected network monitoring and debugging terminology.'), 'arpwatch': ('Aktivitetsövervakare för Ethernet/FDDI-stationer', 'Clarified address-change terminology.'), 'python3-pyproject-hooks': ('Verktyg för att anropa byggkrokar i pyproject.toml', 'Clarified build-backend and frontend terminology.'), 'libminiupnpc21': ('Resurssnålt bibliotek för UPnP IGD-klienter', 'Corrected home router and library footprint terminology.'), 'pacemaker': ('Resursförvaltare för kluster', 'Clarified resource colocation and ordering terminology.'), 'evtest': ('Verktyg för övervakning av Linux-inmatningsenheter', 'Corrected keymap terminology and preserved program identifiers.')}
PINNED={'libhttp-cookiejar-perl': ('4fa5d1b0226fb8f93577ad933a6dd6c785381836a06c6ee25e75c01977b6247c', '19ede4397fcab61b5e159f1e028b0c11b98b2e6b2a2fa28c9e9ebb3279ae8f46'), 'tinyproxy-bin': ('7060863ce13291e883b631502a9c41f9252577924201b2cf12d37a0af8913253', '9422fd407b51e65b0a38b1ca7ca8728b7fbec08f413c45d9ab4d0ac5b1395849'), 'libpcap0.8-dev': ('745d021b4679a50615e8eb3c97c2f72a802075ba34d2af41c8f42c46b5665ab0', 'af54d08789be912e246d384fdc6e22e1c3d679febfe129c5ba334a091e1bdf1e'), 'arpwatch': ('fa6b13df8b6593b99550e1a0b52c7c03fb666d9653d8febe9d43b64be28c823f', '8b001265445c55fdacbf4b59862171ffe5511446bbe31643130ee4251f823e9d'), 'python3-pyproject-hooks': ('d1a018141bab48d9d799d9ae08b973a872d78ee0aa7c55d566f7d5a10e1221b6', '51984f9c07d6665c30f39b4f4c01f1f4929f32e329baa99183667454b1f16e21'), 'libminiupnpc21': ('bb6e1e294767b446951c3353108361b4c24775f54f19b651b51a9d3e8815966f', 'f519a7c4424a4362a4021fc8f40c6edf6b3a4019f04aab34a65733cf4db4f7ec'), 'pacemaker': ('641453480642b5f5b59196d891e09b27bd01c999dde9a1f19ba26f2e9079e6d7', '67da42703e180593ae1686bf67daf48376082953d56e94ad1f9473d4dec8f257'), 'evtest': ('f8104c472d15556cb8eaf973f2dd87f610303d3eeadcbcaa237a238d39332511', '07509219326d5898b658958b1878cad089abfb326d1a3bcb25433980246ba874')}
REPLACEMENTS={'libhttp-cookiejar-perl': [('HTTP::CookieJar implementerar en minimalistisk HTTP-användaragent-cookieburk i\n enlighet med', 'HTTP::CookieJar implementerar ett enkelt cookielager för HTTP-användaragenter\n i enlighet med'), ('det vanligt förekommande modulen', 'den vanliga modulen'), ('den\n här modul', 'den här modulen')], 'tinyproxy-bin': [('mycket lätt på systemresurser', 'har ett mycket litet resursbehov'), ('undantag per header', 'undantag per HTTP-huvud')], 'libpcap0.8-dev': [('Headers, statiska bibliotek', 'Headerfiler, statiska bibliotek'), ('en bärbar ram', 'ett plattformsoberoende ramverk'), ('nätavlusning', 'felsökning av nätverk')], 'arpwatch': [('Ethernet MAC-adresser', 'Ethernet-MAC-adresser'), ('ny station/aktivitet, flip-flops,', 'nya stationer eller aktiviteter, växlingar mellan adresser,')], 'python3-pyproject-hooks': [('ett låg nivåbibliotek', 'ett lågnivåbibliotek'), ('andra "build frontends"', 'andra bygggränssnitt'), ('"build backends"', 'byggbakändar')], 'libminiupnpc21': [('hemannonser/kabel routers', 'ADSL- och kabelroutrar i hemmet'), ('med minsta möjliga\n fotavtryck', 'med minsta möjliga resursbehov')], 'pacemaker': [('(colocation, beställning)', '(samlokalisering, ordningsföljd)')], 'evtest': [('musknappars bindningar', 'musknapparnas funktioner'), ('tangentbordskartor', 'tangentbordslayouter')]}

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
  (ROOT/'DDTP-nonqt-review-199.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
