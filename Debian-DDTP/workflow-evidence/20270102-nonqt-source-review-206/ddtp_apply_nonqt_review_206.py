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

TEXT={'python3-libipa-hbac': ('Python 3-bindningar till FreeIPA:s HBAC-utvärderingsbibliotek', 'Preserved the HBAC evaluator identity.'), 'device-tree-compiler': ('Kompilator för platta enhetsträd', 'Corrected device-tree translation and DTS/DTB format description.'), 'python3-simplegeneric': ('Enkla generiska funktioner för Python 3', 'Corrected single-dispatch terminology and sentence structure.'), 'python3-psutils': ('Bibliotek för hantering av PostScript-dokument', 'Clarified page imposition and n-up printing.'), 'libfstrcmp0': ('Bibliotek för ungefärlig strängjämförelse – körtidsbibliotek', 'Corrected fuzzy comparison and runtime library terminology.'), 'libtelepathy-glib0t64': ('Telepathy-ramverk – GLib-bibliotek', 'Preserved Telepathy and telepathy-glib product spelling.'), 'libxpm-dev': ('X11-pixmapbibliotek (utvecklingsheaderfiler)', 'Corrected header-file terminology.'), 'ps2eps': ('Konvertera PostScript till EPS-filer (Encapsulated PostScript)', 'Clarified bounding boxes and EPS clipping.')}
PINNED={'python3-libipa-hbac': ('94cd402c1931a50bae45d3e5946daefb80f2b22d96c5ce84df6326847af449d0', '413e1d57b4bbf215e30535405a2659fba14edcc1517bb62702f2fa928f6f4a9e'), 'device-tree-compiler': ('0c69256e41f31a8830413b1049c345ee5e3f4e266e6f97645683b0e6adbfbd05', '5415da2d8d5075f7a59c2c7f2d14298895888be32cffef2d8a7713b80b7f3add'), 'python3-simplegeneric': ('9f75e36e3688ae3a3c1585ccca26f8cb0c8262d5b6e67bc5cf56f86a96726de8', '8857ce3ce16e55b38d49b17370fb3ff6afbb04f00b7fdf661394d5af29119d08'), 'python3-psutils': ('21d5ead4fc590d69e2bffc3c8ca4c6e4369a74318425a211259e12a30772111a', '24ded45bab691c9b042ab8ee556a305fabee9e3927bc546b7bfdc6dd45fb7e56'), 'libfstrcmp0': ('c6cc9374c04090df811b85c6071f18e5cf4bf28c5afc920a30a7a7683bf106f3', '87a343644c66381deed864906caad3580aafe993ba4af84e42133497d1119054'), 'libtelepathy-glib0t64': ('cca378d3259fca593597739f00ce98582bf842ffcb536cba1624c00520c5cb82', 'ece1496ad4128e0fa4da199a3125080e44a933a2d938990effb311990e0529a3'), 'libxpm-dev': ('13130755d85be2c9fb2df0fc506a52ce980d4b7b867953ddd0369deb6083acfd', 'd15886845d71532f490762834ae49a9d83deed9de59a5c160ba60acbcaa823a7'), 'ps2eps': ('3ed0a0e55dcadc6dd680df8a374eb5c5508b5d1050b5bec85574371357d56a82', '27574694f2c18d9a6a925f5802455a4498d37aed85383dbe436a454311a4025a')}
LONGS={'python3-libipa-hbac': ' libipa_hbac-python innehåller bindningarna som gör att Python-program kan\n använda libipa_hbac.\n .\n Detta paket installerar biblioteket för Python 3.', 'device-tree-compiler': ' Device Tree Compiler, dtc, tar ett enhetsträd i ett visst format som\n indata och ger ett enhetsträd i ett annat format som utdata för att\n starta kärnor på inbyggda system.\n .\n Vanligen är indataformatet "dts", ett källformat som kan läsas av\n människor, och utdata är en "dtb", ett binärformat.', 'python3-simplegeneric': ' Modulen simplegeneric låter dig definiera enkla generiska funktioner med\n enkel dispatch, liknande Pythons inbyggda generiska funktioner som len()\n och iter(). I stället för att använda särskilt namngivna metoder använder\n dessa generiska funktioner enkla uppslagstabeller, liknande dem som\n exempelvis pickle.dump() och andra generiska funktioner i Pythons\n standardbibliotek använder.\n .\n Detta paket innehåller bibliotekets Python 3-version.', 'python3-psutils': ' Bibliotek för psutils, en samling verktyg för att bearbeta\n PostScript-dokument. Det stöder val och omordning av sidor, däribland\n sidutskjutning för broschyrtryck och sammanfogning av sidor för n-up-tryck.', 'libfstrcmp0': ' Paketet tillhandahåller de delade filerna för ett körtidsbibliotek som\n kan användas för olika slags ungefärliga jämförelser av strängar och\n bytearrayer, inklusive breda teckensträngar och strängar med flerbytetecken.', 'libtelepathy-glib0t64': ' Detta paket innehåller telepathy-glib, ett GLib-baserat bibliotek för\n Telepathy-komponenter.\n .\n Telepathy är ett D-Bus-ramverk som förenar kommunikation i realtid,\n däribland snabbmeddelanden, röstsamtal och videosamtal. Det döljer\n skillnader mellan protokoll för att ge program ett enhetligt gränssnitt.', 'libxpm-dev': ' Bildformatet X PixMap är en utvidgning av det monokroma X BitMap-formatet\n som anges i X-protokollet. Det används ofta i traditionella X-program.\n .\n Paketet innehåller utvecklingsheaderfilerna för biblioteket libxpm4.\n Paketet är sannolikt till liten nytta för den som inte utvecklar program.', 'ps2eps': ' ps2eps är ett verktyg för att skapa Encapsulated PostScript-filer\n (EPS/EPSF) från vanliga PostScript-dokument med en sida. Det beräknar\n korrekta begränsningsrutor för EPS-filerna och filtrerar bort vissa\n särskilda PostScript-kommandosekvenser som kan ge felaktiga resultat på\n skrivare. EPS-filer behövs för att inkludera skalbar grafik i\n TeX-dokument eller till och med Word-dokument. Andra program, som\n ps2epsi, beräknar inte alltid begränsningsrutan korrekt eftersom värdena\n läggs på PostScript-stacken, som kan skadas av felaktig PostScript-kod.\n De kan också avrunda rutan så att delar av bilden klipps bort. Därför\n använder ps2eps en upplösning på 144 DPI för att få rätt begränsningsruta.'}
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
  (ROOT/'DDTP-nonqt-review-206.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
