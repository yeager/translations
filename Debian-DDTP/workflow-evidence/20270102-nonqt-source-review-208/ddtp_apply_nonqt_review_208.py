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

TEXT={'python3-three-merge': ('3-vägssammanslagning av strängar på teckennivå', 'Clarified character-level versus line-based merges.'), 'spyder-common': ('Gemensamma filer för Spyder Python IDE', 'Corrected open-source and development environment wording.'), 'yad': ('Verktyg för att skapa grafiska dialogrutor från skalskript', 'Clarified shell scripts and GTK+ dialog types.'), 'python3-freetype': ('Python-bindningar till FreeType för Python 3', 'Corrected FreeType binding, hinting and metrics terminology.'), 'python3-humanize': ('Python-biblioteket Humanize (Python 3)', 'Clarified human-readable durations, sizes and throughput.'), 'libmoox-handlesvia-perl': ('Beteende liknande Moose Native Traits för Moo', 'Corrected attribute forwarding terminology.'), 'libsdl-sound1.2': ('Ljudbibliotek för Simple DirectMedia Layer 1.2 – bibliotek', 'Corrected file extensions and SDL_sound spelling.'), 'python3-bson': ('Python 3-implementation av BSON för MongoDB', 'Clarified BSON encoding and decoding.')}
PINNED={'python3-three-merge': ('250371e2449d7067bfde5e501649f9a4adcf82debc73aa6a574070d7a24cf788', '3deb1e8fe17d9792eaa1dd3c465fe3a5290f2746621999775aa3bc1fa67409a9'), 'spyder-common': ('c7ce7a339e439f4ff13c79a5111223dd7948e172023c08411637f46d15d7f08d', '1c4fd34e1171b4c9af8025dced0810e49dd483d92d52fd17b9dab5c6f541bae6'), 'yad': ('b2413f52fded79cf92160953fccc8a12f9977865a9834d48d90934f1173a1a43', 'e66ce6366f11881f9151932550d981988213c504f4769c4497ef9fe25a2111aa'), 'python3-freetype': ('d9d6c4cf99dd298c91e1a3905a455c398da422d120527b325f2e0305ef91b907', '18eb902c9ad8b7ba81921101bca73d6dcfff2a76d35a12e322b99623910b9974'), 'python3-humanize': ('ac515101fdea77282c7f98905db34e8a815d0e08e027c4d74c0b0bc87590b835', '392a7cd267f7d40db38b4baf320b4cd1760eb5dd363dd88a8c1b982c467e5357'), 'libmoox-handlesvia-perl': ('7214fe586186e113c6c5e967cd2335a2bfcb17633102fed10850553556df2207', 'f7b1be075c5fddb4d98709baee793a435bfa47f619c13a0a874eb4336ca3e047'), 'libsdl-sound1.2': ('5bdfc0a5659d8117379e4d500229f8751e7e82963af32c6e9e1258ca979b0c9f', 'fd97b0bf831776db5830d1e4079765bf91d456f7508706d560706afbcb598e9b'), 'python3-bson': ('361a4dbd3fbf3fab72c01e48ee44c410c9a8865e93ebeef049f8b55a6c9de01d', '2c72e16632f41ac86bba2e8b65121567144645cdaa15570fb1de95ac5135a17d')}
LONGS={'python3-three-merge': ' Biblioteket bygger på diff-match-patch. Det utför sammanslagningar på\n teckennivå, till skillnad från de flesta versionshanteringssystem (VCS) som\n använder en radbaserad metod.', 'spyder-common': ' Spyder är en utvecklingsmiljö för Python med öppen källkod. Den\n erbjuder många funktioner, bland annat en inbyggd konsol,\n variabelutforskning, verktygstips och lintkontroll.\n .\n Paketet innehåller gemensamma filer för Spyder. För själva\n skrivbordsprogrammet behöver du installera paketet "spyder".', 'yad': ' Yad låter dig visa GTK+-dialogrutor från kommandoraden eller från\n skalskript. Det liknar Zenity men har fler typer av dialogrutor och\n fler alternativ.', 'python3-freetype': ' FreeType Python tillhandahåller bindningar till FreeType-biblioteket.\n Endast högnivå-API:et omfattas av bindningarna.\n .\n All åtkomst till teckensnitt sker via FreeType2-biblioteket, som stöder\n många format. Det kan återge teckenbilder med högkvalitativ hintning\n och kantutjämning, hämta mätvärden och extrahera tecknens konturer i\n skalbara format som TrueType.\n .\n Detta är paketets Python 3-version.', 'python3-humanize': ' Biblioteket erbjuder olika verktyg för att göra värden lättlästa, till\n exempel genom att omvandla ett tal till en ungefärlig tidsangivelse\n ("för 3 minuter sedan") eller en lättläst storlek eller genomströmning.\n .\n Detta är paketets Python 3-version.', 'libmoox-handlesvia-perl': ' MooX::HandlesVia är en utökning av Moos funktionalitet för attributet\n "handles" i Moo. Den gör det möjligt att vidarebefordra funktionalitet\n från en extern klass till det angivna attributet.\n .\n Detta används oftast för att efterlikna beteendet hos "Native Trait"\n som är vanligt i Moose-kod.', 'libsdl-sound1.2': ' SDL_sound är ett bibliotek som avkodar flera vanliga ljudfilsformat,\n såsom .WAV och .MP3. Det är ett tillägg till biblioteket Simple\n DirectMedia Layer.\n .\n Paketet innehåller det delade biblioteket.', 'python3-bson': ' Python 3-modulen BSON innehåller all logik för kodning och avkodning\n av Binary JSON för MongoDB.'}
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
  (ROOT/'DDTP-nonqt-review-208.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
