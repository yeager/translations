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

TEXT={'libldm-1.0-0t64': ('Bibliotek för hantering av dynamiska diskar i Microsoft Windows', 'Corrected Windows dynamic disks and device-mapper terminology.'), 'libxcomp3t64': ('Kompressionsbibliotek för NX', 'Clarified X11 compression and network performance.'), 'apt-dater-host': ('Hjälpprogram för värdar i apt-dater', 'Clarified managed host and update terminology.'), 'elpa-yaml-mode': ('Emacs-huvudläge för YAML-filer', 'Corrected major mode and indentation wording.'), 'libjaxen-java': ('Java-motor för XPath', 'Clarified XPath evaluation across object models.'), 'libsys-meminfo-perl': ('Modul för att hämta mängden ledigt och använt fysiskt minne', 'Clarified physical and swap memory reporting.'), 'r-cran-estimability': ('Verktyg för att bedöma skattbarheten hos linjära prediktioner', 'Corrected estimability and regression coefficient terminology.'), 'vim-addon-manager': ('Hanterare för tillägg till Vim-redigeraren', 'Clarified per-user and system-wide Vim addon management.')}
PINNED={'libldm-1.0-0t64': ('77e3be49f63c05345867b1f086a2c267d6b213f196995764305c46458e7aee30', 'e678cb4a227dbb36abbc1ffb95654c88f34082e4a53e9ba924160f01f0637406'), 'libxcomp3t64': ('72662801b2bd900bee2ea21459fcf3c60de0c9018b6411ee20218f4af70fc863', 'fe32c9aa1ba0ce6b37b9d093b1b1e999bec872ae11df7d76039d863d1e865b91'), 'apt-dater-host': ('c10f47244c3245b316903047d8fe1066f9333b9ecba28e1cc7fd4400bc2fbba1', '1ad9013ec0a86d8af0c1e370553f506c16a945516a586a1fbf28815dc018a92c'), 'elpa-yaml-mode': ('c756a182121661b1ae71eda2ed4a0b8c0f3d3011515da30792b96da26157b98e', 'b06a72422bb23b23efdbccccaad49ff938a28ce26dd14e379e6c4959992273b1'), 'libjaxen-java': ('a6435d9adc2ab02096ffb92868cb2a13e88fb085a5fc972bfeca75608897322f', 'e20b9ce703b4384f2f7376c7048bcee7021b79eec5bb9ba6fa8970e926111f5b'), 'libsys-meminfo-perl': ('ab4860bb901c20711c569c9bda212b790fb276c5cbfe3f50caf0743a4ddf5b80', '42ad51ef9778631a3e3eebc1ad4a310c33da19c12dfce3b07e239762e96174f0'), 'r-cran-estimability': ('929b864c6b9a92d8edcfb8f02b839fd8b33f8e7de668f358e82f84cdc6dff23a', 'af69c788f09b32155135ce70b6b5cee95dd64cec6b4f55b28bf2e97ff05ceb6d'), 'vim-addon-manager': ('778db9f08af1c33b0a724683aabf490b9e5f6dc571b44884e99a0334e6f80bee', '8cd210a367e726ac912e7991b6e9ce85cb408d2d86b15920a4205132ef5e19da')}
LONGS={'libldm-1.0-0t64': ' libldm är ett bibliotek för att hantera dynamiska diskar i Microsoft\n Windows som använder Microsofts LDM-metadata. Det kan undersöka dem och\n även skapa och ta bort device-mapper-blockenheter som kan monteras.', 'libxcomp3t64': ' NX är en programvarusvit som ger mycket effektiv komprimering av\n X11-protokollet. Det ökar prestandan när X-program används över ett\n nätverk, särskilt ett långsamt sådant.\n .\n Detta paket tillhandahåller komprimeringsbiblioteket.', 'apt-dater-host': ' apt-dater tillhandahåller ett lättanvänt ncurses-gränssnitt för att\n hantera paketuppdateringar på ett stort antal fjärrvärdar via SSH. Det\n stöder hanterade värdar med Debian samt system baserade på openSUSE och\n CentOS.\n .\n Detta paket tillhandahåller hjälpprogrammet för apt-dater. Det måste\n installeras på varje värd som hanteras av apt-dater.', 'elpa-yaml-mode': ' Detta paket tillhandahåller ett huvudläge i Emacs för redigering av\n filer i YAML-format. Det har syntaxmarkering och automatisk indragning.', 'libjaxen-java': ' jaxen är ett allmänt verktyg för att traversera objektmodeller och kan\n utvärdera XPath-uttryck i flera modeller. De som stöds för närvarande är\n dom4j, JDOM, DOM och XOM.', 'libsys-meminfo-perl': ' Sys::MemInfo är en Perl-modul som returnerar den totala mängden ledigt\n och använt fysiskt minne samt växlingsutrymme. Den finns för de flesta\n större operativsystemen.', 'r-cran-estimability': " Tillhandahåller verktyg för att avgöra skattbarheten hos linjära\n funktioner av regressionskoefficienter och metoder för 'epredict' som\n hanterar icke-skattbara fall korrekt. Teorin om skattbarhet behandlas i\n många läroböcker om linjära modeller, bland annat kapitel 3 i Monahan,\n JF (2008), A Primer on Linear Models, Chapman and Hall\n (ISBN 978-1-4200-6201-4).", 'vim-addon-manager': ' vim-addon-manager är ett verktyg för att hantera tillägg till\n Vim-redigeraren.\n .\n Med kommandoradsverktyget vim-addons kan användaren lista installerade\n tillägg som är registrerade i tilläggsregistret för Vim och installera\n eller avinstallera vart och ett i sin egen konfigurationskatalog\n (~/.vim). Systemadministratören kan göra motsvarande ändringar för alla\n systemanvändare.\n .\n Det går också att åsidosätta de tillägg som aktiveras som standard på\n systemet så att de inte aktiveras för den aktuella användaren.'}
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
  (ROOT/'DDTP-nonqt-review-224.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
