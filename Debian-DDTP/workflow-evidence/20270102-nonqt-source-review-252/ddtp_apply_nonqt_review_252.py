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

TEXT={'libxmltv-perl': ('Moduler för XMLTV-filformatet för TV-listor', 'Clarified XMLTV modules and format.'), 'libots0': ('Open Text Summarizer – bibliotek', 'Preserved Open Text Summarizer name and shared library.'), 'libwacom-dev': ('Bibliotek för frågor om Wacom-modellers funktioner – utvecklingsfiler', 'Clarified tablet feature queries.'), 'python3-imageio': ('Bibliotek för att läsa och skriva bilddata (Python 3)', 'Corrected volumetric data terminology.'), 'libinput-dev': ('Bibliotek för hantering av inmatningsenheter och händelser – utvecklingsfiler', 'Clarified input event abstraction and headers.'), 'anthy': ('Japansk kana-kanji-konvertering – verktyg', 'Restored exact Anthy configuration path.'), 'libharfbuzz-gpu0': ('Textformningsmotor för OpenType – GPU-rasteriseringsbibliotek', 'Clarified GPU rasterization.'), 'libmsgpack-c2': ('Effektivt bibliotek för binär objektserialisering', 'Corrected binary serialization grammar.')}
PINNED={'libxmltv-perl': ('535d531c31303d1cbbd794604bb92400bc7cbf36aadf341bd007f09859778765', '5cac76386bbe398c7db3c827f2b27580c60e9a4ad1a99806305cddff1efc07e8'), 'libots0': ('ab29c7b4a515d9b8c71449bee33f199981407574b94dabf0225aba036c099055', 'f3e56d228ee00d201853d8e44964cec7a4540aa4a169c5cb28cc778185fba037'), 'libwacom-dev': ('7172afb1ada717e84843c275b6e8b63336da44f8723a8bee3cd4b09cc2b4345a', '12ce23e8d20a763c36ed626874fb34380a3492c4f543d1f82b79bd2045d815a1'), 'python3-imageio': ('c661f3aa8fca168dcbefc316d929541bd74fb1c4e86327b87e2ed562110186f7', '84b9a78534dc420916fae6da3c27cef007dfbe86ca38b7932f7501259a10519f'), 'libinput-dev': ('5bd310d6ee10f3d094e8fe6b9f7e86c0e7a802465eea1683063f8c81808da9de', '2865d8906180b8bea46a4e4a063a24d66b6cb7ba5fe96ee6162fc2ce16b72458'), 'anthy': ('f3496bab9b44ca8a38b9505830f7afa2b7991ac9eb972e3d18cfd9f69dcd4e9e', 'f8a48a73b14a9e876469d8740dcc396607ea55e9a70b629bae2f6c6df2ba36d8'), 'libharfbuzz-gpu0': ('12e48780b8f31f83cf6ceb6e557af48bfedd6191e04401556e4b939bdccc1fba', 'd55c3cbfe7f554166a7b36608d67e1ea3da56a8ad8d128c45ad1c6fd7a0d51f3'), 'libmsgpack-c2': ('97c7eff1f12d3e508612c3c73f3fefa0c375d228b8c1b5a2280bb50ca536d5cc', '9e84b9a48361797698c63904c8d746416c710f309c39ba4c7e79f228c0b75abe')}
LONGS={'libxmltv-perl': ' Samla in TV-listor, bearbeta dem och planera ditt TV-tittande. XMLTV är ett\n filformat för att lagra TV-listor, definierat i xmltv.dtd.\n .\n Detta paket innehåller Perl-modulerna som ingår i XMLTV, samt XMLTV DTD.', 'libots0': " Open Text Summarizer (OTS) läser en text och bestämmer vilka meningar som är viktiga och vilka som\n inte är det. Då skapar det en kort sammanfattning eller markerar\n huvudidén i texten (utmatningen kan vara HTML). OTS är m17n'd och fungerar med\n UTF-8-kodning.\n .\n Paketet innehåller ett delat bibliotek.", 'libwacom-dev': ' libwacom är ett bibliotek för att identifiera Wacom-ritplattor och deras\n modellspecifika funktioner. Det ger enkel tillgång till information som "är\n detta en inbyggd ritplatta med skärm", "vad är storleken på denna modell",\n etc.\n .\n Detta paket innehåller utvecklingsfilerna för libwacom.', 'python3-imageio': ' Imageio är ett Python-bibliotek som ger ett enkelt gränssnitt för att läsa och\n skriva ett brett utbud av bilddata, inklusive animerade bilder, video,\n volymdata och vetenskapliga format.\n .\n Detta paket tillhandahåller biblioteket för Python 3.', 'libinput-dev': ' libinput är ett bibliotek som hanterar inmatningsenheter för visningsservrar\n och andra program som behöver hantera inmatningsenheter direkt.\n .\n Det tillhandahåller identifiering och hantering av enheter samt bearbetning\n och abstraktion av händelser från inmatningsenheter för att minimera mängden anpassad inmatningskod\n användaren av libinput behöver för att ge den gemensamma uppsättningen av\n funktionalitet som användarna förväntar sig.\n .\n Detta paket innehåller headerfiler för utveckling.', 'anthy': ' Anthy är en kana-kanji-konverteringsmotor för japanska. Den konverterar hiragana\n text till blandad kana och kanji. Det är implementerat som ett bibliotek och lagrar\n privat information i ~/.anthy/.', 'libharfbuzz-gpu0': ' HarfBuzz är en implementation av OpenType Layout-motorn (även kallad layoutmotor)\n och den skriftspecifika logiken (även kallad formningsmotor).\n .\n Detta paket innehåller biblioteket för GPU-textrasterisering.', 'libmsgpack-c2': ' MessagePack är ett effektivt bibliotek för binär objektserialisering.\n Det gör det möjligt att utbyta strukturerade objekt mellan många språk,\n liksom JSON. Till skillnad från JSON är det mycket snabbt och kompakt.'}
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
  (ROOT/'DDTP-nonqt-review-252.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
