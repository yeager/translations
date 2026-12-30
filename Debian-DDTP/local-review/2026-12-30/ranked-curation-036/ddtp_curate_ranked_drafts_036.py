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
'glslc':('Kommandoradskompilator för GLSL/HLSL till SPIR-V',[
'glslc omsluter kärnfunktioner i glslang och SPIRV-Tools. glslc och dess bibliotek syftar till att tillhandahålla:',
'   - en kommandoradskompilator som används på liknande sätt som GCC och Clang för bättre integrering med byggsystem;\n   - ett API där funktioner kan läggas till utan att befintliga klienter slutar fungera;\n   - ett API som stöder vanliga samtidighetsmönster på flera operativsystem;\n   - ytterligare funktioner som stöd för #include av filer.',
'Detta paket innehåller binärfilen glslc.']),
'nbd-client':('Protokollet Network Block Device – klient',[
'Network Block Device (NBD) är ett klient/server-protokoll som emulerar en blockenhet, exempelvis en hårddisk, diskett eller cd-rom, över nätverket. Systemet kan därmed växla till diskutrymme över nätverket eller använda rått diskutrymme på nätverket för andra ändamål.',
'Det rekommenderas dock inte att flera klienter samtidigt skriver till samma Network Block Device, eftersom det sannolikt skulle leda till dataförlust. Om flera klienter ska dela en fjärrresurs bör du använda ett nätverksfilsystem som NFS eller Coda.',
'Detta paket innehåller klientens binärfil för NBD.']),
'zam-plugins-ladspa':('Samling LADSPA-insticksmoduler',[
'Insticksmoduler för ljudbearbetning av hög kvalitet.',
'Syftet med dessa insticksmoduler är att tillhandahålla digital signalbehandling av hög kvalitet utan att använda för mycket processorkraft.',
'Det finns för närvarande ingen officiell dokumentation om hur insticksmodulerna används, men den som är bekant med extern ljudutrustning bör kunna lista ut det. Standardinställningarna och nästan alla skjutreglage är kalibrerade till standardintervall.',
'Paketet innehåller följande insticksmoduler:',
'''  * ZamAutoSat
    Automatisk mättnadsprocessor (mono)
  * ZaMaximX2
    Lättviktig maximerare/limiter (stereo)
  * ZamComp
    Dynamikkompressor (mono)
  * ZamCompX2
    Dynamikkompressor (stereo)
  * ZamDelay
    Enkel fördröjningsmodul (mono)
  * ZamEQ2
    Parametrisk equalizer (mono)
  * ZamGate
    Ljudgrind (mono)
  * ZamGateX2
    Ljudgrind (stereo)
  * ZamGEQ31
    Grafisk equalizer med 31 band (mono)
  * ZamTube
    Simulering av triodrörsförstärkare (mono)
  * ZaMultiCompX2
    Flerbandskompressor (stereo)
  * ZamDynamicEQ
    Dynamisk equalizer
  * ZamGrains
    Loop- och rytmslicer
  * ZamNoise
    Brusreducering baserad på Gnome Wave Cleaner
  * ZamEcho
    Insticksmodul med en parameter för DJ-övergångar''',
'Detta paket tillhandahåller LADSPA-insticksmodulerna.']),
'callaudiod':('Demon för ljuddirigering vid samtal',[
'callaudiod är en demon som hanterar ljuddirigering under telefonsamtal. Den tillhandahåller ett D-Bus-gränssnitt som låter andra program:\n   * byta ljudprofil\n   * skicka ljudet till högtalaren eller tillbaka till dess ursprungliga port\n   * stänga av mikrofonen',
'Detta paket innehåller demonen och definitionen av D-Bus-gränssnittet.']),
'libcommons-lang-java':('Commons Lang – tillägg till paketet java.lang',[
'Lang-komponenten innehåller en uppsättning Java-klasser med hjälpfunktioner för standardklasser i Java, särskilt dem som finns i paketet java.lang i Suns JDK. Följande klasser ingår:',
'''  * StringUtils – hjälpfunktioner för java.lang.String.
  * CharSetUtils – metoder för CharSet, mängder av tecken som [a-z] och [abcdez].
  * RandomStringUtils – hjälpfunktioner för att skapa slumpmässiga strängar.
  * NumberUtils – hjälpfunktioner för java.lang.Number och dess underklasser.
  * NumberRange – ett intervall av tal med en nedre och en övre gräns.
  * ObjectUtils – hjälpfunktioner för java.lang.Object.
  * SerializationUtils – hjälpfunktioner för serialiserade objekt.
  * SystemUtils – en verktygsklass som definierar Javas systemegenskaper.
  * NestedException-paketet – ett underpaket för att skapa nästlade undantag.
  * Enum-paketet – ett underpaket för att skapa uppräkningstyper.
  * Builder-paketet – ett underpaket för att skapa metoderna equals, hashCode, compareTo och toString.''']),
