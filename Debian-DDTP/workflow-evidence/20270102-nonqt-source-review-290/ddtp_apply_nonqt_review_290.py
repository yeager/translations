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

TEXT={'libghc-ansi-terminal-types-dev': ('Typer och funktioner för att representera SGR-egenskaper', 'Corrected graphic rendition terminology.'), 'libgranite-7-common': ('Tillägg till GTK4-biblioteken (gemensamma filer)', 'Preserved elementary OS product name.'), 'libio-dirent-perl': ('Perl-modul för åtkomst till dirent-strukturer från readdir', 'Clarified directory entry references.'), 'libunibreak-dev': ('Bibliotek för radbrytning i Unicode (utvecklingsfiler)', 'Corrected Unicode line breaking and headers.'), 'libde265-dev': ('Öppen implementation av H.265-videokodeken – utvecklingsfiler', 'Corrected codec library development headers.'), 'libdvdnav-dev': ('Bibliotek för DVD-navigering (utvecklingsfiler)', 'Checked DVD navigation library terminology.'), 'libghc-case-insensitive-dev': ('Skiftlägesokänslig strängjämförelse', 'Corrected case-insensitive type constructor.'), 'libghc-data-default-class-dev': ('Typklass för standardvärden', 'Preserved Default type class name.')}
PINNED={'libghc-ansi-terminal-types-dev': ('e0e419231185ec013f4b07848b47f8fe912794d6a5a62c0f7f6f2fbc5dd2a832', '239cdb4f046f270d2d2312ef5261cba0e607bf7472f16779047f2ca4548b9af4'), 'libgranite-7-common': ('ef0eb2897fc64f59e14bfbd0b7c8716f6858c319aa7585e37661a8f05c712617', '3f117ed5b96d7f3eec4676abbd171d24793b4f3428df17f9427433f972e92cfc'), 'libio-dirent-perl': ('cc5c9031b51dc418d2542eadad2314c3cd767f1874147546fa2a86d51f09d073', '4d43997755bf5fb95b62c28352f7b74636d0d70559f027b47cb7f2b544aa2f70'), 'libunibreak-dev': ('dc0153adc08896e6d05f40655ec0c59a521a083e9fb1c72bdb978af36308c893', '9ee944818a826d6d996b1ca2b4e4e1b5fd3ef08d6552645386bf8a6e2c785c7d'), 'libde265-dev': ('ee15b355d53e1f88a01d8db7b53cb567364a2d828ea039fc4ab0c08e2118f07b', '0c1701d19e2e6815bc57fa02abea149bd833275e55fdd14b5d47b1ee10721bdd'), 'libdvdnav-dev': ('ee85806fef001bcf071f1a5437b4998bd0015995566de87216493cc77fbcc065', '6d7bc133be2662e197cf3d59919e268b3ca5da892b6f15f75c85869e686a1dc6'), 'libghc-case-insensitive-dev': ('ee1cf71710b33693c6bf952d126d79679a4c8a5e8a2dc10da41758b77a8ff3c8', '63d41d657508502c78cb581072a67c629f17d7fde28de29ade9fd956f136e66c'), 'libghc-data-default-class-dev': ('64aeca526eb76e6d627e86e142090aa9bf088fcf7de77cdacb367d049c4686c5', '1527e19ede3f6ca09efa3a2fe641fdb9d39b1afe60b0f820ce881ca843e8e1e7')}
LONGS={'libghc-ansi-terminal-types-dev': ' ANSI-standarderna kallar den visuella stilen för teckenvisning för\n ”grafisk återgivning”. ANSI-koderna som anger den grafiska återgivningen\n för efterföljande text kallas SELECT GRAPHIC RENDITION (SGR). Detta\n paket exponerar moduler som exporterar typer och funktioner för att\n representera SGR-egenskaper.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libgranite-7-common': ' Granite-7 är ett tillägg till GTK4. Bland annat tillhandahåller det\n komplexa komponenter och hjälpfunktioner avsedda för program som byggs\n för elementary OS.\n .\n Detta paket innehåller gemensamma filer som biblioteket behöver.', 'libio-dirent-perl': ' Returnerar en lista med hashreferenser. Varje hashreferens innehåller\n namnet på katalogposten, dess inode i filsystemet där den finns och dess\n typ om den är tillgänglig.\n .\n Modulen kan användas av backuppc för att påskynda säkerhetskopieringar.', 'libunibreak-dev': ' libunibreak är en implementation av Unicodes algoritm för radbrytning\n som beskrivs på http://www.unicode.org/reports/tr29/tr29-21.html\n .\n Detta paket innehåller headerfiler för utveckling.', 'libde265-dev': ' libde265 är en implementation av H.265-videokodeken med öppen källkod.\n Det är skrivet från grunden i ren C för enkelhet och effektivitet. Dess\n enkla API gör det lätt att integrera i annan programvara.\n .\n Detta paket tillhandahåller de headerfiler som behövs för att kompilera\n program som använder libde265.', 'libdvdnav-dev': ' libdvdnav är ett bibliotek för DVD-navigering som tillhandahåller ett\n gränssnitt till avancerade DVD-funktioner, som menyer och navigering.\n Det innehåller den virtuella maskinen och andra delar som är användbara\n för att skriva DVD-spelare. Det bygger på Ogle men modifierades för att\n användas av xine och mplayer.\n .\n Detta paket innehåller utvecklingsfilerna.', 'libghc-case-insensitive-dev': ' Modulen Data.CaseInsensitive tillhandahåller typkonstruktorn CI, som kan\n parametriseras med en strängliknande typ som String, ByteString eller\n Text. Jämförelser mellan värden av den resulterande typen är\n skiftlägesokänsliga.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libghc-data-default-class-dev': ' Detta paket definierar typklassen Default för typer med ett standardvärde.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.'}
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
  (ROOT/'DDTP-nonqt-review-290.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
