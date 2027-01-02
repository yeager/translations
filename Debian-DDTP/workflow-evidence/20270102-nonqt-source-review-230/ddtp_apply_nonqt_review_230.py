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

TEXT={'ruby-mime-types-data': ('Register med information om MIME-mediatyper', 'Clarified MIME registry and filename extensions.'), 'tk8.6-dev': ('Tk-verktygslåda för Tcl och X11 v8.6 – utvecklingsfiler', 'Corrected toolkit and header file terminology.'), 'libstring-crc32-perl': ('Perl-gränssnitt för att beräkna cykliska redundanskontroller', 'Clarified 32-bit CRC checksums for strings and files.'), 'python3-pydot': ('Python-gränssnitt till Graphviz dot', 'Corrected directed graphs and PostScript output wording.'), 'r-cran-dplyr': ('En grammatik för datamanipulering', 'Clarified in-memory and out-of-memory data frames.'), 'libcpan-changes-perl': ('Modul för att läsa och skriva CPAN Changes-filer', 'Corrected CPAN Changes specification and testing wording.'), 'libtext-roman-perl': ('Konvertera mellan romerska och arabiska siffror', 'Clarified Roman numeral notation and preserved numeric examples.'), 'libsys-mmap-perl': ('Modul för användning av POSIX mmap', 'Corrected shared mapping and memory terminology.')}
PINNED={'ruby-mime-types-data': ('cd499d9e27b40d07b690f78fa2a15f61f30343a51587086d6b344dc36457ebc6', '35d8f3e2ccb14300214e2b720c093ed85b4a10661e08107853dd95e2c8a2ac16'), 'tk8.6-dev': ('b3200e104b6927a698105cd261ad32162ca3082e6ba3d828fa239ad04eb76d56', 'a263abec0668fae55d21ed35b7f0de6275d80af8484be5cb27f6ae355ed6fece'), 'libstring-crc32-perl': ('23bcd091a5ef0f0d4fe381cecb037d4dfadab81fb1ae7ef1ac85bf391c5ba8b2', 'aac12569009a9dadd426d864cde4eb05714cfc02b9175a0157aec10cdf797bed'), 'python3-pydot': ('25741257a771f0ce5d1c158b8549d6ddc7887851c9c306f25401d07d000989b0', 'ba539baee6f6509859ee2b5a5e643e106337744b33a096cce7200ffc9aae3cfa'), 'r-cran-dplyr': ('d7df98a1dedeecc91e1385fc185b13fded693f9cc24934c42f1f033e2364b33d', '5488873587e4a485447dba8fc52aa312a22bb71cca319c7c84e3f0caf12ec1ef'), 'libcpan-changes-perl': ('4f356865697cef88382b99de604c143aad0d4ce4282a47144907b30577d7354e', '62d7daf95cd1efe1dd3086511ad7dfb6e1c92bdb641a46c2aaa4821f22512aa3'), 'libtext-roman-perl': ('6fca75985bf1360bfa4797fbbfb6d2c48596590570bc0c60a30d16fed646b082', 'f7a6cf240ef83d882a11b5481823b74c934ed96f117ddd92733f920679b2f786'), 'libsys-mmap-perl': ('06eced6e9d22858a11b98e651cc4c93af8d6519d71eb05f1d15da0b9916ffb03', 'a0b6e124939daecda19f7861effc427a08da0f53db16f449e7c32ab775e9bfcd')}
LONGS={'ruby-mime-types-data': ' Paketet består av gemen mime-types-data, som tillhandahåller ett\n register med information om definitioner av MIME-mediatyper. Det kan\n användas med Ruby-biblioteket mime-types eller annan programvara för att\n bestämma vilka filnamnstillägg som hör till MIME-typer eller för att\n slå upp sannolika MIME-typer utifrån filnamnstillägg.', 'tk8.6-dev': ' Tk är en plattformsoberoende grafisk verktygslåda som ger Motifs\n utseende och känsla och är implementerad med skriptspråket Tcl.\n Detta paket innehåller de headerfiler och bibliotek som behövs för att\n utöka eller bädda in Tk.', 'libstring-crc32-perl': ' Modulen String::CRC32 beräknar CRC-summor på 32 bitar. Den ger samma\n CRC-värden som ZMODEM, PKZIP, PICCHECK och många andra.\n .\n Trots namnet kan modulen beräkna kontrollsumman för både strängar och\n filer.', 'python3-pydot': ' pydot gör det enkelt att skapa både riktade och oriktade grafer från\n Python. Alla attribut som implementerats i språket Dot stöds för\n närvarande.\n .\n Utdata kan infogas som PostScript i interaktiva vetenskapliga miljöer\n som TeXmacs eller matas ut i något av de format som stöds av\n Graphviz-verktygen dot, neato och twopi.', 'r-cran-dplyr': ' Ett snabbt och konsekvent verktyg för att arbeta med objekt som liknar\n dataramar, både i minnet och utanför minnet.', 'libcpan-changes-perl': ' CPAN::Changes är en Perl-modul för att arbeta med den halvt\n standardiserade Changes-fil som brukar ingå i moderna\n CPAN-distributioner. Den låter utvecklare programmässigt läsa och\n skriva filer som följer den preliminära specifikationen\n CPAN::Changes::Spec.\n .\n Test::CPAN::Changes ingår för att skriva tester som säkerställer att\n Changes-filen följer CPAN::Changes::Spec.', 'libtext-roman-perl': ' Text::Roman stöder både vanliga romerska siffror, från 1 till 3999, och\n Milhar Romans, en variant som använder ett streck över siffran för att\n ange multiplikation med 1_000. För denna modul består godtagbar syntax\n av ett understreck efter siffran, till exempel IV_V = 4_005. Termen\n Milhar kommer tydligen från det portugisiska ordet för ”tusental”.\n Notationen utökar intervallet för romerska tal till\n 3999 * 1000 + 3999 = 4_002_999.', 'libsys-mmap-perl': ' Mmap-modulen använder POSIX-anropet mmap för att mappa en fil till en\n Perl-variabel. Minnet som nås via mmap kan delas mellan trådar eller\n förgrenade processer och kan vara en diskfil som mappats till minnet.\n Sys::Mmap kräver att operativsystemet stöder UNIX- eller POSIX.1b-mmap.\n .\n PerlIO definierar numera en :mmap-tagg och visar mmap-mappade filer som\n vanliga filer, om du föredrar det.\n .\n Flera processer kan dela en kopia av filen eller strängen och därmed\n spara minne och samtidigt ändra delar av den. Utan en fil är det ett\n alternativ till SysV-delat minne. Till skillnad från SysV-delat minne\n finns inga godtyckliga storleksgränser för det delade minnesområdet,\n och gles minnesanvändning hanteras optimalt på de flesta moderna\n UNIX-implementationer.'}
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
  (ROOT/'DDTP-nonqt-review-230.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
