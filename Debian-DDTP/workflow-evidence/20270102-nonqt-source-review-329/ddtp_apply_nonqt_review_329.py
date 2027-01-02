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

TEXT={'kdeedu-kvtml-data': ('KVTML-filer för KDE Edu-program', 'Correct KDE education compounds.'), 'libstroke0': ('Bibliotek för musgester – körningsfiler', 'Use mouse gesture terminology.'), 'libyaz5': ('Verktygslåda för Z39.50/SRW/SRU (bibliotek)', 'Retain library names and protocol identifiers.'), 'kshisen': ('Solitärspelet Shisen-Sho', 'Correct tile and solitaire terminology.'), 'libecore-input1': ('Ecore-funktioner för inmatningsenheter', 'Clarify timers, selections and event loops.'), 'kget': ('Nedladdningshanterare', 'Correct download manager terminology.'), 'vdirsyncer': ('Synkronisera kalendrar och kontakter', 'Clarify synchronization between storage locations.'), 'libdeviceinfo0': ('Bibliotek för Lomiri för att upptäcka och konfigurera enheter', 'Use natural Swedish device configuration wording.'), 'smem': ('Verktyg för minnesrapportering', 'Clarify proportional set size and memory reports.')}
PINNED={'kdeedu-kvtml-data': ('c0504f667294e6ac6a7676df8fe6a909adc48e877c92dab5e47cc382212d234b', '32b0cb20591349bf0f99599a0a067fa4063fea1c2931144506918a7978ac78c4'), 'libstroke0': ('5537c548278d1c633ebabb74e7fe75ab839e52503c45d49fc98d72590a077eef', '4c37d9ce1f07b1a3f3c12c5ecef05bfe9271c220723f27dbee9133d47c447c9f'), 'libyaz5': ('8ad17c5ae2e6d73d49ba773c9b0d328e4b2481758f78617c210d9ffc0f35e99a', '6281db906fe04724e6bf794397535e6b5e157221f6b2db264683ecc7d91cc8f9'), 'kshisen': ('ddfec8cfd90ee76115658eecb0045b3760062232493175554ca727bdd331e0f7', '8af724352b5131381cf264a0ef098cc234078056f7274ce531bcd2d22a23dc06'), 'libecore-input1': ('736da8b521d6d880dd18e1787d8260b776ae3b0e400975a8d110c8b62bd3c045', '9f93885a53526f3c08278e98231bd13d705daaa1fb9a3cf69d2bba708b63b860'), 'kget': ('589a3b79e695dd2f7f9bb5e3f8017fd8d568058e5f8ebfcb2ffa0ede72cc55f6', '46b3aba1af4b6e22b19181c64fe6ba7fb90ca8456fa703c75148e48315171dd8'), 'vdirsyncer': ('413c0e99fb1cfbafdb9d78d07299f1dd761bbc21a5f64916f67fd2635774664b', '67adbe5a8d8c51c06f07d0d99867b73eb4669597d86068b2d6b9e4d6614d8825'), 'libdeviceinfo0': ('7e6e0ba300ed6b9efc4058ee7ae37b0d05cf0eafecacad345fab052c6b80ce81', 'd0985dc5cd1c8791bfa75b27dfc906851c5d9214f7a2d790c2f73288a10b747c'), 'smem': ('30d9114e5bf6c461d017e6a66752e1bac2686a79af5138cd6f65f2f8e1c1d8da', '61f0db99bb3c68489d4590153f3b62a3b2135b18a37d72541c76d44a759382e9')}
LONGS={'kdeedu-kvtml-data': ' Paketet innehåller KVTML-filer för flera KDE Edu-program, såsom KAnagram,\n KHangman och KWordQuiz.\n .\n Paketet är en del av KDE:s utbildningsmodul.', 'libstroke0': ' libstroke är ett bibliotek med ett gränssnitt för musgester. Musgester är\n rörelser med musen som ett program kan tolka som kommandon. De är vanliga\n i CAD-program som gEDA och Mentor Graphics. fvwm kan använda musgester\n för att utlösa vissa åtgärder, precis som vid knappklick.', 'libyaz5': ' YAZ är en verktygslåda för utveckling av klient- och serverprogramvara byggd\n kring standarden ANSI Z39.50 (ISO 23950) för informationssökning.\n .\n YAZ stöder Z39.50-2003 (version 3), SRU-versionerna 1.1 till 2.0 och\n branschstandarden ZOOM-API:et för Z39.50.\n .\n Detta paket tillhandahåller biblioteken yaz, yaz-icu och yaz-server.', 'kshisen': ' KShisen är ett Shisen-Sho-spel där spelaren tar bort angränsande par av Mahjongg-brickor för att rensa brädet.\n .\n Paketet är en del av KDE:s spelmodul.', 'libecore-input1': ' Ecore är ett bibliotek för bekvämlighetsfunktioner. Det ger abstraktioner för\n hantering av tidtagare, markeringar, Xdnd, händelseslingor, och mycket mer. Mycket av\n Ecores funktionalitet implementeras i externa moduler.\n .\n Detta är en del av Enlightenment Foundation Libraries (EFL).\n .\n Paketet innehåller Ecore-modulen för inmatningsenheter.', 'kget': ' KGet är en avancerad nedladdningshanterare med stöd för Metalink och\n BitTorrent. Nedladdningar läggs till i listan, där de kan pausas, köas eller\n schemaläggas senare.\n .\n Detta paket ingår i KDE:s nätverksmodul.', 'vdirsyncer': ' Vdirsyncer synkroniserar dina kalendrar och adressböcker mellan två\n lagringsplatser. Det vanligaste syftet är att synkronisera en\n CalDAV/CardDAV-server med en lokal katalog eller fil. De lokala data kan sedan\n nås via en mängd olika program som inte behöver hantera\n synkroniseringen med en server.\n .\n Det syftar till att vara för CalDAV och CardDAV vad OfflineIMAP är för IMAP.', 'libdeviceinfo0': ' Lomiri Operating Environment är ett anpassningsbart skal för användning på\n telefoner, surfplattor och stationära datorer.\n .\n Paketet tillhandahåller ett bibliotek för att upptäcka och konfigurera\n enheter.', 'smem': ' Verktyg som kan ge många rapporter om minnesanvändning på Linuxsystem. Till\n skillnad från befintliga verktyg kan smem rapportera proportionell minnesstorlek\n (PSS) som är en mer meningsfull representation av mängden minne som\n används av bibliotek och program i ett virtuellt minnessystem.\n .\n Detta paket innehåller huvudverktyg som också kan behandla data som samlats in\n av smemcap.'}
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
  (ROOT/'DDTP-nonqt-review-329.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
