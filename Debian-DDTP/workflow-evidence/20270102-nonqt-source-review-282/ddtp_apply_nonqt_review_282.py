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

TEXT={'winff-data': ('Datafiler för WinFF', 'Corrected video formats and WinFF wording.'), 'xnest': ('Nästlad X-server', 'Corrected nested X server terminology.'), 'libghc-vector-stream-dev': ('Effektiva strömmar', 'Clarified monadic stream fusion.'), 'libgl2ps-dev': ('GL2PS-bibliotek för vektorutmatning i OpenGL – utvecklingsfiler', 'Corrected vector rendering terminology.'), 'libgraphics-ocaml': ('Grafikbibliotek för OCaml – körningsfiler', 'Corrected drawing primitives.'), 'libopenjfx-jni': ('JavaFX/OpenJFX – klientplattform för Java (inbyggda bibliotek)', 'Corrected native libraries and API casing.'), 'node-parse-ms': ('Tolka millisekunder till ett objekt', 'Clarified duration field format.'), 'libencode-hanextra-perl': ('Perl-modul med ytterligare kinesiska teckenkodningar', 'Corrected encoding and module grammar.')}
PINNED={'winff-data': ('fd7fbbb524e9497b5719d60a3b061cae79f77596a730c32190d5aa576d8e3362', '3562640d69703a97164d7eb3c1ce74dccdf7411dc67abe5609d549064acba1cb'), 'xnest': ('8d7577dc002d23d81db2f4f314bef03834707d3de059b17133d6d91bd6e520c9', '12b09002c5ec5a9b67f064e6f6d759936ea3a54824f16d4f1a9012e01cd44078'), 'libghc-vector-stream-dev': ('d09771be310e14ca98931f7eeb97d55fa4992f89be9a34233b43e99ad623d3a1', '54963b5f1631718c028a2f3668cbca2d98e75d35cf6cd84e0ef7d3f54aaedc94'), 'libgl2ps-dev': ('44d154012d47f4e2ed670bfbba0a79c8ee06f5c7c2aa50caf7b3958ddbfe8504', '8edef8e3648538999e46c7854346548fe621c6ada0b30c782733ea07ce883175'), 'libgraphics-ocaml': ('03d0522d19b634feada97957b100d79cebcf5925e82fdc83ca8e64aab9412c6d', '380a28a88f9c96d278e4542df3f14ca4987c2b0aff681cc30da014db8e373f5f'), 'libopenjfx-jni': ('78ccbe1e82e95d8e9e516c3f2d97f0fb422323f24e880fb5400aac52688b6862', '58402d19dd57afe44bfe185636111e5e4a434eb344a2581fb44471db5c37f77d'), 'node-parse-ms': ('15d50105b1cd91598bc7f357b817c11db6ed0862b2405d8896496f97ad34e7a9', 'b33a6d49fa120d79599e4e35875a5db1f139e126b1887e3516103dd523b52a6b'), 'libencode-hanextra-perl': ('37b80c9d52ab4d62d600bf589b3421b8f9d08cf0ab9eb6770d49a4fb9f15c5e5', '6d1662e4d44631835f6009a6186359af273c9296d120bf9ef0a24e4d0ce53739')}
LONGS={'winff-data': ' WinFF är ett grafiskt användargränssnitt för FFmpeg eller avconv. Det kan\n konvertera nästan alla videofiler som FFmpeg eller avconv kan konvertera.\n WinFF kan konvertera flera filer till flera format på en gång. Du kan\n exempelvis konvertera MPEG-, FLV- och MOV-filer till AVI (eller till\n DVD/VCD-format, MPEG eller 3gp med mera) samtidigt.\n .\n Detta paket innehåller de gemensamma filerna för de olika varianterna av\n WinFF.', 'xnest': ' Xnest är en nästlad X-server som vidarebefordrar alla sina förfrågningar\n till en annan X-server, där den körs som klient. Det innebär att den visas\n som ett annat fönster i din aktuella X-session. Xnest förlitar sig på sin\n överordnade X-server för teckensnittstjänster.\n .\n Xephyr rekommenderas i stället för Xnest.\n .\n Mer information om X.Org finns på:\n <URL:https://www.x.org>\n .\n Detta paket är byggt från X.org-modulen xserver.', 'libghc-vector-stream-dev': ' Enkla men kraftfulla monadiska strömmar som utgör ryggraden i\n funktionaliteten för fusion i paketet vector.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'libgl2ps-dev': ' GL2PS är ett C-bibliotek som tillhandahåller vektorutmatning av hög\n kvalitet för alla OpenGL-program. Den främsta skillnaden mellan GL2PS och\n andra liknande bibliotek är användningen av sorteringsalgoritmer som kan\n hantera skärande och utdragna polygoner samt icke-greniga objekt. GL2PS\n erbjuder avancerad jämn skuggning och textåtergivning, bortsortering av\n osynliga primitiver, blandad vektor- och bitmappsutmatning och mycket mer...\n .\n GL2PS kan för närvarande skapa filer i PostScript (PS), Encapsulated\n PostScript (EPS), Portable Document Format (PDF) och Scalable Vector\n Graphics (SVG), liksom LATEX-filer för textfragment. GL2PS ger också\n begränsat, experimentellt stöd för Portable LaTeX Graphics (PGF).\n Att lägga till nya vektorformat för utmatning bör vara relativt enkelt.\n Du kan också använda programmet pstoedit för att omvandla PostScript-filer\n från GL2PS till många andra vektorformat som xfig, cgm och wmf.\n .\n Detta paket innehåller utvecklingsfilerna som behövs för att kompilera\n programvara som använder libgl2ps-API:t.', 'libgraphics-ocaml': ' Grafikbiblioteket tillhandahåller en uppsättning portabla ritprimitiver.\n Ritningen sker i ett separat fönster som skapas när Graphics.open_graph\n anropas.\n .\n Detta paket innehåller körningsfiler.', 'libopenjfx-jni': ' JavaFX/OpenJFX är en uppsättning grafik- och medie-API:er som gör det\n möjligt för Java-utvecklare att utforma, skapa, testa, felsöka och distribuera\n avancerade klientprogram som fungerar konsekvent på olika plattformar.\n .\n Detta paket innehåller de inbyggda biblioteken för libopenjfx-java.', 'node-parse-ms': ' Detta paket konverterar millisekunder som indata till formatet\n dagar:timmar:minuter:sekunder:millisekunder.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'libencode-hanextra-perl': ' Perl 5.7.3 och senare levereras med en tillräcklig uppsättning kinesiska\n kodningar, inklusive de vanligt använda CP950, CP936 (även känd som GBK),\n Big5 (alias för Big5-Eten), Big5-HKSCS, EUC-CN, HZ och ISO-IR-165. Antalet\n kinesiska kodningar är dock mycket stort, och fullständig täckning skulle\n lätt öka storleken på Perl-distributionen med flera megabyte. Den här\n modulen försöker därför tillhandahålla resten.\n Om du använder Perl 5.8 eller senare laddar Encode::CN och Encode::TW\n automatiskt de extra kodningarna åt dig. Du behöver därför inte uttryckligen\n skriva ”use Encode::HanExtra” om du redan använder någon av dem.'}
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
  (ROOT/'DDTP-nonqt-review-282.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
