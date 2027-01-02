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

TEXT={'thunderbird-l10n-it': ('Italienskt språkpaket för Thunderbird', 'Clarified cross-platform mail client and Italian localization.'), 'libfmt-dev': ('Snabbt typsäkert formateringsbibliotek för C++ – utvecklingsfiler', 'Corrected type-safe formatting and build files.'), 'libgdal-dev': ('Bibliotek för abstraktion av geospatiala data – utvecklingsfiler', 'Corrected raster/vector data terminology and product names.'), 'libmaven-resolver-java': ('Bibliotek för hantering av Java-artefaktarkiv', 'Clarified Maven artifact resolution.'), 'libreoffice-lightproof-en': ('Grammatikkontroll med Lightproof för LibreOffice (engelska)', 'Preserved Lightproof product name and grammar checker.'), 'openni-utils': ('Felsöknings- och testverktyg för OpenNI-ramverket', 'Clarified sensor modules and testing tools.'), 'compiz-plugins-main': ('Insticksprogram för Compiz Reloaded – huvudsamling', 'Corrected graphics hardware and plugin terms.'), 'marble': ('Virtuellt jordklot och världsatlas', 'Clarified globe and desktop interface.')}
PINNED={'thunderbird-l10n-it': ('cd0dd4411829e226ccb102c02fdd0cc83e2897e97128ffeca01c0404b56057b3', 'a0265e5d31efc4ed3afb2a376b969ed9dcfa17b8587e188bdcb4c9c74de45c23'), 'libfmt-dev': ('149287e5562bdf41bb6b1f6a740017c9349b7ceac2e9ca6ab79102ffa37f7ffd', '971bfe4ca95f7c388ef8114a3a28b94748011748e33255d104d1126df4e90e58'), 'libgdal-dev': ('53fc9bed971500d3831ed9a1cf8a33bf95461e87f05fc4a1ebf25c061a280a2f', 'ef9610550023f5643293e6b2eb42683ccaf5a580b1ab27f6207aeabd0e34aa9e'), 'libmaven-resolver-java': ('ad54549444d50d30863148aabffe53d846ca876522cff69612b0b02205debb26', 'e5632e8dd657a3c56552a14bea1a6be5f9e75619d64e41ff62f316157555701e'), 'libreoffice-lightproof-en': ('18680ed4762a8b0fa163adf4330e3d6e1605f840c7c23bc7dabafdd90d160ad0', 'db2b84add839b79130028448a876ec2d432f7d0d54d73969f0a9cf7edceddc96'), 'openni-utils': ('140f53850cf900a052b4f612ef93a7d3ae99b058d19d845a3dc3fac45aa4339b', '75d86b350acf07317ed76188533c0c8aa9665ba1234e7384dab641ba5afde02c'), 'compiz-plugins-main': ('90151360b98ba9a0931e86cf7631c7b87fb2d09f1a7d6931e40818a3239ef7df', 'c9f6baafa847e8192c9b77a60a446b6dd34bd8f10bd6d4ad02dd9ede9acb1186'), 'marble': ('f645cf3bdd7f77c4fef656ad5af117a7555e5dd9dddd57f90eeadf4f349828ba', '430123331e369728ec57e89f33a776655849d8a0c02da000c1d54a43bc755f7a')}
LONGS={'thunderbird-l10n-it': ' Thunderbird är en e-postklient som lämpar sig för fri distribution.\n Målet med Thunderbird är att skapa ett fristående e-postprogram med hjälp av\n XUL som språk för användargränssnittet.\n .\n Detta paket innehåller lokalisering av Thunderbird på italienska.', 'libfmt-dev': ' Detta bibliotek tillhandahåller snabb, typsäker, liten, ersättning med stöd för C++11 för (s)printf och relaterade funktioner. I vissa fall är det märkbart\n snabbare än boost::format, boost::lexical_cast och även sprintf.\n .\n Detta paket innehåller utvecklingsfiler: headerfiler, CMake-konfigurationsfiler\n och pkg-config-filen.', 'libgdal-dev': ' GDAL är ett översättningsbibliotek för rastergeospatiala dataformat. Som\n bibliotek presenterar det en enda abstrakt datamodell till anropsprogrammet\n för alla format som stöds. Det relaterade OGR-biblioteket (som finns i GDAL:s källkodsträd) ger en liknande förmåga för vektordata med enkla geometriska objekt.\n .\n GDAL stöder många populära dataformat, inklusive vanliga (GeoTIFF, JPEG, PNG\n och mer) samt de som används i GIS och fjärranalysprogram (ERDAS Imagine,\n ESRI Arc/Info, ENVI, PCI Geomatics). Stöder också många fjärranalys och\n vetenskapliga datadistributionsformat som HDF, EOS FAST, NOAA L1B, NetCDF,\n FITS.\n .\n OGR-biblioteket stöder populära vektorformat som ESRI Shapefile, TIGER-data,\n S57, MapInfo File, DGN, GML med mera.\n .\n Detta paket innehåller de filer som behövs för att utveckla en programvara som\n kommer att använda GDAL/OGR (headerfiler, statiska objektfiler, konfigurationsskript).', 'libmaven-resolver-java': ' Apache Maven Artifact Resolver är ett bibliotek för att arbeta med\n artefaktarkiv och beroendeupplösning. Maven Artifact Resolver arbetar med\n specifikation av lokala arkiv, fjärrarkiv, utvecklarnas arbetsytor,\n artefakttransporter och artefaktupplösning.', 'libreoffice-lightproof-en': ' Lightproof är en generator för grammatikkontrolltillägg i Python 3. Resultatet av\n generationen är ett enda språkpaket för grammatikkontroll med Lightproof eller en leverantörsspecifik lösning.\n .\n Detta paket innehåller en Lightproof-tillägg för LibreOffice för engelska.', 'openni-utils': ' OpenNI är ett ramverk för att få data för att stödja "Natural Interaction",\n dvs. skelettspårning, gesterspårning och liknande sätt att få data från\n människor. OpenNI tillhandahåller gränssnittet för fysiska enheter och för\n mellanprogramkomponenter. API:et gör det möjligt att registrera moduler i\n OpenNI-ramverket, som sedan producerar sensoriska data. OpenNI gör det också\n möjligt att välja olika hård- och mellanprogrammoduler.\n .\n Detta paket tillhandahåller ett antal relaterade verktyg för felsökning,\n testning och visning av sensormodulernas resultat.', 'compiz-plugins-main': ' Compiz Reloaded är resultatet av återenandet av Beryl-projektet och\n gemenskapen runt Compiz Window Manager. Det syftar till att ge en enkel och\n rolig fönstermiljö, vilket gör det möjligt att använda grafikhårdvara för att\n ge imponerande effekter, fantastisk hastighet och oöverträffad användbarhet.\n .\n Detta paket ger den primära och mest väl testade uppsättningen insticksprogram från\n Compiz-projektet.', 'marble': ' Marble är en virtuell glob och världsatlas – din schweiziska armékniv för kartor som\n du kan använda för att lära dig mer om jorden och andra planeter. En minimal\n uppsättning geografiska data ingår, så att den kan användas utan\n internetanslutning.\n .\n Detta paket innehåller ett fullt fungerande skrivbordsgränssnitt för\n Marble-globen.\n .\n Paketet är en del av KDE:s utbildningsmodul.'}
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
  (ROOT/'DDTP-nonqt-review-254.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
