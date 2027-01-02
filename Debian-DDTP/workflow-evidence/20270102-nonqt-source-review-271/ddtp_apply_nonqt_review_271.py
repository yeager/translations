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

TEXT={'elpa-racket-mode': ('Emacs-stöd för redigering och körning av Racket-kod', 'Corrected Emacs mode terminology.'), 'libmariadbd19t64': ('MariaDB inbäddad databas, delat bibliotek', 'Corrected multi-user SQL wording.'), 'prrte-common': ('PMix referenskörtidsmiljö – gemensamma filer', 'Clarified runtime environment files.'), 'wxpython-tools': ('Verktyg från wxPython-distributionen', 'Corrected wxPython component wording.'), 'libmojolicious-plugin-renderfile-perl': ('Hjälpfunktion för ”render_file” i Mojolicious', 'Clarified streaming without loading into memory.'), 'libreoffice-core-nogui': ('Kontorsprogramsvit – arkitekturberoende filer (variant utan GUI)', 'Corrected office suite terminology.'), 'acpitool': ('ACPI-klient för kommandoraden', 'Corrected laptop user and sleep wording.'), 'libperl6-export-perl': ('Implementation av Perl 6-egenskapen ”is export(...)”', 'Clarified export traits.')}
PINNED={'elpa-racket-mode': ('c84ad46d06bc9d1ec9b10eee05070ed2959ec8941fce3df1a35f810829be6858', '79eeb40bc08fbc5e6e237d78dbbce68db7ef97467ab437a3f1c9604073fe656e'), 'libmariadbd19t64': ('985959b2609686692bb151137e03f12057c1638f26c951f33d649c530402b8e6', 'dfb5f6f67238a6d5ff656e151f5cec735411c4821a4ce6de45909ddbba04ae6e'), 'prrte-common': ('9ebccd0fcc574e9fce870905f8f492bdfd4e4bd7e16e5b002f62edeb465d0503', 'e6e7603e92dfcb7d469633874910ed3b6577146316371b03086c80c4cf2dc2d3'), 'wxpython-tools': ('3c058ffeb7571e936b4bedcb44b0471fff22734321fe1557cca9a4ee2f2efb68', 'aaaeca988d5ca9d0e415040eba1b7709c7101aa65021fd6f5d46b3dbe4bad464'), 'libmojolicious-plugin-renderfile-perl': ('4abcaa003e63cb8675d52b9faee58674a86e346d5ccee3cda8e7905a403e6f4e', '0060fd98bc46efca7354cbb513605e5d88ad5f453e11f56958b1b486505d1004'), 'libreoffice-core-nogui': ('b7a367e7c9683b2c76214355628ca7a2ffc1913f766a83df398522f8a9f3ee4c', 'f80f75d7746b8d2f2d5b733ae262c5426bc7465254244eb43e975177cc96799c'), 'acpitool': ('ff7b6614a204a5a9700eaddffb48d67662ea9053acd36a63a562b3e9243dcfc6', '5b5c4a619e0ac5fde403b985af18af6672a225a236c95c028475ad12dfcbb405'), 'libperl6-export-perl': ('fd72f543877b7194ad35a4862cfaabb1f10a6ac374670bbaa553ad081753b2e4', 'b051c80cfdbd78f55174fb1603a67f9354386a3db13560b47b25a8aa331f42f2')}
LONGS={'elpa-racket-mode': ' Tillhandahåller ett huvudläge för redigering av Rackets källfiler samt ett\n huvudläge för en Racket-REPL. Redigeringen och körningen liknar den i\n DrRacket.', 'libmariadbd19t64': ' MariaDB är en snabb, stabil och verkligt fleranvändar- och flertrådad\n SQL-databasserver. SQL (Structured Query Language) är världens mest\n populära språk för databasfrågor. MariaDB:s främsta mål är hastighet,\n robusthet och enkel användning.\n .\n Detta paket innehåller ett delat bibliotek för inbäddade MariaDB-program.', 'prrte-common': ' PMIX är OpenMPI-implementationen av processhanteringsgränssnittet (PMI)\n Exascale API. Detta paket tillhandahåller plattformsoberoende filer för\n referenskörtidsmiljön.', 'wxpython-tools': ' wxWidgets (tidigare känt som wxWindows) är ett klassbibliotek för C++ som\n tillhandahåller GUI-komponenter och andra funktioner på flera populära\n plattformar (och även några mindre populära).\n .\n Detta paket innehåller stödverktyg och gemensamma filer för wxPython.', 'libmojolicious-plugin-renderfile-perl': ' Mojolicious::Plugin::RenderFile är ett Mojolicious-insticksprogram som\n lägger till hjälpfunktionen ”render_file”. Det läser inte in filen i minnet\n utan strömmar den direkt till en klient.', 'libreoffice-core-nogui': ' LibreOffice är en fullfjädrad kontorsprogramsvit som ger en nästan direkt\n ersättning för Microsoft(R) Office.\n .\n Detta paket innehåller de arkitekturberoende kärnfilerna för LibreOffice\n utan GUI-stöd för serverbaserad användning eller användning från kommandoraden.', 'acpitool': ' AcpiTool är en Linux ACPI-klient. Det är ett litet kommandoradsprogram som\n är avsett att ersätta apm-verktyget. Den främsta målgruppen är användare\n av bärbara datorer, som är särskilt intresserade av exempelvis\n batteristatus, temperaturstatus och möjligheten att försätta datorn i\n viloläge. Programmet kommer åt posterna i /proc/acpi eller /sysfs för att\n hämta eller ställa in ACPI-värden. Det stöder också olika tillägg för\n bärbara datorer från Toshiba, Asus och IBM Thinkpad.', 'libperl6-export-perl': ' Perl6::Export prototypar Perl 6-egenskaperna ”exported” och ”exportable”\n i Perl 5.\n .\n I stället för att hantera @EXPORT-matriser deklarerar du vilka subrutiner\n som ska exporteras (eller kan exporteras på begäran) som en del av\n subrutinerna själva.'}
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
  (ROOT/'DDTP-nonqt-review-271.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
