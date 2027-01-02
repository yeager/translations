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

TEXT={'libopenjp2-7-dev': ('Utvecklingsfiler för OpenJPEG, ett bildbibliotek för JPEG 2000', 'Corrected progressive image transmission and wavelet terminology.'), 'lightdm-settings': ('Verktyg för att konfigurera LightDM-inställningar', 'Corrected LightDM configuration tool grammar.'), 'libopenthreads21': ('Objektorienterat trådgränssnitt för C++ – delade bibliotek', 'Clarified C++ thread interface and POSIX Threads.'), 'libfreehep-graphics2d-java': ('FreeHEP 2D-grafikbibliotek', 'Corrected vector and bitmap format names.'), 'libfreehep-io-java': ('FreeHEP I/O-bibliotek', 'Clarified Java I/O subclasses and byte order.'), 'liblatex-tounicode-perl': ('Konvertera LaTeX-kommandon till Unicode', 'Corrected Unicode conversion limitations and HTML entities.'), 'tcl-dev': ('Tool Command Language (standardversion) – utvecklingsfiler', 'Preserved Tcl name and default version.'), 'pkg-php-tools': ('Verktyg och skript för paketering av PHP-paket', 'Clarified PHP packaging tools and source filenames.')}
PINNED={'libopenjp2-7-dev': ('568e238ed090d856e8358bc197730b8c41dd8336ce85d18f82057331bcab2fc0', '6c3379d5af7972ffaa878cdfeb0a4b5d86996b33225693bb1cc3968e5282af69'), 'lightdm-settings': ('0bda3dd6eda5c70ebdda1a2fd8b7776f9c6eaf5dca58963c614a4aa9d08558c2', '5ebdc3fc96109ef7f92961f852d1725b4c720b66dea3daa92db306bec1cd40e6'), 'libopenthreads21': ('411a25bae4efaa5964c6b8bf16b7274a7a4034bf9d13c04103dc2456ef4e853e', '932b00752cece55b29ed36236970c6f346fc46025c0b448cb5b3ac6103d79022'), 'libfreehep-graphics2d-java': ('83606a4f8c38096fae5f364e3de0ce5cce710c8e6e4c9f23769853099087d504', 'd69788968819ce1098c3c96f3050ca57e3555c8f33c87141ddb63e63287e4ffa'), 'libfreehep-io-java': ('3fb17eb9bf1ee66dbf6a3e4dc11856f4ce0541f78ec019d6918cea51b2dae2ff', 'dc9fe24dc009e6294dc1b1cf59735c90e8a40f04b8b56308f86b8bea3f66fda3'), 'liblatex-tounicode-perl': ('c474d4bd17d5ea2820927a1f7644c5a1756c14f6bacfa990d85e17d8a58dc055', 'ac026a35f463b0ec312185c229124f5dc8155dfcc0340a0812743b0e9dc531c1'), 'tcl-dev': ('ffeef4d382b3e8292a9e2d6a1af6222e5d795269d29f916bf0fd4f034555e1aa', '8a14cc0cc020a53b30eaa72a4478213b161f8d0f85042fc3d9080e4dd0fdcf0d'), 'pkg-php-tools': ('8b9cfce24810370c2c4c4582ea2c8b215d4e9506343fc96f911dbdb0539a685d', '6c96261b687a1e9f974515e84fed784946dcfa814a9adae54a68cc8a134384c7')}
LONGS={'libopenjp2-7-dev': ' OpenJPEG är ett bibliotek för bildkomprimeringsformatet JPEG 2000.\n JPEG 2000 är en waveletbaserad standard för bildkomprimering och medger\n progressiv överföring efter bildpunkt och upplösning, vilket möjliggör\n stegvis hämtning av en kodad bild. Det stöder både förlustfri och\n förlustgivande komprimering, högre komprimering än JPEG 1991 och har\n motståndskraft mot fel i bilden.\n .\n Detta paket innehåller utvecklingsfilerna för OpenJPEG 2.x.', 'lightdm-settings': ' Paketet hjälper till att konfigurera inställningar för\n skärmhanteraren LightDM.\n .\n Verktyget låter för närvarande användare konfigurera slick-greeter.', 'libopenthreads21': ' Biblioteket är avsett att ge C++-programmerare ett minimalt men\n fullständigt objektorienterat (OO) trådgränssnitt, främst använt i\n OpenSceneGraph. Det är löst utformat efter Java:s tråd-API och\n standarderna för POSIX Threads.\n .\n Detta paket innehåller de delade biblioteken.', 'libfreehep-graphics2d-java': ' Vector Graphics-paketet i FreeHEP Java Library låter Java-program\n exportera till olika vektorgrafikformat och bitmapformat. Vektorformaten\n omfattar Encapsulated PostScript (EPS), Portable Document Format (PDF),\n Enhanced Meta Format (EMF), Scalable Vector Graphics (SVG) och Flash\n (SWF). Bildformaten omfattar GIF, PNG, JPG och PPM.\n .\n Detta paket innehåller FreeHEP 2D Graphics Library.', 'libfreehep-io-java': ' Biblioteket erbjuder en samling användbara underklasser till vanliga\n Java-klasser för I/O, till exempel InputStream, OutputStream, Reader och\n Writer. De hjälper till med kodningar, byteordning, taggade strömmar och\n andra vanliga I/O-frågor. Det används främst av andra bibliotek inom\n FreeHEP-projektet.\n .\n FreeHEP är en samling Java-bibliotek som används inom\n högenergifysik.', 'liblatex-tounicode-perl': ' LaTeX::ToUnicode erbjuder en metod för att konvertera LaTeX-markeringar\n för accenter med mera till motsvarande Unicode-tecken. Det översätter\n kommandon för specialtecken eller accenter och tar bort\n formateringskommandon. Det är långt ifrån felfritt eller fullständigt.\n .\n Modulen konverterar värden från BibTeX-filer till ren text.\n .\n Till skillnad från TeX::Encode skapar modulen ingen HTML, inte heller för\n HTML/XML-metatecken som <, > och &, vilka kan förekomma bokstavligt i\n utdata. Hantering av entiteter och andra sådana tecken måste vid behov\n ske på en annan nivå.', 'tcl-dev': ' Tcl är ett kraftfullt, lättanvänt, inbäddningsbart och\n plattformsoberoende tolkat skriptspråk.\n .\n Detta beroendepaket beror på Debians standardversion av Tcl, för\n närvarande 8.6.', 'pkg-php-tools': ' Gör det enkelt att paketera PHP-paket för PEAR, PECL och Composer:\n kör dh_make, redigera debian/rules och debian/control, så är det klart!\n .\n Detaljerade instruktioner finns i medföljande README-filer.'}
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
  (ROOT/'DDTP-nonqt-review-228.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
