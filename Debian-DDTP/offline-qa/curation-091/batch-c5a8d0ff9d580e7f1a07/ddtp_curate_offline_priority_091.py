#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'libsox-ng5': '57ddeb56be574cab7eaff3bfd9d943ec766fac8295eec1b61fc54825a5ff8a00', 'fp-compiler-3.2.2': '7dc1aad36d7fba89719904697611062e8a292ec999ee88436799df789a95254e', 'kig': 'be4401243b28748e8f1873ed4d927d519d8bbdc5cc1e23fe69f6827e970b1ef8', 'libgcc-s1-armhf-cross': '2c7c72d01a9d6bc0c62bc9020a281000086373b8c1ad1f504042e28ef78a2dd0', 'clang-tools-21': '6263787d4b61df80a5f2374b28bb1a23d15d89721aeb804cb2eabcc134728eda', 'fluid-soundfont-gm': 'a94c7dfc2d67a92b20338ff7a5ae16d3ab64b376515d2093b94317cfcf984fa2', 'php8.6-memcached': 'aee822bab7f04d0a494e1174021abac99fc0dbd6eb666c1addc7f9746074d17f', 'lib32atomic1': '6a8a68f93fafe0aa1b5867140a5ebce5dc30555a14f56646d8f245a2b5398a11', 'libnglib-6.2t64': 'c62205f0c7eb37e38b8e77c5a33d7b1bbbfd53bd140573526232f86130526ff6', 'diffpdf': '6c4f7a16522c8042fe4afaa32df23e454d20cfa7899fcf7b7eb8292e2bb7a60d', 'foomatic-filters': 'b5620cea6f17909ebac10bbfe13424e2a616414a36b7f5cce0aff0940df4e120', 'libgtk3-nocsd0': 'f63a7eeaf7f7777935dee43b6a64362341afc57532a482362c896b39327a3465', 'gir1.2-gexiv2-0.16': '35bf63dbed7213127220af2b12a8bd9c9c728fb53cde3ef6602a2fc606ef311c', 'kwordquiz': '15251a1f0ba9bc12bb529366899d491769c3b200e0c7a4d236294dedfab6e034', 'libboost-nowide1.92.0': 'adc29ea6bc5d0105cf006689eeeb7762cfea6408a5cfb78e6c7737836863fade', 'mypaint': '3e598f48867d87607b386dea2107f784b488dec0ff7d6c3b64e4257abc9b091c', 'lib32asan8': '4087aedc2fbe6603d53d2d4e197364763b702107b8e8a723cb64ce9b8f962154', 'lld-21': '1bc05d71ac4cc72ce8e5a100d3a165ae1a475b66650cb9ede2a1a3ccb45fb60a', 'ivy': '34012a0bdd7782dcc59365fd688c1bcbbd583fa66354aaaeb87ccf3b8573491b'}  # gitleaks:allow - public source SHA256
TEXT = {'libsox-ng5': ('SoX-bibliotek för ljudeffekter och bearbetning', ['SoX är en mångsidig verktygslåda för ljudbearbetning.', 'Detta paket innehåller SoX-biblioteket som gör det möjligt att konvertera ljudfiler för datorer mellan olika format. Det går också att tillämpa olika effekter på ljudfiler.', 'Ljudutmatning via PulseAudio är aktiverad som standard. Ytterligare insticksmoduler för utmatning tillhandahålls av libsox-fmt-alsa eller libsox-fmt-oss.']), 'fp-compiler-3.2.2': ('Free Pascal – kompilator', ['Free Pascal Compiler är en kompilator för Object Pascal som stöder både Delphi- och Turbo Pascal 7.0-dialekterna samt Mac Pascal-dialekter. Den tillhandahåller ett helt portabelt körbibliotek (RTL) som finns på många plattformar och är kompatibelt med Turbo Pascal, tillsammans med ett plattformsoberoende klassbaserat Free Component Library (FCL) som lägger till många Delphi-utökningar och gränssnitt till många populära bibliotek med öppen källkod.', 'Språket har utökats med bland annat funktionsöverlagring, skapande och länkning av delade bibliotek samt ytterligare språktillägg som klasser, undantag, ANSI-strängar och öppna arrayer.', 'Detta paket innehåller kommandoradskompilatorn.']), 'kig': ('interaktivt geometriverktyg', ['Kig är ett program för interaktiv geometrisk konstruktion som låter elever rita och utforska matematiska figurer och begrepp med datorn.', 'Kig stöder makron och kan skriptstyras med Python. Det kan importera och exportera filer i olika format, bland annat SVG, Cabri, Dr. Geo, KGeo, KSeg och XFig.', 'Detta paket ingår i KDE:s utbildningsmodul.']), 'libgcc-s1-armhf-cross': ('stödbibliotek för GCC (armhf)', ['Delad version av stödbiblioteket, ett bibliotek med interna subrutiner som GCC använder för att kompensera för brister hos vissa maskiner eller särskilda behov hos vissa språk.', 'Detta paket innehåller filer för armhf-arkitekturen för användning vid korskompilering.']), 'clang-tools-21': ('Clang-baserade verktyg för C/C++-utveckling', ['Clang-projektet är ett gränssnitt för C, C++, Objective C och Objective C++ som bygger på LLVM-kompilatorn. Målet är att erbjuda en ersättare för GNU Compiler Collection (GCC).', 'Clang implementerar hela standarderna ISO C++ 1998, 11, 14 och 17 och tillhandahåller dessutom merparten av stödet för C++20.', 'Detta paket innehåller några Clang-baserade verktyg som scan-build med flera.']), 'fluid-soundfont-gm': ('Fluid (R3) General MIDI SoundFont (GM)', ['Detta är en GM SoundFont för användning med valfri modern MIDI-syntesator, antingen i maskinvara som ljudkortet emu10k1 eller i programvara som FluidSynth.', 'Detta paket tillhandahåller den större GM-ljuduppsättningen utan Roland Sound Canvas-utökningarna.']), 'php8.6-memcached': ('memcached-tillägg för PHP som använder libmemcached', ['Memcached är en cachedemon särskilt utformad för dynamiska webbprogram för att minska databasbelastningen genom att lagra objekt i minnet.', 'Detta tillägg använder biblioteket libmemcached för att tillhandahålla ett API för kommunikation med memcached-servrar.']), 'lib32atomic1': ('stödbibliotek med inbyggda __atomic-funktioner (32 bitar)', ['Bibliotek som tillhandahåller inbyggda __atomic-funktioner. När ett atomärt anrop inte kan omvandlas till låsfria instruktioner gör GCC anrop till detta bibliotek.']), 'libnglib-6.2t64': ('delat bibliotek för automatisk generering av tredimensionella tetraedernät', ['NETGEN är en automatisk generator av tredimensionella tetraedernät. Den tar emot indata från konstruktiv solidgeometri (CSG) eller gränsrepresentation (BRep) från STL-filformatet. Anslutningen till en geometrikärna gör det möjligt att hantera IGES- och STEP-filer. NETGEN innehåller moduler för optimering av nät och hierarkisk nätförfining.', 'Detta paket innehåller de delade biblioteken.']), 'diffpdf': ('jämför två PDF-filer textmässigt eller visuellt – övergångspaket', ['DiffPDF underhålls inte längre. Detta paket installerar nu disparPDF, en förgrening som också tillhandahåller kommandot diffpdf. Paketet kan tas bort utan risk.']), 'foomatic-filters': ('skrivarstöd för OpenPrinting – filter', ['Foomatic är en skrivardatabas utformad för att underlätta installationen av vanliga skrivare för UNIX-liknande operativsystem. Det fungerar som en länk mellan en utskriftsköhanterare som CUPS eller lpr och skrivaren genom att bearbeta de filer som skickas till skrivaren.', 'Detta paket består av filter som används av utskriftsköhanterarna för att konvertera inkommande PostScript-data till skrivarens eget format med hjälp av en skrivarspecifik PPD-fil som är oberoende av köhanteraren.', 'För användning med CUPS behöver du ha både paketen cups och cups-client installerade på systemet.']), 'libgtk3-nocsd0': ('bibliotek för att stänga av GTK:s klientdekorationer (övergångspaket)', ['Detta är ett övergångspaket. Det kan tas bort utan risk.']), 'gir1.2-gexiv2-0.16': ('GObject-baserat gränssnitt till Exiv2-biblioteket – introspektionsdata', ['gexiv2 är ett GObject-baserat gränssnitt till biblioteket Exiv2. Det gör Exiv2:s grundläggande funktioner tillgängliga för GNOME-program.', 'Detta paket innehåller introspektionsdata.']), 'kwordquiz': ('inlärningsprogram med övningskort', ['KWordQuiz är ett allmänt program för övningskort, vanligtvis använt för ordinlärning.', 'KWordQuiz kan öppna ordlistor i olika format, inklusive kvtml-formatet som används av KDE-program som Parley, WQL-formatet som används av WordQuiz för Windows, xml.gz-formatet som används av Pauker och CSV-text.', 'Detta paket ingår i KDE:s utbildningsmodul.']), 'libboost-nowide1.92.0': ('standardbiblioteksfunktioner med UTF-8-API på Windows', ['Detta paket ingår i samlingen Boost C++ Libraries.', 'Biblioteket tillhandahåller en implementation av standardfunktioner i C- och C++-biblioteken som hanterar UTF-8 på Windows utan att kräva användning av Wipe API.', 'På POSIX-plattformar, där UTF-8 redan används allmänt, är anropen i Nowide bara alias för sina motsvarigheter i standardbiblioteket.']), 'mypaint': ('målarprogram för användning med ritplattor', ['MyPaint är ett målarprogram som känner av tryck och lutning och fungerar bra med Wacoms ritplattor och liknande enheter. Det levereras med en stor samling penslar, bland annat kol och bläck för att efterlikna verkliga målarmaterial, men den mycket konfigurerbara penselmotorn låter dig experimentera med egna penslar och måleri som avviker från traditionella material.', 'Detta paket innehåller huvudprogrammet.']), 'lib32asan8': ('AddressSanitizer – snabb detektor för minnesfel (32 bitar)', ['AddressSanitizer (ASan) hittar fel där minne används efter att det frigjorts samt buffertöverskridningar i heap, stack och globala områden i C/C++-program.']), 'lld-21': ('LLVM-baserad länkare', ['LLD är en ny länkare med höga prestanda. Den är byggd som en uppsättning återanvändbara komponenter som i hög grad utnyttjar befintliga bibliotek i det större LLVM-projektet.']), 'ivy': ('flexibel beroendehanterare', ['Ivy är en mycket kraftfull beroendehanterare som främst är inriktad på beroenden för Java, även om den kan användas för att hantera alla slags beroenden.'])}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
