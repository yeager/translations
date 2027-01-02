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

TEXT={'xserver-xorg-video-sisusb': ('X.Org X-server – bildskärmsdrivrutin för SiS USB', 'Corrected display driver wording.'), 'libevdi1': ('Klientbibliotek för drivrutinen Extensible Virtual Display Interface', 'Clarified virtual display and client library.'), 'libgnome-qr-gtk-4-0': ('Hjälpbibliotek för QR-koder i GTK4 – körningsfiler', 'Corrected GTK widget grammar.'), 'wportuguese': ('Ordlista för europeisk portugisiska', 'Checked dictionary provenance.'), 'libxml++2.6-2v5': ('C++-gränssnitt till GNOME:s XML-bibliotek (libxml2)', 'Corrected C++ wrapper and XML parser terminology.'), 'libbluray-dev': ('Bibliotek med stöd för Blu-ray-uppspelning (utvecklingsfiler)', 'Corrected playback support and development files wording.'), 'fonts-tlwg-sawasdee-ttf': ('TrueType-typsnittet Thai Sawasdee', 'Corrected font description.'), 'libjformatstring-java': ('Kontroll av Java-formatsträngar vid kompilering', 'Corrected compile-time checking terminology.')}
PINNED={'xserver-xorg-video-sisusb': ('640a8b0ccd4769c2e06c04b3fabe175db45511e1161e04673ba4df2e26db6324', 'eaeaf0e90954b19b18f670e454f6eab9ef7a70971efebab99e722ad71ff0c41b'), 'libevdi1': ('f1ad7889cbb153fb20033416d923c4e765158d29ce5c16df8593d79170bfcb41', 'd361ff22f158979168ec22f170dec8720ba9196f78bf44db56b99b5330b4dab3'), 'libgnome-qr-gtk-4-0': ('6f1a43585541eb2d8e39c63df1037c0f333ef1ecb2053c42449fc591373266b7', '29a38c9be7f35290c7983e368d2b33873384548d147988b9311acf43116b5500'), 'wportuguese': ('dbfb1270d9c673477f8a5ee8930a2aeb29f4bc6d89020bb617cf4964a97b92b5', '7bab264f7c6900e9122f29efbae805c9592ac183f2f4a89ab5661145e0bf463e'), 'libxml++2.6-2v5': ('8918efadea216f061e58a0b0778ebd608dd11990a786ff29e836e0aff0f256cd', 'e879d7b6233ad312f04974d2fa001e8895ef74e52d367c48002e53c7d64a5a35'), 'libbluray-dev': ('cf4f639bd40fa96afbbf0d9e57cfe67079434b638211e091ac8b798a0c552352', '499dd8870cd37f1e965e2130eab6a3d4ff70ffb2949bf74b7e762e2670b9b146'), 'fonts-tlwg-sawasdee-ttf': ('e0261b6e20e34d2ee74f27aa5af4728dc0082bc3b1299d5fe75ef22e5846521b', 'c60645a035183518084e3dab18f7da505815aae2233f5a5745ddc3d45d3ec531'), 'libjformatstring-java': ('f9b0ba5e27035056340442684aa4a9ad57e9829f62a4e62fa21633afa8ec7d91', '181d4ec8cb85f9b90ffebe4adc5cf70b26d61e3c0dacdedef8ad305204fdf2ce')}
LONGS={'xserver-xorg-video-sisusb': ' Detta paket tillhandahåller drivrutinen för SiS videonheter anslutna via\n USB.\n .\n Detta paket är byggt från drivrutinsmodulen xf86-video-sisusb för X.org.', 'libevdi1': ' Extensible Virtual Display Interface (EVDI) är en Linux-kärnmodul som\n möjliggör hantering av flera skärmar och låter användarprogram styra vad som\n händer med bilden. Det är i huvudsak en virtuell skärm som ett program som\n använder libevdi kan lägga till, ta bort och ta emot skärmuppdateringar för.\n .\n Modulen och biblioteket är en del av utvecklingsarbetet med DisplayLink\n för Ubuntu, som möjliggör stöd för DisplayLink USB 3.0-enheter på Ubuntu.\n .\n Observera att detta INTE är en komplett drivrutin för DisplayLink-enheter.\n .\n Detta paket installerar klientbiblioteket för kommunikation med\n evdi-kärnmodulen.', 'libgnome-qr-gtk-4-0': ' Samlingen gnome-desktop tillhandahåller olika hjälpfunktioner som används\n i flera delar av GNOME-skrivbordet men som saknar ett tillräckligt\n stabilt API för att ingå i centrala bibliotek som GLib och GTK.\n .\n Detta bibliotek tillhandahåller verktyg för att skapa GTK-komponenter för\n QR-koder.', 'wportuguese': ' Detta paket innehåller filen /usr/share/dict/portuguese med en lista över\n portugisiska ord med europeisk stavning. Den kommer från ordboken\n ispell.pt, som har tagits fram av informatikavdelningen vid Minho-\n universitetet i Portugal.', 'libxml++2.6-2v5': ' Libxml++ är en C++-omslagsmodul för XML-parserbiblioteket libxml2, även\n känt som GNOME:s XML-bibliotek. Det har SAX- och DOM-liknande API:er men\n försöker inte följa DOM-specifikationen exakt, eftersom den inte är\n riktad mot C++. Dess API är mycket enklare än det underliggande C-API:t\n för libxml.\n .\n Detta paket innehåller delade bibliotek.', 'libbluray-dev': ' libbluray är ett bibliotek med öppen källkod för uppspelning av\n Blu-ray-skivor i mediespelare som VLC och MPlayer. Forskningsprojektet\n utvecklas av ett internationellt team av utvecklare från Doom9. libbluray\n integrerar navigering, tolkning av spellistor, menyer och BD-J.\n .\n Obs! De flesta kommersiella Blu-ray-skivor är begränsade med AACS- eller\n BD+-teknik och biblioteket räcker inte för att spela upp dessa skivor.\n .\n Detta paket tillhandahåller de filer som behövs för utveckling.', 'fonts-tlwg-sawasdee-ttf': ' Paketet tillhandahåller det dekorativa thailändska typsnittet Sawasdee\n från TLWG i TrueType-format.\n .\n Typsnittet har rundade thailändska tecken för dekoration. Det kan också\n användas för stilren brödtext.', 'libjformatstring-java': ' Detta projekt bygger på Suns implementation av java.util.Formatter. Det\n är utformat för att vid kompileringen kunna kontrollera om användningen\n av en formatsträng kommer att ge fel vid körning.'}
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
  (ROOT/'DDTP-nonqt-review-278.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
