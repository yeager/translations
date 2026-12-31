"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'usbrip':('Spåra spår efter USB-enheter',
 wrap('Forensiskt analysverktyg för USB-enheter i Linux. Det är avsett att hjälpa till att undersöka aktiviteter som rör USB-enheter, till exempel USB-minnen och USB-lagringsenheter. usbrip körs från kommandoraden, vilket gör att det kan integreras i automatiserade skript och arbetsflöden.')+P+
 wrap('Några av paketets viktigaste funktioner är:')+'\n'+
 bullets(['Metadataextraktion: usbrip kan extrahera metadata från anslutna USB-enheter utifrån tillverkar-ID, modell och serienummer.'],'-')+P+
 bullets(['Anslutningshistorik: Verktyget registrerar och visar historiken över alla tidigare USB-anslutningar, vilket kan vara användbart för att spåra misstänkt aktivitet.'],'-')+P+
 bullets(['Analys av fast programvara: Det kan analysera USB-enheters fasta programvara för att kontrollera om det finns obehöriga ändringar eller potentiella säkerhetshot.'],'-')+P+
 bullets(['Datavisualisering: usbrip ger tydliga visualiseringar av extraherade data och underlättar analys och tolkning av informationen.'],'-')+P+
 bullets(['Stöd för olika lägen: Verktyget erbjuder olika driftlägen, till exempel snabb och djupgående genomsökning, för att möta olika undersökningsbehov.'],'-')+P+
 wrap('Linux-kompatibilitet: Det är utformat för Linux och stöder olika Linux-distributioner.')),
'usbtop':('Verktyg för att visa bandbredd på USB-bussar och enheter',
 wrap('Ett top-liknande verktyg som visar uppskattad momentan bandbredd på USB-bussar och enheter.')),
'visualvm':('Komplett felsökningsverktyg för Java',
 wrap('VisualVM är ett visuellt verktyg som förenar flera av JDK:s kommandoradsverktyg med lättviktiga profileringsfunktioner. Det är utformat för användning både i produktion och under utveckling och förbättrar övervakning och prestandaanalys för Java SE-plattformen.')+P+
 wrap('VisualVM är avsett för')+'\n'+bullets([
 'Programutvecklare: Övervaka, profilera, ta trådöversikter och bläddra i heapdumpar.',
 'Systemadministratörer: Övervaka och styra Java-program i hela nätverket.',
 'Användare av Java-program: Skapa felrapporter med all nödvändig information.'],'*')),
'x2x':('Koppla ihop två X-skärmar till en simulerad flerskärmsmiljö',
 wrap('x2x kopplar ihop ett par X-skärmar som om de vore en enda flerskärmsmiljö. Pekaren kan flyttas direkt mellan skärmarna eller, beroende på hur x2x startas, glida från den ena skärmen till den andra när den passerar skärmkanten. Även tangentbordsfokus flyttas mellan skärmarna som man kan förvänta sig och X-markeringen sprids mellan dem. Det är användbart när du har två skärmar på samma skrivbord eftersom du kan styra båda med ett enda tangentbord och en mus. (Skärmar som styrs på distans måste stödja tillägget XTEST. Servrarna som Debian levererar stöder det.)')+P+
 wrap('Alternativ är paketet barrier, dess ännu inte paketerade förgrening input-level som drivs av huvudsakliga bidragsgivare, det ännu inte paketerade waynergy för Wayland eller den skärmserveroberoende rkvm.')),
'android-libart':('Körningsmiljö för Android',
 wrap('Android Runtime (ART) är den hanterade körningsmiljö som används av program och vissa systemtjänster i Android. ART och dess föregångare Dalvik skapades ursprungligen specifikt för Android-projektet. Som körningsmiljö kör ART formatet Dalvik Executable och DEX-bytekod enligt dess specifikation.')+P+
 wrap('Det här paketet tillhandahåller `libart` och `libsigchain`.')+P+
 wrap('Det här biblioteket används endast av Android SDK och använder en anpassad RPATH.')),
'aspell-mr':('Marathisk (mr) ordlista för GNU Aspell',
 wrap('Det här paketet innehåller de filer som krävs för att lägga till stöd för marathi (mr) i stavningskontrollen GNU Aspell.')),
