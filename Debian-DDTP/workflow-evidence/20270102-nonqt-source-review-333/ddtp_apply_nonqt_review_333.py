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

TEXT={'libdex-1-1': ('Bibliotek för uppskjuten körning', 'Corrected Swedish terminology, grammar and source meaning.'), 'libwings3': ('Window Makers egen uppsättning grafiska komponenter – körningsbibliotek', 'Corrected Swedish terminology, grammar and source meaning.'), 'gimagereader-common': ('Gemensamma filer för gImageReader', 'Corrected Swedish terminology, grammar and source meaning.'), 'python3-acoustid': ('Implementering av Acoustid-gränssnittet och Chromaprint-bindningar (Python 3)', 'Corrected Swedish terminology, grammar and source meaning.'), 'retroarch': ('Enkelt gränssnitt för biblioteket libretro', 'Corrected Swedish terminology, grammar and source meaning.'), 'elogind': ('Demon för användar-, plats- och sessionshantering', 'Corrected Swedish terminology, grammar and source meaning.'), 'idzebra-2.0-utils': ('Verktygsprogram för IDZebra', 'Corrected Swedish terminology, grammar and source meaning.'), 'kalgebra': ('Algebraisk grafräknare', 'Corrected Swedish terminology, grammar and source meaning.')}
PINNED={'libdex-1-1': ('b6f5b6ece89fbe2d5120811b58ba8af464f62313b16f31aa6b12a84a1c73f749', '7014eefc058147cd780eb71b5610f4a021cd71643385e10cf308429a93448f89'), 'libwings3': ('50fc5c8ab7c6b06e34091550910bcf042e58bfadf6244b3680582f84bbb939b3', 'd82e7b85c14fe000b53db37307c18646b3b62d557fcb8e640f48f68beeea30f8'), 'gimagereader-common': ('2e49088e5c178af728ea69380bf92f6c253e0fd684f8ac1ec78e05a171eb1972', 'fd62918076a55afb16fa660e9e992ca2658d9a5aaf969ced6e4162057efdb413'), 'python3-acoustid': ('59e634c26c7ed36964db4cf81ba99348595cbe1fa701212b6321f4550f9ad3a1', 'cfaf417541db4b15966a7779ab3883b0199fbd5efade62fb34a005170750d8f5'), 'retroarch': ('ba43c7900bc4ae6e8e70652e7f014df9a7bbed564a547db7b4f54efd09c01bb6', 'd0c3773420c38141ae703c9dd3bb35dee8a08cf8b95c08017674b6eda831949c'), 'elogind': ('0ba2c0e98d70a165fc27f8aa5411f147f0777ea28e25c93b55586fda1ea596c8', 'b3b1eb665df74aa0c749447241febc67a8b8f249c329b3c49987feac7396e095'), 'idzebra-2.0-utils': ('d3e80622e3236d4b582e5dd9788fe24da625c3dfa7a9456ddcee9c6f87533c32', '246b5dd94ab8e93815d4ede487c6d3e93928726c1a0d97a2d90f0597f1b6f93b'), 'kalgebra': ('9ea4bbde48a588d5afd36ade7c576f270ccff0ea8e39c82621468847036eba37', 'cb94378e48959b962d00600b14f87f2669afe08630c560bd829f5451ecefe6ca')}
LONGS={'libdex-1-1': ' Dex är ett bibliotek som stöder uppskjuten körning med det uttryckliga målet\n att integreras med GNOME- och GTK-baserade program. Det tillhandahåller\n byggstenar för att stödja futures på flera sätt med både skrivskyddade och\n skrivbara vyer. Integration med befintliga asynkrona API:er tillhandahålls\n också genom omslutande promises.\n .\n Fibrer gör det möjligt att skriva kod som ser synkron ut och anropar asynkrona\n API:er från GIO underliggande.', 'libwings3': ' WINGs (WINGs Is Not GNUstep) är en liten uppsättning grafiska komponenter med\n NeXTSTEP-liknande utseende och handhavande. Dess API är inspirerat av OpenSTEP\n och implementationen lånar några idéer från Tk. Det har en lagom stor\n uppsättning komponenter för att bygga små program som en CD-spelare eller\n något i stil med rxvt. Det används för grundläggande grafiska komponenter i\n fönsterhanteraren Window Maker.\n .\n Detta paket innehåller körningsbiblioteket libWINGs.', 'gimagereader-common': ' gImageReader är ett enkelt grafiskt gränssnitt till tesseract-ocr. Tesseract\n är förmodligen den mest träffsäkra programvaran med öppen källkod för optisk\n teckenigenkänning (OCR) och kan känna igen text på över 60 språk.\n .\n gImageReader stöder automatisk identifiering av sidlayout, men användaren kan\n också manuellt definiera och justera igenkänningsområdena. Det går att\n importera bilder från disk, skanningsenheter, urklipp och skärmdumpar.\n gImageReader stöder även PDF-dokument med flera sidor. Igenkänd text visas\n direkt intill bilden och grundläggande textredigering, däribland sökning och\n ersättning samt borttagning av radbrytningar, är möjlig. Stavningskontroll av\n utdatatexten stöds också om motsvarande ordböcker är installerade.\n .\n Detta paket innehåller gemensamma filer för GTK+- och Qt-varianterna av\n gImageReader.', 'python3-acoustid': ' Chromaprint och dess tillhörande webbtjänst Acoustid utgör ett\n ljudfingeravtryckssystem av hög kvalitet med öppen källkod. Detta paket\n tillhandahåller Python-bindningar för C-biblioteket Chromaprint samt ett\n gränssnitt till webbtjänsten.\n .\n Detta paket tillhandahåller Python 3-modulen.', 'retroarch': ' RetroArch är ett plattformsoberoende gränssnitt med öppen källkod för\n libretro-API:et. Det kan användas som ett modulärt system med flera\n emulatorer, en spelmotor, en mediaspelare och en teknisk 3D-demonstration.\n Dessa funktioner är tillgängliga genom libretro-kärnor.\n .\n Det tillhandahåller fyra inbyggda gränssnitt: Ozone, GLUI, RGUI och XMB.', 'elogind': ' elogind är en sessionshanteringsdemon som hämtats från systemd-projektets\n ”logind”.', 'idzebra-2.0-utils': ' IDZebra är en högpresterande, allmänt användbar motor för indexering och\n hämtning av strukturerad text. Den läser strukturerade poster i en mängd olika\n indataformat (t.ex. e-post, XML och MARC) och ger åtkomst till dem genom\n exakta booleska sökuttryck och relevansrankade fritextfrågor.\n .\n Detta paket innehåller IDZebra-verktyg som indexeringsverktyget ”zebraidx” och\n servern ”zebrasrv”.', 'kalgebra': ' KAlgebra är en algebraisk grafräknare med stöd för 3D-grafer och märkspråket\n MathML.\n .\n Detta paket ingår i KDE:s utbildningsmodul.'}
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
  (ROOT/'DDTP-nonqt-review-333.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
