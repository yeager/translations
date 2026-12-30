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
T={
'python3-opentelemetry-api':('OpenTelemetry-API för Python',[
'OpenTelemetry är ett ramverk för observerbarhet med ett API, ett SDK och verktyg som ska underlätta generering och insamling av telemetridata från program, exempelvis mätvärden, loggar och spårningar.',
'OpenTelemetry-API:et är en samling språkspecifika API:er som utformats för att vara språkoberoende och standardiserar hur telemetridata fångas och bearbetas. Det kan ses som ett kontrakt mellan programmets kod och den faktiska implementationen (SDK). API:et gör det möjligt att instrumentera kod på ett enhetligt sätt, medan SDK:t hanterar den faktiska insamlingen och exporten av telemetridata.',
'Viktiga delar av API:et är:',
'  * Tracers: bygger och hanterar spann för distribuerad spårning.\n  * Meters: används för att följa programmens mätvärden, exempelvis latens och fel.\n  * Loggers: används för att skapa strukturerade loggposter.']),
'python3-xlsxwriter':('Python 3-modul för att skapa Excel-filer i XLSX-format',[
'XlsxWriter är en Python-modul för att skriva filer i Excel 2007 och senare i XLSX-format.',
'Med XlsxWriter går det att skriva text, tal, formler och hyperlänkar till flera kalkylblad. Modulen stöder bland annat formatering och följande funktioner:',
'  * Fullt kompatibla Excel-filer i XLSX-format\n  * Fullständig formatering\n  * Sammanfogade celler\n  * Definierade namn\n  * Diagram\n  * Autofilter\n  * Dataverifiering och listrutor\n  * Villkorsstyrd formatering\n  * PNG- och JPEG-bilder i kalkylblad\n  * Formaterade textsträngar med flera format',
'Detta är Python 3-versionen av paketet.']),
'libpipewire-0.3-dev':('Bibliotek för multimedieservern PipeWire – utvecklingsfiler',[
'PipeWire är en server och ett API i användarrymden för att hantera multimediepipelines. Detta omfattar:',
'  - Att göra ljud- och videokällor tillgängliga och multiplexera dem med klienter, exempelvis strömmar från en inspelningsenhet eller som tillhandahålls av ett program.\n  - Åtkomst till ljud- och videokällor för uppspelning.\n  - Generering av grafer för ljud- och videobearbetning.',
'Detta paket innehåller utvecklingsfilerna.']),
'libspa-0.2-dev':('Bibliotek för PipeWire – utvecklingsfiler för Simple Plugin API',[
'PipeWire är en server och ett API i användarrymden för att hantera multimediepipelines. Detta omfattar:',
'  - Att göra ljud- och videokällor tillgängliga och multiplexera dem med klienter, exempelvis strömmar från en inspelningsenhet eller som tillhandahålls av ett program.\n  - Åtkomst till ljud- och videokällor för uppspelning.\n  - Generering av grafer för ljud- och videobearbetning.',
'Detta paket innehåller utvecklingsfilerna för Simple Plugin API.']),
'libqt5feedback5':('Qt Feedback-modul',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller Qt Feedback-modulen.',
'VARNING: Modulen är ingen officiell del av Qt 5, utan en ögonblicksbild från pågående utveckling i git. Det är mycket troligt att paketet kommer att ändras på ett binärt inkompatibelt sätt och inga garantier lämnas.']),
'libqt6quick3druntimerender6':('Qt 6 Quick 3D Runtime Renderer-bibliotek',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller Qt 6 Quick 3D Runtime Renderer-biblioteket.']),
'libqt6quick3dutils6':('Qt 6 Quick 3D Utils-bibliotek',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller Qt 6 Quick 3D Utils-biblioteket.']),
'qdoc-qt6':('Verktyget qdoc för Qt 6',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller qdoc, ett kommandoradsverktyg som genererar HTML-dokumentation från .cpp- och .qdoc-filer.']),
'liblomiri-url-dispatcher0':('Bibliotek för att skicka begäranden till Lomiri URL Dispatcher',[
'Detta gör att program kan begära att en URL öppnas och hanteras av en annan process utan att se listan över andra program i systemet eller starta dem i sin egen programisolering.',
'Detta paket innehåller delade bibliotek som används av program.'])
}
T.update({
'stellarium':('Fotorealistisk realtidsgenerering av stjärnhimlen',[
'Stellarium återger fotorealistiska tredimensionella stjärnhimlar i realtid. Med Stellarium ser du vad du kan se med blotta ögat, kikare eller ett litet teleskop.',
'Några funktioner:\n  - Förvald stjärnkatalog med över 600 000 stjärnor,\n  - information om de ljusaste stjärnorna (spektraltyp, avstånd med mera),\n  - nedladdningsbara tillägg till stjärnkatalogen med upp till 210 miljoner stjärnor,\n  - alla objekt i New General Catalogue (NGC),\n  - bilder av nästan alla Messierobjekt och Vintergatan,\n  - planeternas och deras månar i realtid,\n  - 13 olika kulturer med sina stjärnbilder,\n  - konstnärliga illustrationer av de 88 västerländska stjärnbilderna,\n  - mycket realistisk atmosfär, soluppgång och solnedgång,\n  - 7 panoramalandskap (fler kan skapas eller hämtas från webbplatsen),\n  - skript med ECMAScript,\n  - stöd för insticksmoduler. Stellarium levereras med 8 insticksmoduler, bland annat:\n  - insticksmodul för artificiella satelliter (uppdateras från en TLE-databas på nätet),\n  - simulering av okular (visar hur objekt ser ut i ett visst okular),\n  - redigerare för solsystemet (importerar komet- och asteroiddata från MPC),\n  - teleskopstyrning (kompatibel med Meade LX200 och Celestron NexStar).',
'Stellarium bör inte användas för beräkningar eller efemerider som kräver mycket hög noggrannhet, exempelvis förutsägelser av förmörkelser. Det är däremot utmärkt för att förbereda en observationskväll med blotta ögat, kikare eller ett litet teleskop.']),
'librime-plugin-lua':('Rime Input Method Engine – Lua-insticksmodul',[
'RIME är en förkortning av Rime Input Method Engine.',
'RIME är en lättviktig och utbyggbar motor för inmatningsmetoder som stöder olika inmatningsscheman, däribland teckenbaserade metoder, romanisering och metoder för kinesiska dialekter. Den kan intelligent sätta samman fraser och meningar och ge mycket korrekt traditionell kinesisk text. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och fungerar enhetligt på olika plattformar med operativsystemsspecifika omslag.',
'Detta paket tillhandahåller en Lua-insticksmodul för RIME med följande funktioner:',
'  * Stöd för att utöka RIME:s processorer, segmenterare, översättare och filter\n  * Tillhandahåller en högnivåprogrammeringsmodell för översättare och filter\n  * Läses in dynamiskt som en librime-insticksmodul']),
'python3-cbor2':('Implementerar Concise Binary Object Representation (Python 3)',[
'Detta bibliotek tillhandahåller kodning och avkodning av Concise Binary Object Representation (CBOR, RFC 7049) i serialiseringsformatet.',
'Funktioner:\n  * Enkelt API i stil med json eller pickle.\n  * Stöder många CBOR-taggar med standardbibliotekets objekt.\n  * Generisk avkodning av taggar.\n  * Delade värdereferenser, inklusive cykliska referenser.\n  * Valfri C-modul som testats på både big-endian- och little-endian-arkitekturer.\n  * Utbyggbar kodning och avkodning via tag_hook och object_hook respektive default.\n  * Diagnostikverktyg för kommandoraden som konverterar en CBOR-fil eller ström till JSON (konverteringen är förstörande och endast avsedd för diagnostik).\n  * Omfattande testsvit.',
'Detta paket installerar biblioteket för Python 3.']),
'r-cran-bit64':('S3-klass för vektorer med 64-bitars heltal',[
'Paketet bit64 tillhandahåller serialiserbara atomära 64-bitars heltal med tecken av S3-typ. De är användbara för att hantera databasnycklar och räkna exakt inom ±2^63. VARNING: Använd dem inte som ersättning för 32-bitars heltal. R-kärnan stöder inte integer64 för indexering och de har annan semantik när de kombineras med double, exempelvis integer64 + double => integer64. Klassen integer64 kan användas i vektorer, matriser, arrayer och data.frames. Det finns metoder för konvertering till och från logiska värden, heltal, flyttal, teckensträngar och faktorer samt många elementvisa funktioner och sammanfattningsfunktioner. Många snabba algoritmiska operationer, exempelvis match och order, stöder interaktiv datautforskning och databearbetning och kan använda cache.'])
})

T.update({
'lxqt-openssh-askpass':('Grafisk dialog för OpenSSH-användare och lösenord i LXQt',[
'Denna modul hanterar säker lösenordsåtkomst för OpenSSH i LXQt. Modulen openssh askpass utför säkerhetskontroller för åtkomstbehörigheter.',
'LXQt-modulerna är verktyg som är oberoende av skrivbordsmiljön och körs som demoner för den lokala användaren för att utföra skrivbordsspecifika åtgärder.',
'LXQt är en avancerad, lättanvänd och snabb skrivbordsmiljö baserad på Qt-teknik. Den levereras med flera centrala skrivbordskomponenter som alla är valfria.',
'  * Panel\n  * Skrivbord\n  * Programstartare\n  * Inställningscentral\n  * Sessionshanterare\n  * Polkit-hanterare\n  * Åtkomst till SSH-lösenord (denna modul)\n  * Hanterare för inloggningshanteraren',
'Komponenterna utför liknande uppgifter som motsvarande komponenter i andra skrivbordsmiljöer, och namnen är självförklarande. De startas vanligtvis inte för hand utan automatiskt när en LXQt-session väljs i inloggningshanteraren.']),
'python3-annotated-doc':('Dokumentera parametrar, klassattribut och returtyper direkt med Annotated',[
'Importera `Doc` och ange en enda bokstavlig sträng med dokumentationen för den aktuella parametern, klassattributet, returtypen eller variabeln.',
'Skäl att använda annotated-doc:',
'  * Ingen särskild minsyntax att lära sig för nybörjare, det är vanlig Python-syntax.\n  * Redigering stöds redan fullt ut som standard i alla nuvarande och framtida redigerare med stöd för Python-syntax, inklusive syntaxfel och syntaxmarkering.\n  * Återgivning skulle vara relativt enkel att implementera för statiska verktyg som inte behöver köra koden, eftersom informationen kan hämtas från det abstrakta syntaxträd de normalt redan skapar.\n  * Ingen dubblerad information. Parameterns namn definieras på ett enda ställe och upprepas inte i en dokumentationssträng.\n  * Risken för inkonsekvenser minskar när en parameter eller klassvariabel tas bort och dokumentationen glöms kvar.\n  * Risken minskar att en ny parameter eller klassvariabel läggs till utan att dokumenteras.\n  * Risken minskar att parameterns namn i signaturen och dokumentationssträngen skiljer sig åt efter ett namnbyte.\n  * Dokumentationssträngen för varje symbol är tillgänglig vid körning, även i befintliga äldre Python-versioner.\n  * Andra symboler, såsom typalias som stöder Annotated, kan dokumenteras mer formellt.\n  * Stöd för program som använder FastAPI, Typer och andra ramverk.\n  * Tillgänglighet för AI. AI-verktyg får lättare att förstå varje parameter när dokumentationen finns närmare parametern.']),
'cppcheck':('Verktyg för statisk analys av C/C++-kod – kommandorad',[
'Cppcheck är ett kommandoradsverktyg som försöker upptäcka fel som C/C++-kompilatorn inte ser. Det kan även kontrollera icke-standardiserad kod, inklusive olika kompilatortillägg och assemblerkod på instruktionsnivå.',
'Dess interna förprocessor kan hantera inkluderingsdirektiv, makron och flera förprocessorkommandon. Cppcheck är mycket konfigurerbart, men du kan börja använda det genom att bara ange en sökväg till källkoden.',
'Det innehåller kontroller för:',
'  * pekare till automatiska variabler utanför räckvidd,\n  * tilldelning av automatiska variabler till en funktions effektiva parameter,\n  * felaktiga index utanför gränserna i arrayer och STL,\n  * saknade klasskonstruktorer,\n  * variabler som inte initieras av en konstruktor,\n  * användning av memset, memcpy med mera på en klass,\n  * icke-virtuella destruktorer för basklasser,\n  * operator= som inte returnerar en konstant referens till sig själv,\n  * användning av föråldrade funktioner (mktemp, gets, scanf),\n  * undantag som kastas i destruktorer,\n  * minnesläckor i klass- eller funktionsvariabler,\n  * C-stilskonvertering av pekare i C++-kod,\n  * överflödiga if-satser,\n  * felaktig användning av strtol eller sprintf,\n  * division av osignerade värden eller division med noll,\n  * oanvända funktioner och strukturmedlemmar,\n  * överföring av parametrar genom värdekopiering,\n  * felaktig användning av signed char-variabler,\n  * ovanlig pekararitmetik (som "abc" + \'d\'),\n  * derefererade nollpekare,\n  * ofullständiga satser,\n  * felaktig användning av iteratorer vid genomgång av en behållare,\n  * dereferering av borttagna iteratorer,\n  * användning av ogiltiga vektoriteratorer eller pekare.',
'Detta paket innehåller kommandoradsgränssnittet för cppcheck.'])
})

short,parts=T['cppcheck']
T['cppcheck']=(short,[parts[0]+"\n"+parts[1],parts[2]+"\n"+parts[3],parts[4]])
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
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-034.json').read_text()):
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
write_json(root/'DDTP-ranked-curated-034.json',rows)
print('Curated',len(rows))
