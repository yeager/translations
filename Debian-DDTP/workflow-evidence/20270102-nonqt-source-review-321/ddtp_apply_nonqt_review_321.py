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

TEXT={'libocct-visualization-7.9': ('Modul för grafisk datavisualisering för Open CASCADE Technology', 'Preserve Open CASCADE Technology and clarify the module.'), 'thunderbird-l10n-es-es': ('Språkpaket för spanska (Spanien) till Thunderbird', 'Correct Swedish language-package grammar.'), 'dahdi-linux': ('DAHDI-telefonigränssnitt – delar för Linux användarutrymme', 'Clarify userspace components.'), 'libjakarta-servlet-api-java': ('Jakarta Servlet API', 'Correct Servlet terminology and request/response semantics.'), 'thunderbird-l10n-en-gb': ('Språkpaket för engelska (Storbritannien) till Thunderbird', 'Correct Swedish language-package grammar.'), 'python3-breezy': ('Distribuerat versionshanteringssystem – Python 3-bibliotek', 'Clarify Breezy library wording.'), 'r-cran-mitools': ('Verktyg för multipel imputering av saknade data', 'Use correct multiple-imputation terminology.'), 'libdrm-freedreno1': ('Gränssnitt i användarutrymmet till msm/kgsl-kärnans DRM-tjänster – körning', 'Correct userspace and kernel terminology.'), 'fonts-ipaexfont-gothic': ('Japanskt OpenType-typsnitt, IPAex Gothic', 'Clarify Japanese font metrics and style.'), 'librpmbuild10': ('Delat bibliotek för bygge av RPM-paket', 'Clarify the RPM build library.')}
PINNED={'libocct-visualization-7.9': ('6fff4904f366625b1a4d8fc6aec9f5f483317a33028285fc29ce01b39e76f311', '6a570795eebd9f18f1e809c29c36f226c10b5ae36005508bdeed6247ac4937f8'), 'thunderbird-l10n-es-es': ('1c042dcab34c44e3671b774d8b424bd6da3f43993f474475f29fb5a5594b20cd', '7d43f0663d67b0d8107bd37d2c7310d902841626e69c5613d9448527d68b38cb'), 'dahdi-linux': ('0f21a7cfd580a87b5370bb717e7b000ba432f8357e8d8190bb99efdae793f53d', 'ba997077597a8a64e7583aa2eb5948fdd76b7848b8197c91fb3ed79a0c887e0d'), 'libjakarta-servlet-api-java': ('0a0b592aba7e7fa639625713b714f8363a24015e8d5deed08f114df3ae27acef', '4fb8680a256046e71be044180b9b52eeb30212b3d887f06989b0b9b5b035dcf8'), 'thunderbird-l10n-en-gb': ('4fabc9cb74c785fd98af4a0c6683129de9e2781d549e75e4a802fda36dad9bd3', '8e0bb878182d2e0c5229a3f81226cfd27beb6478551b38c43d06e9a159e53f4f'), 'python3-breezy': ('1a21411bb9e5901509d7a5553732dd8a1f4f3ae7120dd4d208a05bcc50d1c1e2', 'f528a68f8669f4006fb7da48f4bc5b865a0b06887c613e04652937bbf8fbc2c7'), 'r-cran-mitools': ('7f15b0fbaa54e825273cf283b259faf980e50bf8ea53f79b17d4f231a4bd5319', '4646785604f1ba0c25839533b10259953059b88a19ba5a0191a452000b0558a1'), 'libdrm-freedreno1': ('0122081054ad6d9d8784aff40ef6a17de892a5fa2c72a74cf2715bf81d5b6081', '97f51fd17cbae0f68098ddeb1d909cf6b130e774887a078dbd3097209fb6cde2'), 'fonts-ipaexfont-gothic': ('993128313b6ae98113569503c348b67245a29e9c41fdc1c0ba876140b98daba6', '1f1857fc7505791a93784d374e0057b6227e910f609d2b233b15845a1f732c1c'), 'librpmbuild10': ('6763e63843c9fa37f8e67dea7c9a63eed2247cf8da986b79f920e0e733153443', 'f50636479f2630f7ba9e114e3f4576766b3fd211946786bbef48dab3a6510fbc')}
LONGS={'libocct-visualization-7.9': ' Open CASCADE Technology är en svit för modellering av 3D-ytor och solida objekt,\n visualisering, datautbyte och snabb applikationsutveckling. Det är en utmärkt\n plattform för utveckling av numeriska simuleringsprogram inklusive\n CAD/CAM/CAE, AEC och GIS, samt PDM-applikationer.\n .\n Detta paket tillhandahåller tjänster för visning av 2D- och 3D-grafik.\n .\n Detta paket innehåller följande delade bibliotek: TKService TKV3d TKOpenGl\n TKMeshVS TKD3DHost', 'thunderbird-l10n-es-es': ' Thunderbird är en e-postklient som lämpar sig för fri distribution.\n Thunderbirds mål är att skapa ett plattformsoberoende, fristående e-postprogram med hjälp av\n XUL-användargränssnittsspråket.\n .\n Detta paket innehåller lokalisering av Thunderbird på spanska (Spanien).', 'dahdi-linux': ' DAHDI (tidigare Zaptel) är ett gränssnitt för telefoniutrustning som används\n av t.ex. programvaran Asterisk PBX. dahdi-*-paketen innehåller\n DAHDI-kärnmodulerna och den nödvändiga konfigurationsmiljön.\n .\n Det här paket innehåller de minimala Linux-specifika delarna för användarutrymmet:\n udev-konfiguration, xpp-initialiseringsskript.', 'libjakarta-servlet-api-java': ' Servlet API är den Java-plattformsteknik som erbjuds för interaktion med\n webben. Servletar tillhandahåller en komponentbaserad, plattformsoberoende\n metod för att bygga webbaserade applikationer som genererar dynamiskt\n innehåll. Servletar hanteras av en servletbehållare och interagerar med webbklienter\n via en modell med begäran och svar.', 'thunderbird-l10n-en-gb': ' Thunderbird är en e-postklient som lämpar sig för fri distribution.\n Thunderbirds mål är att skapa ett plattformsoberoende, fristående e-postprogram med hjälp av\n XUL-användargränssnittsspråket.\n .\n Detta paket innehåller lokalisering av Thunderbird på engelska\n (Storbritannien).', 'python3-breezy': ' Breezy är ett distribuerat versionshanteringssystem som är utformat för att\n vara enkelt att använda och intuitivt, kunna anpassas till många filformat och\n arbetsflöden, vara tillförlitligt och lätt att utöka.\n .\n Detta paket innehåller Breezys Python 3-bibliotek.', 'r-cran-mitools': ' Verktyg för att utföra analyser och kombinera resultat från datauppsättningar med multipel imputering.', 'libdrm-freedreno1': ' Det här biblioteket implementerar gränssnittet i användarutrymmet till kärnans\n DRM-tjänster. DRM står för "Direct Rendering Manager", som är kärnutrymmesdelen\n av "Direct Rendering Infrastructure" (DRI). DRI används för närvarande på\n Linux för att tillhandahålla hårdvaruaccelererade OpenGL-drivrutiner.', 'fonts-ipaexfont-gothic': ' IPAex-typsnitten är JIS X 0213:2004-kompatibla OpenType-typsnitt, lämpliga\n för både visning och utskrift.\n .\n Dessa nya teckensnitt är utvecklade från IPA-teckensnitt för att ge den bästa\n balansen för den japanska dokumentationen blandat med västerländska tecken\n genom att följa japansk utskriftstradition. Japanska tecken (Kanji, Kana och\n interpunktionstecken) har fast teckenbredd med full bredd, och västerländska\n tecken har proportionell bredd.\n .\n Detta paket ger IPAex Gothic Font i stilen Gothic (sans serif).', 'librpmbuild10': ' RPM Package Manager (RPM) är ett kommandoradsdrivet pakethanteringssystem som\n kan installera, avinstallera, verifiera, göra förfrågningar om och uppdatera\n datorprogrampaket.\n .\n Detta bibliotek tillhandahåller ett gränssnitt för att bygga RPM-paket.'}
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
  (ROOT/'DDTP-nonqt-review-321.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
