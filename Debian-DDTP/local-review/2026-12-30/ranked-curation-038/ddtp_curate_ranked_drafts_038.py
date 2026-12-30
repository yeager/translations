#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
qt='Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.'
T={
'qml6-module-qmltime':('QML-modul för Qt 6 QmlTime',[
qt,'Denna QML-modul innehåller QML-typer för tidtagare.']),
'qml6-module-qttest':('QML-modul för Qt 6 Quick Test',[
qt,'Detta paket innehåller QML-modulen Test för Qt Declarative.']),
'qt6-qmllint-plugins':('Insticksmoduler för qmllint i Qt 6',[
qt,'Detta paket innehåller insticksmodulerna för qmllint.']),
'qt6-qmlls-plugins':('Insticksmoduler för qmlls i Qt 6',[
qt,'Detta paket innehåller insticksmodulerna för qmlls.']),
'zhcon':('Snabbt CJK-system för konsolen med framebuffer – huvudprogram',[
'Zhcon är ett snabbt kinesiskt system för Linux-konsolen med stöd för framebuffer-enheter. Det kan visa kinesiska, japanska och koreanska dubbelbytestecken på konsolen.',
'Funktioner:',
'  * Fullständigt stöd för Linux framebuffer-enheter från 640x480x8bpp till 1024x768x32bpp\n  * Stöd för flera språk (GB2312, GBK, BIG5, JIS, KSC)\n  * Automatisk identifiering och konvertering mellan kodningarna GB2312 och BIG5 (som hztty)\n  * Snabbtangent för att byta språkkodning under körning\n  * Kan använda inmatningsmetoder från den kinesiska versionen av MS Windows 98 eller UCDOS för MS-DOS']),
'libqt5multimediagsttools5':('GStreamer-verktyg för Qt 5 Multimedia',[
qt,'Detta paket innehåller GStreamer-verktygen för Qt 5 Multimedia-modulen.']),
'libemotion1':('EFL-funktioner för medieobjekt',[
'Emotion är ett bibliotek som spelar upp ljud- och videofiler med hjälp av en av sina bakändar, GStreamer, xine eller en generell shm-spelare.',
'Det är integrerat i Ecore via dess huvudloop, och användaren av biblioteket behöver inte bry sig om hur ljud och video avkodas. När objekten har skapats kan användaren ange återanropsfunktioner för specifika händelser och ställa in alternativ för objektet, allt i huvudloopen.',
'Detta ingår i Enlightenment Foundation Libraries (EFL).']),
'r-cran-mclust':('Gaussiska blandningsmodeller för klustring, klassificering och täthetsskattning',[
'Ändliga Gaussiska blandningsmodeller som anpassas med EM-algoritmen för modellbaserad klustring, klassificering och densitetsskattning, inklusive Bayesiansk regularisering, dimensionsreduktion för visualisering och omsamplingsbaserad inferens.']),
'libqt5xmlpatterns5':('Qt 5 XML Patterns-modul',[
qt,'QtXmlPatterns är en XQuery- och XPath-motor för XML och anpassade datamodeller.']),
'fonts-gujr-extra':('Fria typsnitt för gujaratisk skrift',[
'Detta paket tillhandahåller fria typsnitt för gujaratisk skrift, som främst används i den indiska delstaten Gujarat.',
'Det innehåller följande typsnitt:\n  * Aakar\n  * Padmaa\n  * Rekha']),
'gnustep-gui-runtime':('GNUstep GUI-bibliotek – körningsfiler',[
'GNUsteps GUI-bibliotek är ett kraftfullt bibliotek med klasser för grafiska användargränssnitt, helt skrivet i Objective-C. Klasserna bygger på OpenStep-specifikationen och ger användaren ett traditionellt utseende och arbetssätt liknande NeXTSTEP.',
'Detta paket innehåller stödfilerna som GNUstep GUI-program behöver vid körning.']),
'hatari':('Emulator för datorerna Atari ST, STE, TT och Falcon',[
'Hatari är en emulator för datorer i Atari ST-serien.',
'Atari ST var ett 16/32-bitars datorsystem som Atari först släppte 1985. Med sin Motorola 68000-processor var det en mycket populär dator som hade stor processorkraft för sin tid.',
'Till skillnad från de flesta andra Atari ST-emulatorer med öppen källkod, som försöker ge en bra miljö för GEM-program, försöker Hatari efterlikna ST-datorns maskinvara så nära som möjligt för att kunna köra de flesta gamla Atari-spel och demonstrationer. Därför kan det vara något långsammare än mindre exakta emulatorer.']),
'qt6-svg-dev':('Qt 6 SVG – utvecklingsfiler',[
qt,'QtSvg-modulen tillhandahåller klasser för att visa innehållet i SVG-filer.',
'Scalable Vector Graphics (SVG) är ett språk för att beskriva tvådimensionell grafik och grafiska program i XML.',
'Detta paket innehåller de huvudfiler som används för att bygga Qt 6-program med QtSvg-biblioteket.']),
'r-cran-lbfgsb3c':('Lagringssnål BFGS-minimerare med parametergränser och C-gränssnitt för optim()',
['Gränssnitt till Nocedal med fleras lagringssnåla BFGS-minimerare med parametergränser, L-BFGS-B.3.0 (se\n<http://users.iems.northwestern.edu/~nocedal/lbfgsb.html>). Detta är en förgrening av lbfgsb3. Det registrerar ett R-kompatibelt C-gränssnitt till L-BFGS-B.3.0 som använder samma funktionstyper och optimering som funktionen optim() (se writing R extensions och källkoden för detaljer). Paketet lägger också till fler stoppkriterier och möjlighet att justera fler toleranser.']),
'libkf6textautogeneratetextmcpprotocolwidgets1':('KDE-tillägg för texthantering – MCP-widgetar för textgenerering',[
'KTextAddons är en samling bibliotek med texttillägg som utvecklas av KDE-gemenskapen.',
'Biblioteken erbjuder bland annat automatisk korrigering, uppläsning av text, grammatikkontroll, textöversättning och stöd för uttryckssymboler.',
'Dessa widgetar tillhandahåller MCP-protokollet för biblioteket för automatisk textgenerering.']),
'libopenscap33':('Bibliotek för integrering av standarderna inom SCAP',[
'OpenSCAP är en samling bibliotek med öppen källkod som förenklar integrering av standarderna inom SCAP. SCAP är en serie standarder som förvaltas av NIST för att ge ett standardspråk för att uttrycka information om datornätverksförsvar.',
'Projektets avsedda område är att implementera fungerande gränssnitt för att tolka och söka i SCAP-innehåll, inklusive:\n  * Common Configuration Enumeration (CCE)\n  * Common Platform Enumeration (CPE)\n  * Extensible Configuration Checklist Description Format (XCCDF)\n  * Open Vulnerability and Assessment Language (OVAL)',
'Detta paket innehåller biblioteken för OpenSCAP.'])
}
short,parts=T['zhcon']
T['zhcon']=(short,[parts[0],parts[1]+"\n"+parts[2]])
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'( +)([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[3],78,initial_indent=m[1]+m[2]+' ',subsequent_indent=' '*(len(m[1])+2),break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-038.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-038.json',rows)
print('Curated',len(rows))
