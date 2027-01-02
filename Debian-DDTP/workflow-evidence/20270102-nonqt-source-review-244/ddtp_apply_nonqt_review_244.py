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

TEXT={'libopencv-highgui-dev': ('Utvecklingsfiler för libopencv-highgui410', 'Corrected OpenCV headers and compilation terminology.'), 'ratbagd': ('D-Bus-demon för muskonfiguration', 'Clarified D-Bus mouse settings.'), 'networkd-dispatcher': ('Tjänst för ändringar i anslutningsstatus för systemd-networkd', 'Clarified dispatcher limitations.'), 'emacs-pgtk': ('GNU Emacs-redigerare med grafiskt GTK+-gränssnitt (GUI) för Wayland', 'Clarified graphical interface and PGTK comparison.'), 'libopencv-features2d-dev': ('Utvecklingsfiler för libopencv-features2d410', 'Clarified feature detection library and headers.'), 'libantlr3-runtime-java': ('Körtidsbibliotek för ANTLR 3', 'Translated runtime and parser terminology.'), 'libgdcm-dev': ('Utvecklingsbibliotek och headerfiler för Grassroots DICOM', 'Corrected DICOM names, headers and language names.'), 'libhttp-entity-parser-perl': ('PSGI-kompatibel HTTP-entitetsparser', 'Preserved HTTP parser identifiers and formats.')}
PINNED={'libopencv-highgui-dev': ('17dea6943a185de72a31b908b7ca7798a010af8fc671bd60e9e78f041810c5da', 'c52eb4bf1c96868d2bb0498b06f42545e7d4e7ceba14aeed936c648babe1bc2b'), 'ratbagd': ('95403ab7fc70926fb5540fa271facf9abda5b8cc66e2c4dac789a57b56c042bb', 'f684db2a1d3e437bc6cc873e19a4a848a1bf83906253a3d449fc4abff09faa49'), 'networkd-dispatcher': ('835f641f68c001874b7992242283e689a5291b2adb13ccb90f7f9fc330301de7', '719cb609b4e54aa46325bda257037c10ba26ce31ee5d24bcd6a224ee3d7a1bce'), 'emacs-pgtk': ('5b41b5f81ef379f8bc66aeb94979c51f0a8a0eb7891d3ff04f0a32e6d19db59e', 'a2e7432bab4a76664bf63c503f775f317b4849c3945fff3ef74507296dc9125e'), 'libopencv-features2d-dev': ('55a1f9b34755a7cfbbf66aea4ca51b6532614aab4bc0d2824d0a2df53a2275ef', '134572e1a8b9508da13f86bbeab0de4a5dd2e0e4aeb3e62a0f96794a4b3e1c1e'), 'libantlr3-runtime-java': ('4fa62dbf0fa60a1b062a7ee0185f33f55e052b6a242b349fea82db86c532feb1', 'd367f82eed1a820c360369448fab3d9de7ca20be7015e7b1db2acb8fbdbeae56'), 'libgdcm-dev': ('97437d50286fa7ca42976e81cae4779e5cd4593733de2452e3676dcc3693316a', '7a4b97c1b23c9419e274e23e4dd9b6ffcc98b0c32102b5fb738ec23ecfa8cff3'), 'libhttp-entity-parser-perl': ('9612377d311a2b30dcdf3c334af3929713d75f173bea6aae7fcdd6f7fb704841', '6f2ba4b766e6831c9e9d23b4fde0b08b3f69244425651fc467f532af548b0d2a')}
LONGS={'libopencv-highgui-dev': ' Detta paket innehåller headerfiler och statiska bibliotek som behövs för att\n kompilera program som använder bibliotek för grafiska gränssnitt på hög\n nivå (GUI) och medieinmatning och utmatning i OpenCV (Open Computer Vision).\n .\n Open Computer Vision Library är en samling algoritmer och exempelkod för olika\n datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image\n Processing Library) och kan använda IPP (Intel’s Integrated Performance\n Primitives), om det finns tillgängligt, för bättre prestanda.\n .\n OpenCV tillhandahåller plattformsoberoende datatyper och operatorer på låg\n nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och\n analys, strukturanalys, rörelseanalys, objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.', 'ratbagd': ' ratbagd ger åtkomst via D-Bus till inställningar som tillhandahålls av libratbag,\n såsom DPI och knappmappningar på spelmöss.\n .\n För närvarande stöder den vissa möss från Etekcity, G.Skill, Roccat och\n SteelSeries, de flesta spelmöss från Logitech samt vissa tangentbord och\n icke-spelmöss från Logitech.', 'networkd-dispatcher': ' Networkd-dispatcher är en distributionsdemon för ändringar i anslutningsstatus\n för systemd-networkd. Den liknar NetworkManager-dispatcher, men är mycket mer\n begränsad i de typer av händelser den stöder på grund av systemd-networkds\n begränsade funktioner.', 'emacs-pgtk': ' GNU Emacs är en utbyggbar, självdokumenterande textredigerare. Det här paket\n innehåller en version av Emacs med ett grafiskt användargränssnitt baserat på\n GTK+ för Wayland.\n .\n Om du enbart använder X11 bör du i stället installera emacs-gtk. PGTK-porten\n fungerar sämre än standardversionen av GTK+ i flera avseenden.', 'libopencv-features2d-dev': ' Detta paket innehåller headerfiler och statiska bibliotek som behövs för att\n kompilera program som använder OpenCV (Open Computer Vision) bibliotek för egenskapsdetektering (Feature Detection)\n och extrahering av deskriptorer (Descriptor Extraction).\n .\n Open Computer Vision Library är en samling algoritmer och exempelkod för olika\n datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image\n Processing Library) och kan använda IPP (Intel’s Integrated Performance\n Primitives), om det finns tillgängligt, för bättre prestanda.\n .\n OpenCV tillhandahåller plattformsoberoende datatyper och operatorer på låg\n nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och\n analys, strukturanalys, rörelseanalys, objektspårning, objektigenkänning,\n kamerakalibrering och 3D-rekonstruktion.', 'libantlr3-runtime-java': ' ANTLR, ANother Tool for Language Recognition, tidigare PCCTS, är ett\n språkverktyg som tillhandahåller ett ramverk för att konstruera igenkännare,\n kompilatorer och översättare från grammatiska beskrivningar som innehåller\n C++- eller Java-åtgärder. [Du kan använda PCCTS 1.xx för att generera\n C-baserade tolkar.]\n .\n Det här paket innehåller det körtidsbibliotek som krävs för att köra de\n parsrar som genereras av ANTLR 3.', 'libgdcm-dev': ' Grassroots DiCoM är ett C++- bibliotek för medicinska DICOM-filer. Det är\n automatiskt försett med bindningar till Python/C#/Java (med SWIG). Det stöder RAW, JPEG\n (med eller utan förlust), J2K, JPEG-LS, RLE och deflate-komprimering.\n .\n Headerfiler och statiska bibliotek för libgdcm. Dessa behövs inte för att använda\n GDCM, men behövs för att bygga insticksprogram eller program som länkar mot libgdcm.', 'libhttp-entity-parser-perl': " HTTP::Entity::Parser är en PSGI-kompatibel HTTP-entitetsparser. Den här modulen\n är också kompatibel med HTTP::Body. Till skillnad från HTTP::Body läser\n HTTP::Entity::Parser HTTP-entiteter från PSGI:s miljö $env->{'psgi.input'} och\n parsar dem. Den här modulen stöder application/x-www-form-urlencoded,\n multipart/form-data och application/json."}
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
  (ROOT/'DDTP-nonqt-review-244.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
