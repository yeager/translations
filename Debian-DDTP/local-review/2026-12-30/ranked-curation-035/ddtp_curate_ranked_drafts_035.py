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
xcb='XCB-biblioteket tillhandahåller ett gränssnitt till protokollet för X Window System och är utformat för att ersätta Xlib-gränssnittet. XCB har flera fördelar jämfört med Xlib:'
xcb_list='  * Storlek: litet bibliotek med lägre minnesåtgång\n  * Döljer fördröjningar genom att skicka flera begäranden samtidigt och vänta på svaren senare\n  * Direkt protokollåtkomst med en entydig motsvarighet mellan gränssnitt och protokoll\n  * Trådstöd: åtkomst till XCB från flera trådar utan uttrycklig låsning\n  * Enkelt att skapa nya tillägg genom att automatiskt generera gränssnitt från maskinläsbara protokollbeskrivningar'
T={
'libxcb-shape0-dev':('X C Binding, shape-tillägg – utvecklingsfiler',[
'Detta paket innehåller de huvud- och biblioteksfiler som behövs för att bygga program med libxcb-shape, shape-tillägget till X C Binding.',
xcb+'\n'+xcb_list]),
'libocct-data-exchange-7.9':('Open CASCADE Technology-modul för utbyte av CAD-dataformat',[
'Open CASCADE Technology är en samling verktyg för tredimensionell yt- och solidmodellering, visualisering, datautbyte och snabb programutveckling. Det är en bra plattform för utveckling av program för numerisk simulering, bland annat CAD/CAM/CAE, AEC och GIS, samt PDM-program.',
'Detta paket tillhandahåller stöd för datautbyte.',
'Detta paket innehåller följande delade bibliotek:\nTKXSBase TKSTEPBase TKSTEPAttr TKSTEP209 TKSTEP TKIGES TKXCAF TKXDEIGES TKXDESTEP TKSTL TKVRML TKXmlXCAF TKBinXCAF']),
'qml6-module-qtcharts':('QML-modul för Qt 6 Charts',[
qt,'Qt Charts-modulen tillhandahåller lättanvända diagramkomponenter.',
'Detta paket tillhandahåller QML-modulen för Qt 6 Charts.']),
'cyrus-imapd':('Cyrus e-postsystem – IMAP-stöd',[
'Cyrus är en IMAP-server som är utformad för att hantera mycket stora mängder e-post. Den har flera funktioner som saknas i andra IMAP-implementationer, bland annat stöd för:\n  - körning av demonen utan root-behörighet;\n  - POP3 och NNTP utöver vanlig IMAP;\n  - CalDAV och CardDAV;\n  - säker IMAP med SSL;\n  - filtrering på serversidan med Sieve;\n  - e-postanvändare utan inloggningskonton;\n  - enkla e-postkvoter;\n  - virtuella domäner;\n  - IPv6.',
'Detta paket innehåller IMAP-delen (Internet Mail Access Protocol) av Cyrus IMAPd.',
'Mer information finns i paketet cyrus-common.']),
'libcallaudio-0-1':('Bibliotek för ljuddirigering vid röstsamtal',[
'callaudiod är en demon som hanterar ljuddirigering under telefonsamtal. Den tillhandahåller ett D-Bus-gränssnitt som låter andra program:\n   * byta ljudprofil\n   * skicka ljudet till högtalaren eller tillbaka till dess ursprungliga port\n   * stänga av mikrofonen',
'Detta paket innehåller de delade biblioteken för program som kommunicerar med callaudiod.']),
'python3-pyside6.qtnetwork':('Python-bindningar för Qt 6-modulen Network',[
'PySide6 tillhandahåller Python-bindningar för ramverket Qt 6.x.',qt,
'Detta paket innehåller Python 3-bindningar för modulen QtNetwork.']),
'sse4.2-support':('Kontroll av CPU-funktioner – kräver SSE4.2',[
'Paketen i familjen isa-support undersöker vilka funktioner i instruktionsuppsättningen som processorn stöder, exempelvis SSE3. Genom att vägra installera på maskiner som saknar en nödvändig funktion gör de det möjligt att hantera sådana krav med paketberoenden.',
'Detta är huvudsakligen ett tomt paket som kontrollerar stöd för SSE4.2 och vägrar installera på maskinvara som saknar stödet.',
'SSE4.2 lade till instruktioner för sträng- och textbearbetning som söker efter och jämför tecken i två operander med 16 byte åt gången. Det finns i Intel-processorer sedan Nehalem (omkring 2008), men hos AMD först från familjerna Bulldozer (15h, 2011) och Jaguar (16h, 2013).']),
'ttf-mscorefonts-installer':('Installerare för Microsofts grundläggande TrueType-typsnitt',[
'Detta paket gör det enkelt att installera Microsoft True Type Core Fonts for the Web, däribland:',
'  Andale Mono\n  Arial Black\n  Arial (Bold, Italic, Bold Italic)\n  Comic Sans MS (Bold)\n  Courier New (Bold, Italic, Bold Italic)\n  Georgia (Bold, Italic, Bold Italic)\n  Impact\n  Times New Roman (Bold, Italic, Bold Italic)\n  Trebuchet (Bold, Italic, Bold Italic)\n  Verdana (Bold, Italic, Bold Italic)\n  Webdings',
'Du behöver en internetanslutning för att hämta typsnitten om du inte redan har dem.',
'OBS: Paketet fonts-liberation innehåller fria varianter av typsnitten Times, Arial och Courier. Det är bättre att använda dem om du inte uttryckligen behöver något av de andra typsnitten i detta paket.']),
'libplexus-utils2-java':('Verktyg för Plexus-ramverket',[
'Plexus-projektet tillhandahåller en fullständig programvarustapel för att skapa och köra programvaruprojekt. Med Plexus-behållaren kan program använda komponentorienterad programmering för att bygga modulära, återanvändbara komponenter som enkelt kan sättas samman och återanvändas.',
'Plexus liknar andra ramverk för invertering av kontroll (IoC) eller beroendeinjektion, såsom Spring Framework, men är en fullfjädrad behållare med stöd för fler funktioner, däribland:\n  * Komponenters livscykler\n  * Strategier för att instansiera komponenter\n  * Nästlade behållare\n  * Komponentkonfiguration\n  * Automatisk sammankoppling\n  * Komponentberoenden\n  * Olika tekniker för beroendeinjektion, inklusive konstruktorinjektion, sättarinjektion och injektion i privata fält.']),
'zabbix-proxy-pgsql':('Nätverksövervakning – proxy med PostgreSQL',[
'Zabbix är ett funktionsrikt nätverksövervakningssystem med server och klient.',
'Det kan användas för:\n  - övergripande övervakning av IT-tjänster;\n  - centraliserad övervakning av servrar och program;\n  - övervakning av SNMP-aktiverade enheter;\n  - prestandaövervakning, exempelvis processbelastning, nätverksaktivitet, diskaktivitet, minnesanvändning och operativsystemparametrar;\n  - visualisering av data.',
'Detta paket tillhandahåller programvaran som behövs för att ansluta en värd som Zabbix-proxy. Den samlar in information från Zabbix-agenter, lagrar den tillfälligt i en PostgreSQL-databas och skickar den sedan vidare till en Zabbix-server.']),
'libcorkipset1':('C-bibliotek för att lagra mängder och avbildningar av IP-adresser',[
'Biblioteket ipset tillhandahåller datatyper i C för att lagra mängder av IP-adresser och avbildningar från IP-adresser till heltal. Det stöder både IPv4 och IPv6. Det är implementerat med binära beslutsdiagram (BDD, https://en.wikipedia.org/wiki/Binary_decision_diagram), vilket vi antar gör det minneseffektivt för stora mängder.',
'Detta paket innehåller det delade biblioteket.']),
'libxcb-xfixes0-dev':('X C Binding, xfixes-tillägg – utvecklingsfiler',[
'Detta paket innehåller de huvud- och biblioteksfiler som behövs för att bygga program med libxcb-xfixes, xfixes-tillägget till X C Binding.',
xcb+'\n'+xcb_list]),
'openscap-common':('Schemafiler för OpenSCAP',[
'OpenSCAP är en samling bibliotek med öppen källkod som förenklar integrering av standarderna inom SCAP. SCAP är en serie standarder som förvaltas av NIST för att ge ett standardspråk för att uttrycka information om datornätverksförsvar.',
'Projektets avsedda område är att implementera fungerande gränssnitt för att tolka och söka i SCAP-innehåll, inklusive:\n  * Common Configuration Enumeration (CCE)\n  * Common Platform Enumeration (CPE)\n  * Extensible Configuration Checklist Description Format (XCCDF)\n  * Open Vulnerability and Assessment Language (OVAL)',
'Detta paket innehåller schemafiler och hjälpprogrammet som kör SCE-kontrollskript som inte är körbara.']),
'libmaven3-core-java':('Kärnbibliotek för Maven 3',[
'Maven är ett verktyg för hantering och förståelse av programvaruprojekt. Det bygger på ett projektobjekt (POM) och kan hantera ett projekts byggning, rapportering och dokumentation från en central informationskälla.',
'Mavens främsta mål är att hjälpa utvecklare att på kortast möjliga tid förstå hela läget i ett utvecklingsarbete. För att uppnå detta hanterar Maven flera områden:\n   * Förenkla byggprocessen\n   * Tillhandahålla ett enhetligt byggsystem\n   * Tillhandahålla tillförlitlig projektinformation\n   * Ge riktlinjer för rekommenderade utvecklingsmetoder\n   * Möjliggöra smidig övergång till nya funktioner',
'Detta paket innehåller kärnbiblioteken för Maven 3.'])
}
T['googletest']=("Googles ramverk för C++-tester – källkod",[
'Detta paket innehåller källkoden för Google Test och Google Mock.',
'Google Test är ett ramverk för att skriva C++-tester på olika plattformar. Det bygger på xUnit-arkitekturen och stöder automatisk testupptäckt, många påståendefunktioner, användardefinierade påståenden, dödstester, tester med värde- och typparametrar, olika tillval för testkörning och generering av testrapporter i XML.',
'Google Mock är ett tillägg till Google Test för att skapa mockobjekt i C++. Det är inspirerat av jMock, EasyMock och Hamcrest och utformat med C++-språkets särdrag i åtanke. Det kan hjälpa dig att utveckla bättre systemdesigner och skriva bättre tester.',
'Google Mock:\n  - erbjuder en deklarativ syntax för att definiera mockobjekt,\n  - gör det enkelt att definiera partiella (hybrida) mockobjekt som kombinerar riktiga objekt och mockobjekt,\n  - hanterar funktioner av godtyckliga typer och överlagrade funktioner,\n  - har många matchningsfunktioner för att validera funktionsargument,\n  - har en intuitiv syntax för att styra ett mockobjekts beteende,\n  - verifierar förväntningar automatiskt utan att spela in och återupprepa anrop,\n  - låter dig uttrycka godtyckliga partiella ordningskrav för funktionsanrop,\n  - kan utökas med egna matchningsfunktioner och åtgärder.\n  - använder inte undantag och\n  - är lätt att lära sig och använda.',
'OBS: Detta paket innehåller inget bibliotek att länka mot, utan källkoden för att bygga biblioteken Google Test och Google Mock. Det gör att biblioteken kan byggas med samma flaggor som C++-koden som testas.'])
short,parts=T['googletest']
intro,bullets=parts[3].split("\n",1)
T['googletest']=(short,[*parts[:3],intro,bullets,parts[4]])
T['libcpuinfo0']=('CPU INFOrmation-bibliotek – delat objekt',[
'cpuinfo är ett bibliotek som identifierar viktig information om värddatorns CPU för prestandaoptimering.',
'Funktioner',
'''  - **Plattformsoberoende** tillgänglighet:
    - Linux, Windows, macOS, Android och iOS
    - Arkitekturerna x86, x86-64, ARM och ARM64
  - Modernt **C/C++-gränssnitt**
    - Trådsäkert
    - Ingen minnesallokering efter initiering
    - Inga undantag kastas
  - Identifiering av **instruktionsuppsättningar som stöds**, upp till AVX512 (x86) och ARMv8.3-tillägg
  - Identifiering av SoC- och kärninformation:
    - **Processorns (SoC) namn**
    - Integrerad **GPU:s namn** (endast Android/iOS)
    - Leverantör, **mikroarkitektur** och ID (**MIDR** på ARM, **CPUID**-värdet i EAX för blad 1 på x86) för varje CPU-kärna
  - Identifiering av **cacheinformation**:
    - Cachetyp (instruktion/data/enhetlig), storlek och radstorlek
    - Cacheassociativitet
    - Kärnor och logiska processorer (hypertrådar) som delar cachen
  - Identifiering av **topologiinformation** (relationer mellan logiska processorer, kärnor och processorpaket)
  - Vältestad kod av **produktionskvalitet**:
    - Över 60 simulerade tester baserade på data från riktiga enheter
    - Innehåller kringlösningar för vanliga fel i maskinvara och operativsystemkärnor
    - Stöder system med heterogena kärnor, såsom **big.LITTLE** och Max.Med.Min
  - Tillåtande **licens för öppen källkod** (förenklad BSD)''',
'Detta paket innehåller det delade objektet.'])
for name in ('libxcb-shape0-dev','libxcb-xfixes0-dev','libplexus-utils2-java'):
 short,parts=T[name]
 intro,bullets=parts[1].split("\n",1)
 T[name]=(short,[parts[0],intro,bullets])
short,parts=T['libmaven3-core-java']
intro,bullets=parts[1].split("\n",1)
T['libmaven3-core-java']=(short,[parts[0],intro,bullets,parts[2]])
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'  ([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[2],77,initial_indent='  '+m[1]+' ',subsequent_indent='    ',break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
def format_nested(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'( +)([-*]) (.*)',line)
   if m:
    indent=m[1]+m[2]+' '
    lines.append(textwrap.fill(m[3],78,initial_indent=indent,subsequent_indent=' '*len(indent),break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-035.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras) if n!='libcpuinfo0' else format_nested(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-035.json',rows)
print('Curated',len(rows))
