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

TEXT={'libopenr2-3': ('Bibliotek för samtalsetablering med MFC/R2 (telefoni)', 'Clarify call establishment and telephony signalling.'), 'libcork16': ('Enkelt, plattformsoberoende C-bibliotek som är lätt att bädda in', 'Correct cross-platform library and constrained-system terminology.'), 'libvolk-bin': ('Vektoroptimerade körningsverktyg', 'Retain tool identifiers and clarify SIMD vector operations.')}
PINNED={'libopenr2-3': ('0429414a5a7540d3d520b4016b3409ad6ed6e52e63e5bb6e6c8d3d501eca7a7c', '598bf702622e9eb5aad28a1b44b3a9573bad1a433da29bcbf8624e5e0b7e4efe'), 'libcork16': ('a4e7bab93328cf61a7d9c04ec26b8dea7311e42c6658b7ca056c96953f13baaa', '04470042b36b3fe8be30b645488019d1da6960195de0ad85546e877ac72e916d'), 'libvolk-bin': ('f3a0c0bf7270ef7bfcfeecca623f94a2f2c8d52ab477ea7a9d253eac65c42dd9', '8f0544b734929332d0c614e04417855eb1611c22dd24a20b6e54eda10cf81929')}
LONGS={'libopenr2-3': ' OpenR2 är ett bibliotek som implementerar MFC/R2-telefonisignalering över\n E1-linjer med DAHDI-telefonigränssnittet.\n .\n MFC/R2-protokollet är ett telefonisignalprotokoll som används i stor\n utsträckning i Latinamerika, Kina och Afrika och liknar ISDN-protokollen som\n finns i de flesta av Europa och Nordamerika.\n .\n Detta paket innehåller ett delat bibliotek som implementerar protokollet.\n .\n Asterisk PBX är ett exempel på ett telefoniprogram som använder biblioteket.', 'libcork16': ' Det hör ungefär till samma kategori som glib eller APR i C-världen, STL, POCO\n eller QtCore i C++-världen eller standardbiblioteken för dynamiska språk.\n .\n Varför behövs då ett nytt bibliotek när libcork har så många motsvarigheter?\n Inget av C++-alternativen är riktigt tillämpligt här. Inget av C-alternativen\n fungerar heller, eftersom ett av huvudmålen är ett mycket modulärt bibliotek\n som är användbart i resursbegränsade system. Förhoppningsvis framgår det hur\n biblioteket fyller en egen, intressant nisch.\n .\n Detta paket innehåller delade bibliotek.', 'libvolk-bin': ' Vector-Optimized Library of Kernels är utformad för att hjälpa applikationer\n att arbeta med processorns SIMD-instruktionsuppsättningar. Dessa är mycket kraftfulla\n vektoroperationer som kan ge signalbehandling en kraftig prestandaökning.\n .\n Detta paket innehåller: verktyget volk_profile för att anpassa inställningar för\n systemet; volk_modtool för att skapa nya optimerade moduler; och\n volk-config-info för att visa inställningar.'}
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
  (ROOT/'DDTP-nonqt-review-327.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
