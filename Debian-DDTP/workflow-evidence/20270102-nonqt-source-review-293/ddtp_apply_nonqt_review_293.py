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

TEXT={'libspiro1': ('Bibliotek för utformning av kurvor', 'Checked spline curvature terminology.'), 'libsedlex-ocaml': ('Unicode-anpassad lexergenerator för OCaml (körningsbibliotek)', 'Corrected Unicode lexer specification wording.'), 'libsnack-oss': ('Ljudtillägg till Tcl/Tk och Python/Tkinter – OSS-filer', 'Corrected sound extension and storage wording.'), 'bzip3': ('Efterföljare till bzip2 – verktyg', 'Corrected compression terminology.'), 'htmldoc': ('HTML-bearbetare som skapar indexerad HTML, PS och PDF', 'Corrected indexed document output.'), 'libghc-text-short-dev': ('Minneseffektiv representation av Unicode-textsträngar', 'Corrected memory representation and zero-copy terminology.'), 'liblablgtk3-ocaml': ('OCaml-bindningar för GTK+ version 3 (körning)', 'Corrected dynamic bytecode executable wording.'), 'libudfread-dev': ('UDF-läsarbibliotek (utvecklingsfiler)', 'Corrected development header wording.')}
PINNED={'libspiro1': ('f0e27989018826806ae197afac00e09b7293ad48ded99dc6355c3f86e1c32cf2', '4f57e06a20eddf91aecc572c6060b72739eb938ad5709deec62cf0e17d7e75e8'), 'libsedlex-ocaml': ('1915bdfc5a006bbda369f5b8b585d3de13c407917a3e5f982e2fada9e6e10e71', '83dc1a2e362b6648748fdc4c1d3590d5d25034b3e699151fe1f65686fb14a99b'), 'libsnack-oss': ('a5bf284727ffb1e6d0be9033c8df81b4a8b2d7060fa0427f35bed749c852b5e4', '9abb241c48afc13ad811229db364f772a8745534147a83326142522d642fdad7'), 'bzip3': ('0244cbca02430acaf3cdada587dc31c5eb75678b2772e2323a2a9c7d62d560cf', '103ce272d99c753798a7ce1373a5dbaaa17b930369596e16cc0779c423b9c898'), 'htmldoc': ('437544bf2efbd06e54ade78c77cb6d8fbaef79254860d6ff05898352325c1b7e', '5348fa49e1c519debd8d39714709b5dc74c588de8022ea67a4f2b65e7f8eae19'), 'libghc-text-short-dev': ('c9e25955f119a7ba25abaf0a20d0b45fa15708c04b9687ab5294e93a2b028863', '541e2491248f1d042f565715bea7695a64ce40f1affa125feab329f56eaf3c5f'), 'liblablgtk3-ocaml': ('0ab3d493f59bc09c8a1576594189b0fa9bb6b26be58131b89b1d9bb78e1535fb', 'e4a8dfbc9a6a80f79cdbbfe568e695147c72c7a954c13051513bb7e3b73b4ff2'), 'libudfread-dev': ('0597bd3eca569cca08e23f212ac69d487a79e6ae7ec42a689a9e531055542061', 'be7f8456dca33fdde749eb94c305e8d8c1d97a267c08588211381bdeac003157')}
LONGS={'libspiro1': ' Detta bibliotek tillhandahåller en mekanism för att rita mjuka konturer\n med konstant krökning vid splinekurvornas fogar.\n .\n Detta paket tillhandahåller körningsbiblioteket.', 'libsedlex-ocaml': ' En lexergenerator för OCaml som liknar ocamllex men stöder Unicode.\n Till skillnad från i ocamllex bäddas lexerspecifikationerna för sedlex in i\n vanliga OCaml-källfiler.', 'libsnack-oss': ' Snack är ett tillägg till skriptspråket Tcl/Tk som ger stöd för ljud.\n Det finns kommandon för att spela upp, spela in, redigera och även\n visualisera ljud. Snack stöder ljudobjekt i minnet samt filbaserat och\n strömmande ljud. Det hanterar filformat som WAV, AU, AIFF, MP3 och OGG\n Vorbis.\n .\n Detta paket innehåller bibliotek som använder OSS som ljudmotor.', 'bzip3': ' Ger högre kompressionsgrad och bättre prestanda tack vare en\n entropikodare med kontextblandning av ordning 0, snabb kod för\n Burrows-Wheeler-transformen som använder suffixarrayer och ett RLE-steg\n med Lempel Ziv+Prediction baserat på strängmatchning av LZ77-typ och\n kontextmodellering av PPM-typ.\n .\n Detta paket innehåller verktyg som använder libbzip3.', 'htmldoc': ' HTMLDOC är ett program för att skriva dokumentation i HTML och skapa\n indexerad HTML-, PostScript- eller PDF-utmatning med innehållsförteckningar.\n Det stöder det mesta av syntaxen i HTML 3.2 och delar av HTML 4.0 samt\n bilder i GIF-, JPEG- och PNG-format.', 'libghc-text-short-dev': " Detta Haskell-bibliotek tillhandahåller typen 'ShortText', som lämpar sig\n för att hålla många korta strängar i minnet. Förhållandet liknar det mellan\n 'ShortByteString' och 'ByteString'.\n .\n De viktigaste skillnaderna mellan 'Text' och 'ShortText' är att\n 'ShortText' internt använder UTF-8 i stället för UTF-16 och inte stöder\n delsträngar utan kopiering, vilket sparar 2 ord. Minnesåtgången för ett\n boxat 'ShortText'-värde är därför 4 ord, eller 2 ord när värdet är\n oboxat, plus längden på de UTF-8-kodade data som lagras.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.", 'liblablgtk3-ocaml': ' Detta är OCaml-bindningen för GTK+ version 3. GTK står för GIMP Toolkit,\n en verktygssats för flera plattformar för att skapa grafiska\n användargränssnitt.\n .\n Detta paket innehåller endast de dynamiska bibliotek som behövs för att\n köra dynamiska bytekodsexekverbara program.', 'libudfread-dev': ' Biblioteket kan läsa UDF-filsystem från bland annat råa enheter och\n avbildningsfiler.\n .\n Biblioteket skapas och underhålls av VideoLAN Project och används av\n projekt som VLC och Kodi.\n .\n Detta paket installerar endast filer som behövs för utveckling, såsom\n headerfiler och bibliotek.'}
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
  (ROOT/'DDTP-nonqt-review-293.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
