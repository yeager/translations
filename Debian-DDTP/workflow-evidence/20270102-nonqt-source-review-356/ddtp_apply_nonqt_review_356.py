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

TEXT={'hunspell-en-gb': ('Engelsk (brittisk) ordbok för Hunspell', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libamdhip64-6': ('HIP-körningsbibliotek för AMD:s grafikprocessorer', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'gcompris-qt': ('Pedagogiska spel för små barn', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libsub-uplevel-perl': ('Modul för att simulera en annan del av Perls anropsstack', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'dput-ng': ('Debian-verktyg för paketuppladdning av nästa generation', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'plasma-keyboard': ('Virtuellt skärmtangentbord för KDE Plasma', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libdigest-sha3-perl': ('Perl-tillägg för SHA-3', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libuser-identity-perl': ('Modul för att hantera en persons identiteter och roller', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'hunspell-en-gb': ('b8f39f12bd164cde581fdccb0b1ae45f186d00d75ea014c9e07ad2615d83f920', 'c512099cb21238a74e724490b72624be6071169c80f44c8e1bef10d617408853'), 'libamdhip64-6': ('e848dfac3a113d8229282cf5c54a0251029479b283f811c2cdce7a487d6bba0d', 'e95815a7e805cc8cc7bd8f36441d4aa66d4a05f6e4b56473588432475e2c2248'), 'gcompris-qt': ('3d2a887ff8a680990ab8c664ce94cd4565acb1a51580985c8c5c4ac743a85f6e', 'f32645a36cb437ba4dbc4a37720706643341ad2f7635f0c44adfa228cc32b3b3'), 'libsub-uplevel-perl': ('ef4a01e70fa4d0fe90d279e53f93f567d2bb3c9c2bffb2da72d7452b0a74faac', '19f9bde82598a3e1357050f3d145b874fb166716b8d7a5f6cc2e94f2ddafe70a'), 'dput-ng': ('2257471941cb0facf7562787b5be93ee05fce0ec887d9e8bd798d4211f620df1', '5a65cba5c0d2d36caee1b23fa97f25dab405c89036de51e174298595aed532c3'), 'plasma-keyboard': ('17458029acc545708530130dae797803f16a454b305c38321f270ec7fbf98473', '0401487443cad41cd1470d3768816a46b44d8dd86463c8de1a517ebddb87b912'), 'libdigest-sha3-perl': ('2aa5c505a173c23ac1a1baf2cab6e4590b8b6b49ec872c87fa037be44d116d49', 'b1f011b6eb6a4045be78412e73d8505522a51a9d572f62c23400ac6b706317b7'), 'libuser-identity-perl': ('24a6c4875f7c975a7967606f5c7bff0affcc7599e1315e20b738a100fe98931d', 'b971b2f079df5f6934c7b3e60018d3396ea09c78cc0281ba3eed36b22373a2f0')}
LONGS={'hunspell-en-gb': ' Detta är den brittisk-engelska ordboken för stavningskontroll med Hunspell.\n .\n Hunspell är ett bibliotek och ett program för stavningskontroll och\n morfologisk analys, utformat för språk med rik morfologi och komplexa\n ordsammansättningar eller teckenkodning. Det bygger på MySpell och har ett\n Ispell-liknande terminalgränssnitt som använder Curses, ett rörgränssnitt för\n Ispell och en UNO-modul för LibreOffice.', 'libamdhip64-6': ' Biblioteket libamdhip64 implementerar Heterogeneous Interface for Portability\n (HIP) för AMD:s grafikprocessorer. Det är ett grundläggande bibliotek som\n används av nästan alla HIP-program, däribland många komponenter på högre nivå\n i ROCm:s programvarustapel för GPU-beräkningar, till exempel rocRAND, rocBLAS,\n rocFFT och rocSPARSE.\n .\n Detta paket tillhandahåller HIP-körningsbiblioteket för AMD-plattformen.', 'gcompris-qt': ' GCompris är en pedagogisk programsvit av hög kvalitet med ett stort antal\n aktiviteter för barn i åldern 2 till 10 år. Vissa aktiviteter är utformade som\n spel men är ändå lärorika.', 'libsub-uplevel-perl': ' Sub::Uplevel är en Perl-modul som tillhandahåller en säker implementation\n liknande Tcl:s uplevel()-funktion. Den låter dig få caller() att tro att den\n befinner sig i en annan del av stacken utan att känna till att den är\n omsluten.', 'dput-ng': ' dput-ng är ett verktyg för att ladda upp Debian-paket med ett lättanvänt\n gränssnitt för arkivvärdar av Debian-typ. Det gör att alla som arbetar med\n Debian-paket kan ladda upp sitt arbete till en fjärrtjänst, däribland Debians\n ftp-master, mentors.debian.net, Launchpad och andra värdtjänster för paket som\n används av Debians paketunderhållare.\n .\n dput-ng har många förbättringar jämfört med dput, till exempel mer omfattande\n kontroller, ett lättanvänt insticksystem och kod som är utformad för att\n hantera de många arkiv som en av Debians paketutvecklare kan komma i kontakt\n med.\n .\n dput-ng strävar efter att vara bakåtkompatibelt med dputs kommandoradsflaggor,\n konfigurationsfiler och förväntade beteende.', 'plasma-keyboard': ' plasma-keyboard är ett virtuellt tangentbord som bygger på Qt Virtual Keyboard\n och är utformat för att integreras i Plasma.', 'libdigest-sha3-perl': ' Digest::SHA3 är en fullständig implementation av NIST:s kryptografiska\n hashfunktion SHA-3, ursprungligen känd som Keccak. Den ger Perl-programmerare\n ett enkelt sätt att beräkna SHA3-224-, SHA3-256-, SHA3-384- och\n SHA3-512-kontrollsummor samt hashvärden med variabel längd med SHAKE128 och\n SHAKE256. Modulen kan hantera alla typer av indata, även data som inte\n omfattar hela byte.', 'libuser-identity-perl': ' User::Identity är en Perl-modul som tillhandahåller en uppsättning\n informationsklasser med anknytning till en användare. Modulen försöker vara\n smart när det gäller standardvärden, konverteringar och kombinationer som ofta\n behövs.\n .\n Identiteterna implementerar ingen lagring och kan därför användas av alla\n Perl-program. Det är mer flexibelt än en XML-fil eller liknande. Du kan till\n exempel välja att lagra data med Data::Dumper, Storable, DBI, AddressBook med\n mera.'}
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
  (ROOT/'DDTP-nonqt-review-356.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
