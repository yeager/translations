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

TEXT={'python3-pyocr': ('Python-omslagsmodul för OCR-motorer (Python 3)', 'Corrected OCR wrapper and bounding box wording.'), 'python3-matrix-common': ('Gemensamma Python-verktyg för Matrix-infrastrukturen', 'Corrected shared utility terminology.'), 'valac': ('Språk liknande C# för GObject-systemet', 'Corrected compiler and header file terminology.'), 'gsettings-desktop-schemas-dev': ('Utvecklingsfiler för skrivbordsövergripande GSettings-scheman', 'Corrected desktop-wide schema wording.'), 'libftdi1-dev': ('Utvecklingsfiler för libftdi1', 'Corrected development header terminology.'), 'libgen-ocaml': ('Enkla, effektiva iteratorer för OCaml (körningsbibliotek)', 'Clarified restartable and consumable iterators.'), 'libmodulemd2': ('C-bibliotek för hantering av modulmetadatafiler', 'Corrected module metadata interface wording.'), 'node-eventemitter3': ('Högpresterande händelsehanterare för Node.js', 'Clarified drop-in replacement and compatibility.')}
PINNED={'python3-pyocr': ('f55f9ddeb5b3dea15f3ae8e044cc35346d9ea2c9a5949654e519d217642fc555', 'ac5602a017dff1476289913e7496579b810ecaffa1b693c08c18d54580a23115'), 'python3-matrix-common': ('8423fdaea81570fbec538180e79717c9b61b295a455db2b47508b0cf812d89bd', 'd9291665e5d35182bf630379a073df33c709864cdf051904deb15f277f731fb1'), 'valac': ('eb96189f0c0276c7487d22bd5ff292845ac8f8a3ccd503496bb8ecb40092bbd8', '3cbe36d222235c2c9d3cebc19b81211f4c31b99b9d1085bb5e928fe7f8b8c664'), 'gsettings-desktop-schemas-dev': ('b76f9fdff24bcf9873752b928c4c6753670df97549e822cb84cdd32145925a18', 'e1702d0b07d636e59859278f1dd5a6d9bb75b5664304f58b87dce0289d835731'), 'libftdi1-dev': ('100272243296f9ca2d8404589e6c8a3e8817f81325c4a49153dad524b817480b', '5da148d569896fd80562a8481208ad6af2c515739eca450996bbce924895c0ec'), 'libgen-ocaml': ('0a5dadf35f867d15c46bdbac846ec0dcb5f4793209da6853f35cea8cdb634927', '2b44de5bf0fa7899c4c193a26e7da72ce308032ebb4ca819af2e9ae584ff228f'), 'libmodulemd2': ('3d281c3666a90c7a2468247628fb9fec25448176702a280c1cc4385c9658a5a6', 'f911415d8e1f692fb8688b8a5349fb435b9b74b82d43d11fc75ad4332661c341'), 'node-eventemitter3': ('d972d6cab0afea20db73b118c749ad549f6b6ab8487ac944ebf689ac7c8098ca', '29a922dee24df8025c9f7036e7e3dedc0332529124d3aa613d14ceb531275c0f')}
LONGS={'python3-pyocr': ' PyOCR är en omslagsmodul för verktyg för optisk teckenigenkänning (OCR) i\n Python. Den hjälper alltså till att använda OCR-verktyg från ett\n Python-program.\n .\n PyOCR kan användas som ett omslag för Googles Tesseract-OCR eller\n Cuneiform. Det kan läsa alla bildtyper som Pillow stöder, däribland jpeg,\n png, gif, bmp och tiff. Det stöder också data om avgränsningsrutor.\n .\n Detta är Python 3-versionen av paketet.', 'python3-matrix-common': ' Detta paket tillhandahåller gemensamma Python-verktyg för delar av\n Matrix-infrastrukturen, såsom Synapse, Sydent och Sygnal.\n .\n Detta paket är endast för Python 3.', 'valac': ' Vala är ett nytt programmeringsspråk som syftar till att ge utvecklare av\n GNOME moderna språkfunktioner utan ytterligare krav på körtid och utan att\n använda ett annat ABI än program och bibliotek skrivna i C.\n .\n valac, Valas kompilator, är en självvärdande kompilator som översätter\n Vala-källkod till C-källkod och headerfiler. Det använder GObjects typsystem\n för att skapa klasser och gränssnitt som deklareras i Vala-källkoden.\n Paketet innehåller också de körbara programmen vala-gen-introspect och\n vapigen, som automatiskt genererar Vala-bindningar.', 'gsettings-desktop-schemas-dev': ' gsettings-desktop-schemas innehåller en samling GSettings-scheman för\n inställningar som delas av olika komponenter på ett skrivbord.\n .\n Detta paket innehåller utvecklingsfilerna.', 'libftdi1-dev': ' Detta bibliotek kan kommunicera med FTDI:s USB-kretsar av typerna FT232BM,\n FT245BM, FT2232C, FT2232D, FT245R, FT232H och FT230X från användarrymden.\n Det använder libusb 1.0 för att kommunicera med kretsarna.\n .\n Detta paket innehåller de headerfiler och det statiska bibliotek som behövs\n för att kompilera program som använder libftdi1.', 'libgen-ocaml': ' Iteratorer för OCaml, både omstartbara och förbrukningsbara.\n Implementationens enkelhet och prestanda är väl avvägda.', 'libmodulemd2': ' API:t libmodulemd tillhandahåller ett gränssnitt för att hantera\n metadatafiler som beskriver de modulära arkiv som införts i Fedora-projektet\n och Red Hat Enterprise Linux.\n .\n Detta paket innehåller det delade biblioteket.', 'node-eventemitter3': ' EventEmitter3 har mikrooptimerats för olika kodvägar och är en av, om\n inte den snabbaste, EventEmitter-implementationerna för Node.js och\n webbläsare. Modulen är API-kompatibel med den EventEmitter som följer med\n Node.js, men det finns några mindre skillnader.\n .\n Den kan ersätta befintliga EventEmitter-implementationer direkt och är\n snabbare. EventEmitter är skriven i ECMAScript 3 och fungerar därför i de\n äldsta webbläsare och Node.js-versioner som man kan behöva stödja.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.'}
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
  (ROOT/'DDTP-nonqt-review-292.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
