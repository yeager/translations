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

TEXT={'texlive': ('TeX Live: Ett urval av TeX Live-paket', 'Align title punctuation with the source.'), 'ack': ('Grep-liknande program för stora källkodsträd', 'Clarify the proportion of grep uses and Swedish percent spacing.'), 'displaycal': ('Grafiskt användargränssnitt för Argyll CMS.', 'Align title punctuation with the source.')}
PINNED={'texlive': ('f5847444ff99818cd5a75d291248efb4eb84ab9ebf9662601cde4611498fc968', '36af683257db8783a09cd122047251940a8d1b69ec78e959b7c4b1ffe06eaabd'), 'ack': ('c319b995d4fa051d6e834a8ae167ba2c182f7b44eb4d6b5fa141f57882966281', 'e7fa16d57b4af9d2cbd37f64ae5720d51a76085da95688f21476221f0ea8cec9'), 'displaycal': ('e79ae5d348e0d9660e6ec20d0e9cc2fbb8afcfcf50ac9009bb39ec6e441173c8', '3f1462a14cd315f5c3f3daab26b9b1a442b4b48b784df8c3c2532d4209b61391')}
LONGS={'texlive': ' TeX Live-programdistributionen erbjuder ett komplett TeX-system. Den omfattar\n program för typesättning, förhandsgranskning och utskrift av TeX-dokument på\n många olika språk, samt en stor samling TeX-makron och teckensnittsbibliotek.\n Detta metapaket innehåller ett lämpligt urval av TeX Live-paketen som bör\n räcka för\n de vanligaste uppgifterna. Distributionen innehåller också omfattande allmän\n dokumentation om TeX, samt dokumentation som medföljer de inkluderade\n programpaketen.', 'ack': ' Ack är utformat som ett alternativ till grep i 99 % av fallen.\n ack är intelligent när det gäller vilka filer det söker efter. Det känner till\n vissa filtyper, baserat på både filändelsen och, i vissa fall, filens\n innehåll.\n .\n Ack ignorerar säkerhetskopior och filer under CVS- och .svn-kataloger. Det\n markerar också träffar så att du kan se var träffen fanns. Ack använder\n reguljära uttryck i Perl.', 'displaycal': ' Kalibrerar och karakteriserar bildskärmar med hjälp av en hårdvarusensor som\n drivs av färghanteringssystemet med öppen källkod Argyll CMS. Stöder\n installationer med flera bildskärmar och en rad olika inställningar, såsom\n anpassningsbar vitpunkt, luminans, svartnivå, tonresponskurva samt skapande av\n matris- och uppslagstabell-ICC-profiler med valfri färgskalekartläggning.\n Kalibreringar och profiler kan verifieras genom mätningar, och profiler kan\n installeras för att göra dem tillgängliga för program med färghantering.\n Profilinstallation kan använda Argyll CMS, Oyranos och/eller\n GNOME Color Manager om tillgängligt, för flexibel integration.'}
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
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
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
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
     assert row
     existing=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     assert not existing or existing[0]=='superseded',(name,existing and existing[0])
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).rowcount==1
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
  (ROOT/'DDTP-nonqt-review-320.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