'aspell-te':('Teluugisk (te) ordlista för GNU Aspell',
 wrap('Det här paketet innehåller de filer som krävs för att lägga till stöd för telugu (te) i stavningskontrollen GNU Aspell.')),
'configure-debian':('Centralt konfigurationsprogram för paket som använder debconf',
 wrap('configure-debian är ett program som visar en lista över paket som använder Debconf, Debians system för konfigurationshantering.')+P+
 wrap('Debconf tillhandahåller installationsguider som körs första gången ett paket installeras. Du kan konfigurera om dessa paket senare om du vill, och configure-debian gör det mycket enkelt.')+P+
 wrap('configure-debian delar upp paketlistorna i de underavdelningar som Debian-arkivet består av, till exempel x11, base, gnome eller kde.')),
'coop-computing-tools':('Verktyg för kooperativ databehandling',
 wrap('Det här är en samling program som hjälper användare att dela resurser i en komplex, heterogen och opålitlig datormiljö. Följande ingår:')+P+
 bullets([
 'Chirp: Ett personligt filsystem och I/O-protokoll som låter användare utan särskilda behörigheter dela lagringsutrymme säkert, effektivt och enkelt. Tillsammans med Parrot låter Chirp användare skapa egna distribuerade filsystem över stora geografiska områden.',
 'Parrot: Ett transparent virtuellt filsystem på användarnivå som låter valfritt vanligt program anslutas till en fjärrlagringsenhet, till exempel en FTP-server eller Chirp-server.',
 'Makeflow: Ett arbetsflödessystem för parallell och distribuerad databehandling som använder ett språk mycket likt Make.',
 'Work Queue: Ett system och API för att bygga program med en huvudprocess och arbetsprocesser som kan skalas upp till tusentals processorer.',
 'All Pairs: En beräkningsabstraktion för att köra mycket stora kartesiska produkter.',
 'Wavefront: En beräkningsabstraktion för mycket stora dynamiska programmeringsproblem.',
 'The Fault Tolerant Shell: Ett högnivåspråk som låter användare kombinera enkelheten i skalskript med kraften hos distribuerad programmering och precisionen hos kompilerade språk. I huvudsak parallell programmering och undantagshantering för skript.'],'*')),
'dose-distcheck':('Kontrollerar om pakets beroenden kan uppfyllas',
 wrap('Programvaran kontrollerar för varje paket i en distribution om dess beroenden och konflikter kan uppfyllas inom distributionen. Den finns i flera versioner:')+'\n'+bullets([
 'dose-debcheck för Debian-paket','dose-rpmcheck för rpm-paket','dose-eclipsecheck för OSGi-insticksmoduler'])),
}
# Keep formatter names verbatim while translating language labels.
import json,re
from pathlib import Path
src=next(r for r in json.loads(Path(__file__).with_name('DDTP-ubuntu-source-review-622.json').read_text()) if r['package']=='elpa-format-all')['original_long']
labels={'Assembly':'Assembler','Shell script':'Skalskript'}
formats=re.findall(r'^  - (.+)$',src,re.M)
formats=[re.sub(r'^(Assembly|Shell script)(?= \()',lambda m:labels[m.group(1)],f) for f in formats]
REVIEW['elpa-format-all']=('Automatisk formatering av C, C++, JS, Python, Ruby och 50 andra språk',
 wrap('Låter dig automatiskt formatera källkod på många språk med samma kommando för alla språk, i stället för att lära dig ett annat Emacs-paket och formateringskommando för varje språk.')+P+
 wrap('Kör bara M-x format-all-buffer så försöker det göra rätt. För att automatiskt formatera kod när den sparas använder du det mindre läget format-all-mode. Se dokumentationen för den funktionen för instruktioner.')+P+
 wrap('Språk som stöds:')+P+bullets(formats,'-')+P+
 wrap('Du måste installera externa program för att utföra formateringen. Om `format-all-buffer` inte hittar rätt program försöker det berätta hur du installerar det.')+P+
 wrap('Många av de externa formaterarna stöder konfigurationsfiler i källkodskatalogen för att styra formateringen. Se dokumentationen för respektive formaterare.')+P+
 wrap('Nya externa formaterare kan läggas till enkelt om de kan läsa kod från standardindata och skriva formaterad kod till standardutdata. Skicka gärna en pull-begäran eller be om hjälp i GitHub-ärenden.'))
