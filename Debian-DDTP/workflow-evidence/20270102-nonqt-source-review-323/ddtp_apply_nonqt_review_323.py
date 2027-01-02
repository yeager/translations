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

TEXT={'libstdlib-ocaml-dev': ('OCamls standardbibliotek (utvecklingsfiler)', 'Correct OCaml compound spelling.'), 'libtmglib3': ('Testmatrisgeneratorer för LAPACK – delad version', 'Clarify LAPACK test matrix generation.'), 'libtomcat10-java': ('Apache Tomcat 10 – kärnbibliotek för Servlet- och JSP-motorn', 'Clarify Tomcat servlet and JSP engine.'), 'libzip-dev': ('Bibliotek för att läsa, skapa och ändra zip-arkiv (utvecklingsfiler)', 'Use header-file terminology.'), 'librnnoise0': ('Rekurrent neuralt nätverk för brusreducering av ljud (delat bibliotek)', 'Correct recurrent network and speech noise suppression.'), 'python3-snappy': ('Snappys komprimeringsbibliotek från Google – Python 3.x', 'Clarify compression and decompression.'), 'android-libandroidfw': ('Verktygsbibliotek för Android', 'Correct Android library description.'), 'libcamera-ipa': ('Stödbibliotek för kameror (IPA-moduler)', 'Clarify IPA module terminology.')}
PINNED={'libstdlib-ocaml-dev': ('1507434ca202f99ed339377becb616db669a0b13127f0c4b1da1ab63b8412874', 'df1dc491f731f1697ee918392faa9355b5e89c1cd251f13a38beff817d2ff316'), 'libtmglib3': ('ec7d5a603b7639fc01ec626b7534a843d03c1604b829f49d496a88bbdf832aec', '86213a6f3b8763bb655d836506397348b950cefb73766a091e3c2afdbc3cf8f0'), 'libtomcat10-java': ('a6510872171f3b0e496cb225629d578d8e18a4baaee5ac20a88bb64b14199672', '883cd00f0f8703941c545a422508fa7b01234f079896ce4fcae8cecdbe4b1ca0'), 'libzip-dev': ('e210dddb6948911f3a6ab22122d01a8ea300ecef161a5d636b3dba160bc8a6de', 'eae6c9416f33805aa6957eb5dfcae48f593d4ce3096260b7a9932b2536764764'), 'librnnoise0': ('9e0a9039771717a19053c488f78bb92f61879926fa26d095488c8e675122c191', '50bdd8d05450ed93f285b779c9bf916c88377e1a5fd2e7410f6d23802abd5f0a'), 'python3-snappy': ('8587b3ad57eef96e3983fea100af6e198785e3bd748b527bd1e59a09213b5e1c', '839b201d550e548a4c7a63ca3752b3e2f85615f66a0667a6fe0e97a4eddf1f28'), 'android-libandroidfw': ('cfd1b747856e58bc3e9e1cdfb73790ce223506b7786d9d3ac929f75662e210dc', '5b703db34ba49e59c34deead47900677135f30b671cf77da420b845c82f4dec3'), 'libcamera-ipa': ('c9199b4289f7ec02d65bc787effe5394c96216ffd090ab9e04ee3d053c73601e', '43a06c660a3d2b0f7464a13748adaaa67b110bf0e97e1c8e583823c47c8a9da5')}
LONGS={'libstdlib-ocaml-dev': ' OCaml är ett funktionellt, statiskt typat programmeringsspråk från\n ML-familjen, som erbjuder ett kraftfullt modulsystem som utökar standard ML\n och ett funktionsrikt, klassbaserat objektsystem.\n .\n Paketet innehåller standardbibliotekets utvecklingsfiler.', 'libtmglib3': ' libtmglib är en komponent i LAPACK-biblioteket, som innehåller rutiner för\n generering av indatamatriser för testning och tidsmätning av LAPACK.\n .\n Detta paket innehåller en delad version av biblioteket.', 'libtomcat10-java': ' Apache Tomcat implementerar Java Servlet och JavaServer Pages (JSP)\n specifikationer från Oracle, och ger en "ren Java" HTTP-webbserver miljö för\n Java-kod att köra.\n .\n Detta paket innehåller Tomcats kärnklasser som kan användas av andra\n Java-program för att bädda in Tomcat.', 'libzip-dev': ' libzip är ett C-bibliotek för att läsa, skapa och ändra zip-arkiv. Filer kan\n läggas till från databuffertar, filer eller komprimerad data som kopieras\n direkt från andra zip-arkiv. Ändringar som görs utan att stänga arkivet kan\n återställas.\n .\n Detta paket innehåller statiska bibliotek och headerfiler för att utveckla program\n som använder libzip-bibliotekets API.', 'librnnoise0': ' RNNoise är ett brusreduceringsbibliotek baserat på ett rekurrent neuralt\n nätverk. Det kombinerar klassisk signalbehandling med djupinlärning för att\n reducera talbrus i hela frekvensbandet (48 kHz) i realtid och är litet och\n snabbt nog att köras på en Raspberry Pi. Det används av projekt som Mumble,\n OBS Studio och brusreduceringsmoduler för PulseAudio/PipeWire.\n .\n Paketet innehåller det delade biblioteket.', 'python3-snappy': ' Snappy är ett bibliotek för komprimering och dekomprimering. Det syftar inte till\n maximal komprimering, eller kompatibilitet med något annat\n komprimeringsbibliotek, utan syftar istället till mycket höga hastigheter och\n rimlig komprimering. Mer information finns i paketet libsnappy1.\n .\n Detta paket tillhandahåller Python 3.x-modulen.', 'android-libandroidfw': ' Bibliotek som tillhandahåller verktygsfunktioner till Android-relaterade\n verktyg. Detta behövs endast för att få olika Android-verktyg att fungera. I\n Google-byggen av Android SDK är detta bibliotek statiskt länkat, men i Debians\n paketering är det ett privat delat bibliotek.', 'libcamera-ipa': ' libcamera är ett komplext kamerastödbibliotek som hanterar lågnivåstyrning av\n kameraenheter, vilket ger ett enhetligt programmeringsgränssnitt på högre nivå\n till programmen.\n .\n Detta paket innehåller IPA-modulerna för libcamera (Image Processing Algorithms).'}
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
  (ROOT/'DDTP-nonqt-review-323.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