'python3-eyed3':('Python-modul för att hantera ID3-taggar – Python 3',[
'En Python-modul för att hantera ID3-taggar. Den stöder versionerna 1.0, 1.1, 2.3 och 2.4 av ID3-standarden. Den kan också hämta information som längd och bithastighet från en MP3-fil.',
'Detta är Python 3-versionen av paketet.']),
'obs-studio-common':('Inspelare och strömningsprogram för livevideo – gemensamma filer',[
'OBS Studio är utformat för effektiv inspelning och strömning av livevideo. Det stöder direkt RTP-strömning till olika strömningssajter.',
'Andra funktioner är:\n  * Kodning med H264 (x264) och AAC\n  * Obegränsat antal scener och källor\n  * Filutmatning till MP4 eller FLV\n  * GPU-baserad spelinspelning för strömning med höga prestanda\n  * Bilinjär omsampling eller Lanczos3-omsampling',
'Detta paket innehåller de arkitekturoberoende filerna för OBS Studio.']),
'python3-pyside6.qtsvg':('Python-bindningar för Qt 6-modulen Svg',[
'PySide6 tillhandahåller Python-bindningar för ramverket Qt 6.x.',qt,
'Detta paket innehåller Python 3-bindningar för modulen QtSvg.']),
'wx-common':('Plattformsoberoende C++-GUI-verktygslåda – gemensamma stödfiler',[
'wxWidgets, tidigare känt som wxWindows, är ett klassbibliotek för C++ som tillhandahåller grafiska komponenter och andra funktioner på flera populära plattformar och några mindre populära.',
'Detta paket tillhandahåller gemensamma stödfiler som inte är bundna till en viss utgåva av wxWidgets, exempelvis typsnittsmått som krävs av vissa porteringar, samt diverse utvecklingshjälpmedel och binärverktyg.']),
'qml6-module-qtquick3d':('QML-modul för Qt 6 Quick 3D',[
qt,'Detta paket innehåller QML-modulen för Qt 6 Quick 3D.']),
'r-cran-selectr':('Översätter CSS-selektorer till XPath-uttryck',[
'Översätter en CSS-selektor till ett motsvarande XPath-uttryck. Det gör att vi kan använda CSS-selektorer med paketen XML och xml2, som endast kan utvärdera XPath-uttryck. Dessutom finns hjälpfunktioner för att söka i XML- och HTML-dokument med CSS-selektorer. Paketet var ursprungligen en portering av Python-paketet cssselect (<https://cssselect.readthedocs.io/>).']),
'opam':('Pakethanterare för OCaml',[
'OPAM står för OCaml PAckage Manager. Det är utformat för att passa många olika användningsfall och har bland annat följande unika funktioner:\n  * Kraftfull hantering av beroenden, versionsvillkor, valfria beroenden, konflikter med mera.\n  * Flera bakändar för arkiv, däribland HTTP, rsync och git\n  * Enkelt att skapa paket och arkiv\n  * Möjlighet att växla mellan olika kompilatorversioner',
'OPAM kan passa dig om du känner igen dig i någon av följande beskrivningar:',
'  * Du använder flera versioner av OCaml-kompilatorn, eller hackar i kompilatorn själv och behöver växla ofta mellan versioner.\n  * Du använder eller utvecklar programvara som kräver en viss version eller modifiering av OCaml-kompilatorn.\n  * Du använder programvara som kräver en viss version av ett OCaml-bibliotek, eller så vill du bara installera en viss version av ett paket snarare än den senaste.\n  * Du vill själv skapa dina egna paket och lägga dem i ditt eget arkiv med så lite arbete som möjligt.']),
'python3-autobahn':('WebSocket-klient- och serverbibliotek samt WAMP-ramverk – Python 3.x',[
'Autobahn|Python är ett nätverksbibliotek som ingår i Autobahn-projektet och tillhandahåller implementationer av:\n  * WebSocket-protokollet\n  * Web Application Messaging Protocol (WAMP)',
'för Twisted och asyncio på Python 2 och 3 samt för att skriva servrar och klienter.',
'WebSocket möjliggör dubbelriktad realtidskommunikation på webben och WAMP lägger till asynkrona fjärrproceduranrop och publicering/prenumeration ovanpå WebSocket.',
'Detta paket innehåller modulen för Python 3.x.']),
'python3-base58':('Python-bibliotek med funktioner för kodning och avkodning i Base58',[
'Detta paket innehåller följande funktioner i en form som är kompatibel med den som används av bitcoinnätverket:\n   - b58encode\n   - b58decode\n   - b58encode_check\n   - b58decode_check',
'Detta paket installerar biblioteket för Python 3.']),
'rhythmbox-plugins':('Insticksmoduler för musikspelaren Rhythmbox',[
'Rhythmbox är ett lättanvänt program för uppspelning och hantering av musik som stöder många ljudformat, däribland MP3 och Ogg. Det inspirerades ursprungligen av Apples iTunes och den nuvarande versionen stöder även internetradio, integrering med iPod, allmänt stöd för bärbara ljudspelare, bränning och uppspelning av ljud-CD, musikdelning och poddsändningar.',
'Detta paket innehåller följande insticksmoduler:\n  - Sökning efter omslagsbilder\n  - Uppspelning av ljud-CD\n  - Last.fm\n  - Musikdelning via DAAP\n  - FM-radio\n  - Grilo-medieläsare\n  - IM-status\n  - Internetradio\n  - Låttexter\n  - Magnatune Store\n  - Mediespelartangenter\n  - Bärbara spelare (allmänna, iPod, MTP)\n  - Aviseringar\n  - Strömhanterare\n  - Python-konsol\n  - LIRC\n  - Replay Gain\n  - MediaServer2 D-Bus-gränssnitt\n  - MPRIS D-Bus-gränssnitt\n  - Webbläsartillägg för integrering av Rhythmbox med iTunes\n  - Webbaserad fjärrstyrning'])
}
T['python3-blessed']=('Tunt och praktiskt omslag för terminalfunktioner i Python 3',[
'Blessed är ett tunt och praktiskt omslag för terminalfunktioner i Python. Det erbjuder:',
'''  * Stilar, färger och viss positionering utan att nödvändigtvis först rensa hela skärmen.
  * Fungerar väl med Pythons vanliga strängformatering.
  * Aktuell höjd och bredd på terminalen så att du kan reagera på ändringar av storleken.
  * Ordnar utmatningen när den skickas vidare till något annat än en terminal. Utmatning kan ske till valfritt filliknande objekt, exempelvis StringIO, filer eller rör.
  * Använder databasen terminfo(5) och fungerar därför med alla terminaltyper och terminalfunktioner. Inga fler C-liknande anrop till tigetstr och tparm.
  * Lagrar så lite internt tillstånd som möjligt, så att det kan blandas med anrop till curses eller andra terminalbibliotek.
  * Har många kontexthanterare för att säkert ange terminallägen och automatiskt återställa terminalen till ett säkert tillstånd vid avslutning.
  * Hanterar omdirigering till en fil genom att utelämna terminalsekvenser som stilar, färger och positionering. Tangenthanteringen avkodar Unicode-inmatning säkert enligt systemets valda lokal och stöder programtangenter och piltangenter.
  * Gör det möjligt att bestämma den utskrivbara längden på strängar som innehåller sekvenser.''',
'Detta paket installerar biblioteket för Python 3.'])
for name,a,b in [('glslc',0,1),('zam-plugins-ladspa',3,4),('opam',1,2),('python3-autobahn',0,1)]:
 short,parts=T[name]
 T[name]=(short,[*parts[:a],parts[a]+"\n"+parts[b],*parts[b+1:]])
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
for r in json.loads((root/'DDTP-ranked-draft-review-input-036.json').read_text()):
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
write_json(root/'DDTP-ranked-curated-036.json',rows)
print('Curated',len(rows))
