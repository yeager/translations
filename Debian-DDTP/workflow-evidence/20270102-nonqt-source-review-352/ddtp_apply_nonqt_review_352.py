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

TEXT={'libkgantt-l10n': ('Bibliotek för att skapa Gantt-diagram – översättningar', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'screenfetch': ('Bash-verktyg för systeminformation i skärmbilder', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'qjackctl': ('Användargränssnitt för att styra ljudservern JACK', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libio-socket-timeout-perl': ('IO::Socket med tidsgräns för läsning och skrivning', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'virtinst': ('Övergångspaket för virt-install', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libkpim6itinerary6': ('Bibliotek för resebokningsinformation', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libkpim6pkpass6': ('Bibliotek för att läsa Apple Wallet-pass', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'libkgantt-l10n': ('12341ee20b41dfdc88f2a64c70ab9e5d446d8d03bfdc276b5afb65665ead6326', '2ed6d17d6bb2487bbfc24d6af3347bcaa656578f56adae398ac81c5101068bd6'), 'screenfetch': ('f746457a46fa383cb00cd5df6c4d00e707a1d697c5dcb1ac8b4532da7cf051b9', '319d27dbc9f69d676fd6ce904a71cb69c603fec5ed5f4401ddc451dd2ab5b2f4'), 'qjackctl': ('3c4dff5facc3b0e8e2fd0fcf503434193196ce0ad58bc0e4afdfa317c927fd51', '07631d6ba3181d886a0b297db03b4ec40cacf47f3edfaefc27ff087758c74788'), 'libio-socket-timeout-perl': ('e3ad52f7b362211450ca6fe400e032778291f71c4f73bd0e7a2836ed1d9bbffd', 'e2529fa13f652255cea598b7e39b849ecd7d88b252a76115cc4440f85fb2d56b'), 'virtinst': ('79d406edcf842e9282314b93814e356484045be5744e7b7df7b8fe9c7c9573da', 'c9e1744afd6d66e31a4b26af3e35f1492cea5e2cd68bf5389513e8b7ef06c546'), 'libkpim6itinerary6': ('d492aee49329465dc753cdd8f4e2ffde906ea9c320e6854a4a650fe02a5c1069', '47ecf49a6d332ee59298f73ac080edd6f20503a0682ceaa2ddc3246d3ed1622c'), 'libkpim6pkpass6': ('89f002497c41914d619d782a58bd6ef530d8622bf13429071b15f96d6bf78abd', 'd27b90e531abf5bcc2d939408091ea7290e4e9f26cbafb2af952681c7f3ec878')}
LONGS={'libkgantt-l10n': ' Gantt-diagram är stapeldiagram som visar projektens tidsplaner. KD Gantt\n tillhandahåller en modul för att implementera ODF Gantt-diagram i Qt-baserade\n program.\n .\n Detta paket innehåller översättningar.', 'screenfetch': ' screenFetch är ett Bash-skript som kan visa terminaltemainformation och\n distributionslogotyper i ASCII, sådant som ofta syns i skärmbilder.\n .\n Det identifierar automatiskt din distribution och visar dess logotyp i ASCII\n med användbar information till höger. Det finns alternativ för att utelämna\n ASCII-bilden, ange färger, ta en skärmbild när informationen visas och anpassa\n skärmbildskommandot.', 'qjackctl': ' Qjackctl erbjuder ett användargränssnitt för att styra demonen för ljudservern\n JACK. Det fungerar samtidigt som kopplingspanel och övervakningsverktyg för\n JACK.', 'libio-socket-timeout-perl': ' IO::Socket gör det möjligt att ange en tidsgräns för uttaget, men den används\n bara vid anslutning och inte vid läsning eller skrivning.\n .\n IO::Socket::Timeout gör det möjligt att ange en tidsgräns för läsning och\n skrivning på en IO::Socket-instans eller på instanser av moduler under\n IO::Socket::, till exempel IO::Socket::INET.', 'virtinst': ' Detta är ett övergångspaket för migrering till virt-install.\n .\n Det kan säkert tas bort efter uppgraderingen.', 'libkpim6itinerary6': ' Detta bibliotek tillhandahåller ett API för systemet för datamodellering och\n extraktion av resebokningsinformation.', 'libkpim6pkpass6': ' Detta bibliotek tillhandahåller ett API för läsning av Apple Wallet-pass.'}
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
  (ROOT/'DDTP-nonqt-review-352.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
