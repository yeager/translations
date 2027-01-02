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

TEXT={'gfortran-16-x86-64-linux-gnu': ('GNU Fortran-kompilator för arkitekturen x86_64-linux-gnu', 'Preserved architecture and compiler behavior.'), 'libcompress-bzip2-perl': ('Perl-gränssnitt till komprimeringsbiblioteket Bzip2', 'Clarified compression interface.'), 'libexporter-easy-perl': ('Perl-modul för att förenkla export av symboler', 'Clarified boilerplate elimination.'), 'libaopalliance-java': ('Bibliotek för samverkan mellan Java-implementationer av AOP', 'Clarified Java AOP interoperability.'), 'libcurses-ui-perl': ('Curses-baserat objektorienterat ramverk för användargränssnitt i Perl', 'Corrected interface and widget terminology.'), 'libcarp-assert-perl': ('Carp::Assert – körbara kommentarer för Perl', 'Corrected assertion terminology.'), 'libdata-dumper-concise-perl': ('Modul för kortare Data::Dumper-liknande utdata', 'Corrected Perl grammar and output wording.'), 'libtext-csv-encoded-perl': ('Verktyg för kommaseparerade värden med stöd för teckenkodning', 'Clarified encoding awareness.')}
PINNED={'gfortran-16-x86-64-linux-gnu': ('9033f3906a0765aa5c4aae7619b47f814902f84729f3f64df1134cee00e24f32', '1cbb423ea0a7443d862a50a8362f7754f28fa7ef11bb6cfde03de305031f6cf7'), 'libcompress-bzip2-perl': ('b71fa9aef0461347d27f3d201d5c6cd7ac18233f2d58aa20162e899122fbf2fe', 'f42b4723379216ecf1edf7f3ed50b88b353de2c38e88b03c2bd3646658ff70db'), 'libexporter-easy-perl': ('3b9484c495439fc160d309394f5f37e735cafdc559ccd689d52e80c125cdd0cc', 'bf3a3b3f389617f920e61f1d9e8cba9a5bf74c214f84186531ecf6fa04dc287a'), 'libaopalliance-java': ('149cefa6fda18ca16174ccfbee3aff2a29a7adb1745f236ca777b518cbe12539', 'e0d8e86caead03b5eed5a52a14af1014316722cb53ea61c13b5a906d9c8c4c54'), 'libcurses-ui-perl': ('ff8000029dbc0df72d6a3bff2e3f53af06d3ae18f239c1eb93e565ca94e42fcc', '35cfae0dec4da273074c40ee82a35a29b25c65908493978f784cdb8134c920b4'), 'libcarp-assert-perl': ('ff2ba9178f002947a3e6195897e40a90a12dde1fdf04f9e7fe896035a6b74390', '2d2da37c02da732b4e066d0b871656efa68f72043b342fc3d7dfa8d1801993d9'), 'libdata-dumper-concise-perl': ('623b902e52ccf2ddbb1c4815d5f09782ceff1b533ed7fa4976d6c8d67f2da11c', 'a03a6b94023664b393d91a6cd399d69c059bf25baa2d882a591e8f1c98c2356a'), 'libtext-csv-encoded-perl': ('bc8db930c6ba6be87bc4bad7b34a1e1f7907b0d57adf8bc58f4f0816f698787d', 'a39c8de99db555c773ed85bde990c12e416035d3f08c0bdd4475b01a4c946aba')}
LONGS={'gfortran-16-x86-64-linux-gnu': ' Detta är GNU Fortran-kompilatorn för arkitekturen x86_64-linux-gnu.\n Den kompilerar Fortran på plattformar som stöds av gcc-kompilatorn.\n Den använder gcc:s bakände för att generera optimerad kod.', 'libcompress-bzip2-perl': ' Modulen Compress::Bzip2 tillhandahåller ett Perl-gränssnitt till\n komprimeringsbiblioteket Bzip2. En relevant delmängd av funktionerna i Bzip2\n finns tillgänglig i Compress::Bzip2.\n .\n Modulen kan delas upp i två allmänna funktionsområden, nämligen\n komprimering och dekomprimering i minnet samt läs- och skrivåtkomst till\n bzip2-filer.', 'libexporter-easy-perl': ' Exporter::Easy gör det enkelt att använda Exporter. I det enklaste fallet\n kan du slippa den standardkod som följer med användningen av Exporter. I\n mer komplicerade situationer där du använder taggar för att bygga listor\n och fler taggar ställer det in @EXPORT, @EXPORT_OK, @EXPORT_FAIL och\n %EXPORT_TAGS i det aktuella paketet, lägger till Exporter i paketets @ISA\n och anropar use vars för alla nämnda variabler. Resten hanteras som vanligt\n av Exporter.', 'libaopalliance-java': ' Aspektorienterad programmering (AOP) erbjuder en bättre lösning på många\n problem än befintliga tekniker som EJB.\n .\n AOP Alliance har som mål att säkerställa interoperabilitet mellan\n Java-implementationer av AOP genom att tillhandahålla standardgränssnitt\n som är gemensamma för olika ramverk och implementationer.', 'libcurses-ui-perl': ' Ett ramverk för användargränssnitt i Perl baserat på curses-biblioteket.\n Curses::UI innehåller standarduppsättningen komponenter för att bygga\n användargränssnitt samt följande mer avancerade komponenter: kalender,\n förloppsindikator, textredigerare (med radbrytning och ångra) och\n textvisare. Det stöder en mängd dialogfönster, från grundläggande standard-\n och feldialoger till filbläddrare, förloppsindikatorer och en kalender.\n Curses::UI har också stöd för internationalisering och har för närvarande\n lokaliseringsinformation för flera språk.', 'libcarp-assert-perl': ' Carp::Assert tillhandahåller påståenden i stil med ANSI C:s assert.h för\n Perl, användbara för felsökning och kommentering', 'libdata-dumper-concise-perl': ' Data::Dumper::Concise är en Perl-modul som är utformad för att producera\n användbara felsökningsdata och utelämna onödig information. Den är ett\n praktiskt sätt att återskapa en uppsättning Dumper-alternativ som är\n användbara för de flesta applikationer.\n .\n En liknande modul, Data::Dump::Streamer (libdata-dump-streamer-perl), ger\n ännu kortare utdata men är överdimensionerad för de flesta applikationer.\n I jämförelse är denna modul skriven helt i Perl, vilket innebär att risken\n för segmenteringsfel är mindre.', 'libtext-csv-encoded-perl': ' Tillhandahåller Perl-modulen Text::CSV::Encoded, en version av Text::CSV\n som tar hänsyn till teckenkodning. Båda modulerna tillhandahåller verktyg\n för att hantera filer med kommaseparerade värden (.csv).'}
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
  (ROOT/'DDTP-nonqt-review-269.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
