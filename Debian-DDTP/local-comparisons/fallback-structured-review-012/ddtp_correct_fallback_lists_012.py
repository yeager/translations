#!/usr/bin/env python3
"""Twelfth bounded source-grounded structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-007.json'
CORRECTIONS={
'libspectrum21':('Bibliotek för ZX Spectrum-emulatorer – delade bibliotek',[
 'libspectrum är ett ganska enkelt bibliotek som gör det lätt att hantera olika filformat för ZX Spectrum-emulatorer.',
 ('Det hanterar för närvarande:',['Ögonblicksbilder: .z80, .szx och .sna (läsning/skrivning) samt .zxs, .sp., .snp och +D-ögonblicksbilder (endast läsning).','Bandavbildningar: .tzx, .tap, .spc, .sta och .ltp (läsning/skrivning) samt .pzx, Warajevo .tap, Z80Em och CSW version 1 (endast läsning).','Inmatningsinspelningar: .rzx (läsning/skrivning).','Diskavbildningar: .dsk (både vanliga och utökade), .d40, .d80, .fdi, .img, .mgt, .opd, .sad, .scl, .td0, .trd och .udi (endast identifiering).','Timex-kassetter: .dck (endast läsning).','IDE-hårddiskavbildningar: .hdf (läsning/skrivning).','Microdrive-kassettavbildningar: .mdr (läsning/skrivning).']),
 'Paketet innehåller de delade biblioteken.']),
'libxnee0t64':('Bibliotek för inspelning och uppspelning av X-händelser',[
 'GNU Xnee är en programsamling som kan spela in, spela upp och distribuera användaråtgärder i X11-miljön. Det fungerar som en robot som kan upprepa de åtgärder du just utförde.',
 ('Xnee kan användas för att:',['automatisera tester','demonstrera program','distribuera åtgärder','spela in och spela upp makron','skriva om innehållet i en fil'],'-'),
 'Paketet innehåller det bibliotek som cnee och gnee delar.']),
'nwg-clipman':('GTK3-baserat grafiskt gränssnitt (GUI) för cliphist',[
 'nwg-clipman är ett GTK3-baserat grafiskt gränssnitt (GUI) för Senan Kellys cliphist. Det ger tillgång till tidigare kopierat innehåll och låter användaren hantera urklippshistoriken i ett fönster som öppnas med gtk-layer-shell. Programmet är avsett för sway, Hyprland och andra Wayland-kompositorer baserade på wlroots.',
 ('Funktioner:',['Förhandsvisning av bilder och text i urklippshistoriken;','Sökning i historiken med en textfras;','Borttagning av en vald post i historiken;','Tömning av urklippshistoriken.'],'-'),
 'Programmet ingår i projektet nwg-shell.']),
'python3-anyqt':('Kompatibilitetslager för PyQt/PySide och Qt4/Qt5/Qt6.',[
 ('Paketet gör det möjligt att programmera på samma sätt för två olika Qt-versioner:',['På översta nivån exporterar AnyQt ett Qt5-kompatibelt modulnamnrum med några få namnändringar som underlättar portering mellan versioner.','Qt-API och bakände kan väljas med miljövariabeln QT_API.','API kan väljas eller tvingas fram programmässigt, om PyQt4/PyQt5/PySide/PySide2 inte redan har importerats.','En valfri importkrok kan blockera import från motstridiga Qt-API:er eller fånga upp och simulera Qt4-API-import med ett Qt5-kompatibelt API (med vissa körningsändringar av kod).']),
 'Paketet installerar biblioteket för Python 3.']),
'python3-doit':('Automatiseringsverktyg för valfria uppgifter (Python 3)',[
 'doit är ett automatiseringsverktyg som använder byggverktygens förmåga att utföra uppgifter av olika slag.',
 ('En uppgift beskriver en beräkning eller åtgärd och innehåller även metadata. Åtgärderna kan vara externa program eller Python-funktioner, och en uppgift kan innehålla flera åtgärder. doit använder metadata för att:',['cachelagra uppgiftsresultat','bestämma rätt körordning','köra uppgifter parallellt','hantera avancerade beroenden']),
 'Detta är Python 3-versionen av paketet.']),
'python3-enmerkar':('Verktyg för att använda Babel i Django – Python 3.x',[
 ('Paketet innehåller flera verktyg för att integrera Babel i webbramverket Django:',['Ett insticksprogram för att extrahera meddelanden ur Django-mallar.','En mellanvaruklass som lägger till Babels Locale-objekt i förfrågningar.','En uppsättning malltaggar för formatering av datum och tal.']),
 'Paketet innehåller modulen för Python 3.x.']),
'syft':('Kommandoradsverktyg (CLI) för att skapa programvaruförteckningar (SBOM)',[
 'Syft är ett kommandoradsverktyg (CLI) och ett Go-bibliotek som skapar programvaruförteckningar (SBOM) från containeravbildningar och filsystem.',
 ('Funktioner:',['Skapar SBOM för containeravbildningar, filsystem, arkiv med mera','Stöder flera paketekosystem: Alpine, Debian, RPM, Go, Python, Java, JavaScript, Ruby, Rust, PHP, .NET med flera','Har flera utdataformat: SPDX, CycloneDX och Syft JSON','Kan integreras med Grype för sårbarhetsskanning'],'-')]),
'xmakemol':('Program för att visualisera atomer och molekyler',[
 'XMakemol är ett musstyrt program byggt med LessTif-komponenter för att visa och manipulera atomära och andra kemiska system. Det läser XYZ-indata och ritar atomer, bindningar och vätebindningar.',
 ('Funktioner:',['Animering av filer med flera bildrutor','Interaktiv mätning av bindningslängder, bindningsvinklar och torsionsvinklar','Justering av storleken på atomer och bindningar','Export till Xpm, Encapsulated PostScript och XYZ','Visa eller dölja grupper av atomer','Redigering av atompositioner i valda delmängder'],'-')]),
'yabause-common':('Sega Saturn-emulator – gemensamma filer',[
 ('Yabause är en Sega Saturn-emulator med följande funktioner:',['Starta spel från CD-ROM och ISO-filer','Starta spel med antingen emulerat eller ursprungligt BIOS','Ta skärmbilder','Säkerhetskopiera sparade spel','Fusksystem','Spela i helskärm','Flera alternativ för felsökning','Stöd för styrspakar','Välja region']),
 'Paketet innehåller arkitekturoberoende filer som bilder och översättningar.']),
'fonts-sil-awami-nastaliq':('Smart Unicode-teckensnitt för Nastaliq-skrift',[
 'Awami Nastaliq är ett teckensnitt för arabisk skrift i Nastaliq-stil. Det stöder många språk i Sydvästasien, bland annat urdu, och är särskilt avsett för minoritetsspråk. Därigenom skiljer det sig från andra Nastaliq-teckensnitt.',
 'Awami betyder ”folkets”, ”den vanliga befolkningens” eller ”offentlig”.',
 'Teckensnittet Awami Nastaliq täcker inte alla Unicode-tecken för arabisk skrift. Eftersom stilen är avsedd för sydvästasiatiska språk som använder Nastaliq är teckenuppsättningen anpassad för dessa språk.',
 'Teckensnittet använder modern teckensnittsteknik för att hantera avancerade typografiska frågor. De intelligenta funktionerna är implementerade enbart med Graphite. Det finns för närvarande inga planer på stöd för OpenType.',
 ('Ett teckensnitt ur den här familjen ingår i utgåvan:',['Awami Nastaliq Regular','Awami Nastaliq Medium','Awami Nastaliq SemiBold','Awami Nastaliq Bold','Awami Nastaliq ExtraBold']),
 'Det finns även webbteckensnitt och exempel i HTML/CSS.',
 'Teckensnittets fullständiga källkod är offentligt tillgänglig på\n https://github.com/silnrsi/font-awami\n Ett öppet arbetsflöde används för att bygga, testa och ge ut det.']),
}
NOTES={
'libspectrum21':'All seven file-format categories, exact extensions and individual read/write/read-only/identify-only distinctions retained.',
'libxnee0t64':'X11 recording/replay/distribution, five use cases and cnee/gnee shared library scope retained.',
'nwg-clipman':'GTK3, cliphist, gtk-layer-shell, three Wayland compositors and four clipboard history operations retained.',
'python3-anyqt':'Qt4/Qt5/Qt6, API backend selection, import timing constraint and optional import hook behavior retained.',
'python3-doit':'Task metadata/action semantics, four caching/ordering/parallel/dependency features and Python 3 scope retained.',
'python3-enmerkar':'Babel/Django integration and three exact plugin/middleware/template-tag functions retained.',
'syft':'SBOM source types, all named ecosystems, three output formats and Grype integration retained.',
'xmakemol':'LessTif and XYZ scope, hydrogen bonds and all six animation, measurement, export and editing features retained.',
'yabause-common':'All nine Sega Saturn emulator features and architecture-independent images/translations scope retained.',
'fonts-sil-awami-nastaliq':'Nastaliq minority-language focus, Unicode limits, Graphite-only status, five faces, web examples and exact source URL retained.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else (' '+s if name=='fonts-sil-awami-nastaliq' and s.startswith('Teckensnittets fullständiga källkod') else para(s)) for s in sections]
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual exact-source comparison; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-012-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
