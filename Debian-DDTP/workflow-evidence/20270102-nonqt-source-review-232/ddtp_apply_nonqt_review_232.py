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

TEXT={'python3-h5py-serial': ('Allmänt Python-gränssnitt till HDF5 (Python 3, seriellt)', 'Corrected HDF5 datasets, groups and serial build terminology.'), 'python3-translate': ('Verktygslåda för lokalisering av programvara (Python 3)', 'Clarified localization formats and translation tools.'), 'libsndio-dev': ('Litet ljud- och MIDI-ramverk från OpenBSD – utvecklingsfiler', 'Corrected audio server and userspace API wording.'), 'fonts-gfs-artemisia': ('Grekiskt typsnitt (liknar Times Greek)', 'Corrected typeface and designer attribution.'), 'libmpg123-dev': ('Ljudavkodare för MPEG-lager 1/2/3 (utvecklingsfiler)', 'Clarified MPEG layer names and development headers.'), 'r-cran-pkgconfig': ('Privat konfiguration för R-paket', 'Clarified per-package configuration scope.'), 'libspatialindex-c8': ('Allmänt ramverk för rumsliga index – C-bibliotek', 'Corrected spatial index tree and storage terminology.'), 'libaudio2': ('Nätverksljudsystem – delade bibliotek', 'Clarified network audio client/server architecture.')}
PINNED={'python3-h5py-serial': ('9d43dfc4a5fbdc0f601f49ac7dba8a52fdb6307b7c2ea23cf71e88a937614442', 'fdfa262d7eb63d0aa44b145e792c3a7810dc47f9eb18806147436a63b5437fff'), 'python3-translate': ('24841fd3cb5766440ac94ef9086df94b0c2bf33e06cd3b85edd0e6eba7fc0684', '68aa74a1caad4ac59d5cc04e56bbb019f7306da483d80c37cb6843aea6db502b'), 'libsndio-dev': ('75fabedec73529681c56952ac7206d7ced037316f744435ce71897a79734b9c3', '5b657b6e18fae5eb428f81a22f352040c05aaff7a9e65b1d83f9a6cb3eec8f60'), 'fonts-gfs-artemisia': ('d521aab4c8cfad56ef657ed7a6f2f8df22c736a7f6179b40b2b28cc5674a9daa', '4e569e10f753acb79736059b138e296c1a07e88732f97327befbc1608c6f240f'), 'libmpg123-dev': ('f53967ef9f7db985d5986b95c1848fcae725ec2467285c43a32ea16f830940d8', '388ec51192cd1b1c2029846b5b657b244dccc25c7b062b2932aa3462f65bd594'), 'r-cran-pkgconfig': ('84a033d2eeb342406fa37cad62b064bc4235bf069729d364528de9d8a9bfb84b', 'fd6da64b46ae815537093e6ef98069e64ae2221498d36df5ac5ba4775678808f'), 'libspatialindex-c8': ('f53dc9f7077302e2f332252e3106415b1b70ae6f784e562806452a75e16e653d', '9f27ab425665a100c9a545663e319fbaec0fa6ce2561ff494f972e4fdaa2664f'), 'libaudio2': ('e3496394aa49b19f42fd2ff11b3e9d052098d2dd403df8da8e48cdfb519a08cc', '6bc39aeb479ed5c1de155f088919bb9ac857dd1c0801ce0dadedf7f3c68b4452')}
LONGS={'python3-h5py-serial': ' HDF5 för Python (h5py) är ett allmänt Python-gränssnitt till biblioteket\n Hierarchical Data Format, version 5. HDF5 är ett mångsidigt och\n välbeprövat vetenskapligt programbibliotek för snabb och flexibel\n lagring av mycket stora datamängder.\n .\n För en Pythonutvecklare erbjuder HDF5 ett robust sätt att lagra data\n namnordnade i en trädliknande struktur. Du kan skapa datamängder\n (arrayer på disk) på hundratals gigabyte och utföra slumpmässig I/O på\n önskade avsnitt. Datamängder ordnas i en filsystemsliknande hierarki\n med behållare som kallas ”groups” och nås med den vanliga\n POSIX-syntaxen /path/to/resource.\n .\n H5py ger ett enkelt och robust gränssnitt för läsning och skrivning av\n HDF5-data från Python. Gränssnittet använder befintliga Python- och\n NumPy-begrepp. Datamängder på disk representeras till exempel av en\n proxyklass som stöder skivning och har attributen dtype och shape.\n HDF5-grupper presenteras som en ordbok där posterna indexeras efter namn.\n .\n Detta paket innehåller Python 3-modulerna, byggda för seriella jobb\n (en enda processor).', 'python3-translate': ' Translate Toolkit är ett Python-bibliotek och en samling program som gör\n lokaliseringsarbete mer produktivt och mindre frustrerande.\n .\n Programvaran innehåller verktyg för att konvertera\n lokaliseringsformat till det gemensamma PO-formatet, kontrollera och\n hantera PO-filer, räkna ord, slå samman översättningar och utföra\n olika kontroller av PO-filer.\n .\n Lokaliseringsformat som stöds är DTD, properties, OpenOffice.org GSI/SDF,\n CSV, MO, Qt .ts samt PO och XLIFF.\n .\n Stöd för vissa funktioner och format kräver att ytterligare paket\n installeras. De anges i Recommends.\n .\n Detta paket innehåller Translate Toolkit-modulerna för Python 3.', 'libsndio-dev': ' Sndio är ett litet och enkelt ramverk för ljud och MIDI som utvecklats\n av OpenBSD-projektet. Det ger en lättviktig ljud- och MIDI-server samt\n ett väldokumenterat API i användarutrymmet för enhetlig åtkomst till\n servern eller ljudmaskinvaran. Sndio är utformat för att fungera väl\n för både skrivbordsprogram och professionella musikprogram och stöder\n funktioner från mer komplexa ljudsystem, såsom volymkontroll per program,\n programvarumixning och nätverkstransparens.\n .\n Paketet innehåller utvecklingsfiler och dokumentation för\n sndio-biblioteken i användarutrymmet.', 'fonts-gfs-artemisia': ' Typsnittsfamiljen GFS Artemisia formgavs av målaren och gravören Takis\n Katsoulidis och återspeglar hans stil och typografiska kunnande. Han\n ville ur ett annat perspektiv erbjuda ett typsnitt som, liksom Times\n Greek, passar för många användningsområden och är lika tilltalande och\n lättläst. Typsnittet har digitaliserats av George D. Matthiopoulos.', 'libmpg123-dev': ' mpg123 är en ljudspelare och avkodare i realtid för MPEG 1.0/2.0/2.5,\n lager 1, 2 och 3. MPEG 1.0 lager 3 kallas också MP3.\n .\n Detta paket innehåller de C-headerfiler och biblioteksfiler som behövs\n för att kompilera program som använder biblioteket mpg123.', 'r-cran-pkgconfig': ' Ange konfigurationsalternativ per paket. Alternativ som anges av ett\n paket gäller bara det paketet och påverkar inte andra paket.', 'libspatialindex-c8': ' Spatialindex är ett C++-bibliotek som tillhandahåller ett ramverk för\n att utveckla rumsliga index. Det definierar generiska gränssnitt,\n erbjuder enkla lagringshanterare för primärminne och disk samt en\n robust implementation av R*-träd, MVR-träd och TPR-träd.\n .\n Detta paket innehåller det delade SpatialIndex-biblioteket för C.', 'libaudio2': ' Network Audio System (NAS) utvecklades av NCD för att spela upp, spela in\n och bearbeta ljuddata över ett nätverk. Liksom X Window System använder\n det en klient/server-modell för att skilja programmen från de specifika\n drivrutiner som styr ljudets in- och utenheter.\n .\n Paketet innehåller NAS-biblioteket (libaudio), som behövs för både\n fjärrutmatning och lokal utmatning.'}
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
  (ROOT/'DDTP-nonqt-review-232.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
