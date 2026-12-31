"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-sqlite-fts4':('Python-bibliotek för dokumentpoäng i SQLite FTS4',
 wrap('Anpassade SQLite-funktioner skrivna i Python för att rangordna dokument som indexerats med SQLite-tillägget FTS4.')+P+
 wrap('Innehåller funktioner för rangordning med TF-IDF och poängalgoritmen Okapi BM25.')),
'python3-svglib':('Python-bibliotek för att läsa och konvertera SVG-filer',
 wrap('Som paket kan du läsa befintliga SVG-filer och konvertera dem till ReportLab Drawing-objekt som kan användas i flera sammanhang, till exempel som ReportLab Platypus Flowable-objekt eller i RML. Som kommandoradsverktyg konverterar det SVG-filer till PDF-filer. Det är mycket enkelt att lägga till andra utdataformat som punktbilder eller EPS, och de kommer snart att få bättre stöd.')),
'python3-unbound':('Bibliotek för DNS-upplösning och validering – Python 3-bindningar',
 wrap('Python 3-tilläggsmodul för libunbound.')+P+
 wrap('libunbound gör och validerar DNS-uppslagningar. Det kan användas för att konvertera värdnamn till IP-adresser och omvänt samt hämta annan information från DNS. Kryptografisk validering av resultat utförs med DNSSEC.')),
'r-cran-cliapp':('Skapa innehållsrika kommandoradsprogram i GNU R',
 wrap('Det här GNU R-paketet gör det möjligt att skapa innehållsrika kommandoradsprogram med färger, rubriker, listor, aviseringar, förloppsindikatorer med mera. Det använder CSS för anpassade teman.')),
'r-cran-mi':('Imputering av saknade data och modellkontroll',
 wrap('Paketet mi tillhandahåller funktioner för databehandling, imputering av saknade värden inom en approximativ Bayesiansk ram, diagnostik av modellerna som används för imputeringarna, mekanismer för att öka tilltron till vissa antaganden i imputeringsalgoritmen samt funktioner för att analysera multipelt imputerade datamängder med lämplig grad av urvalsosäkerhet.')),
'r-cran-slam':('GNU R-paket för glesa arrayer och matriser',
 wrap('Det här paketet tillhandahåller datastrukturer och algoritmer för glesa arrayer och matriser, baserade på indexarrayer respektive enkla trippelrepresentationer.')),
'ruby-blankslate':('Ruby-bibliotek med en klass utan fördefinierade metoder',
 wrap('BlankSlate tillhandahåller en abstrakt basklass utan fördefinierade metoder (förutom __send__ och __id__).')+P+
 wrap('BlankSlate är användbart som basklass när man skriver klasser som är beroende av method_missing (till exempel dynamiska proxyklasser).')),
'transgui':('Grafiskt gränssnitt för fjärrstyrning av Transmission',
 wrap('Det här paketet innehåller Transmission Remote GUI, ett plattformsoberoende gränssnitt med många funktioner för att fjärrstyra Transmission-demonen via dess RPC-protokoll. Det är snabbare och har fler funktioner än Transmissions inbyggda webbgränssnitt.')),
'trimage':('GUI och kommandorad för att optimera bildfiler',
 wrap('Trimage är ett plattformsoberoende grafiskt gränssnitt (GUI) och kommandoradsgränssnitt för att optimera bildfiler via optipng, advpng, pngcrush och jpegoptim beroende på filtyp (för närvarande stöds PNG- och JPG-filer). Alla bildfiler komprimeras förlustfritt med högsta tillgängliga komprimeringsnivå. Trimage ger dig olika sätt att mata in filer för att passa ditt arbetsflöde, en vanlig fildialog, dra och släpp samt olika kommandoradsalternativ.')),
'uvicorn':('ASGI-serverimplementation som använder uvloop och httptools',
 wrap('Uvicorn är en snabb ASGI-server byggd på uvloop och httptools. Det stöder för närvarande HTTP/1.1 och WebSockets.')+P+
 wrap('Uvicorn är utformat med särskild uppmärksamhet på hantering av anslutningar och resurser för att ge en robust serverimplementation. Det strävar efter att hantera antingen server- eller klientfel smidigt och vara motståndskraftigt mot dåligt klientbeteende eller överbelastningsattacker.')+P+
 wrap('Det här paketet innehåller kommandoradsskriptet (CLI).')),
}
tools={
'backportpackage':'hjälpverktyg för att testa bakåtporteringar av paket',
'bitesize':'lägg till taggen ”bitesize” i en felrapport och kommentera att du är villig att hjälpa till att rätta felet',
'check-mir':'kontrollera stödstatus för bygg- och binärberoenden',
'check-symbols':'jämför och visa skillnader mellan exporterade symboler för alla .so-filer i ett binärpaket [sudo]',
'dch-repeat':'upprepa en ändringslogg i en äldre utgåva',
'grab-merge':'hämta enkelt en sammanslagning från merges.ubuntu.com',
'grep-merges':'sök efter väntande sammanslagningar från Debian',
'import-bug-from-debian':'kopiera en felrapport från Debians BTS till Launchpad',
'merge-changelog':'slå manuellt ihop två Debian-ändringsloggar med samma basversion',
'mk-sbuild':'skript för att skapa LVM-ögonblicksbildsk chroot-miljöer via schroot och sbuild [sbuild, sudo]',
'pbuilder-dist, cowbuilder-dist':'omslagsskript för att hantera flera byggchroot-miljöer för olika Ubuntu- och Debian-utgåvor på samma system [pbuilder | cowbuilder, sudo]',
'pull-debian-debdiff':'försök hitta och hämta en viss version av ett Debian-paket och dess omedelbara föregångare för att skapa en debdiff',
'pull-debian-source':'hämta det senaste tillgängliga källpaketet från Debian',
'pull-lp-source':'hämta källpaket från Launchpad',
'pull-lp-debs':'hämta deb-paket från Launchpad',
'pull-lp-ddebs':'hämta dbgsym/ddebs-paket från Launchpad',
'pull-lp-udebs':'hämta udeb-paket från Launchpad',
'pull-debian-*':'samma som pull-lp-* men för Debian-paket',
'pull-uca-*':'samma som pull-lp-* men för Ubuntu Cloud Archive-paket',
'pull-pkg':'gemensamt skript som tillhandahåller ovanstående pull-*-funktioner',
'requestbackport':'skicka en begäran om bakåtportering',
'requestsync':'skicka en synkroniseringsbegäran med Debians ändringslogg och motivering',
'reverse-depends':'hitta omvända beroenden (eller byggberoenden) för ett paket',
'running-autopkgtests':'lista pågående och/eller köade autopkgtest på Ubuntus autopkgtest-infrastruktur',
'seeded-in-ubuntu':'fråga om ett paket är säkert att skicka in under en frysning',
'setup-packaging-environment':'assistent för att förbereda en Ubuntu-installation för paketeringsarbete [sudo]',
'sponsor-patch':'hämta en rättning från en Launchpad-felrapport, tillämpa den på källpaketet och ladda upp det till Ubuntu eller ett PPA',
'submittodebian':'skicka automatiskt dina ändringar till Debian som en felrapport',
'syncpackage':'hjälpverktyg för att förbereda en .changes-fil för uppladdning av synkroniserade paket',
'ubuntu-build':'ge kommandon till Launchpads byggdemoner från kommandoraden',
'ubuntu-iso':'skriv ut information om en Ubuntu-ISO-avbild',
'ubuntu-upload-permission':'fråga efter eller lista uppladdningsbehörigheter för ett paket',
'update-maintainer':'skript för att uppdatera fältet för paketansvarig i Ubuntu-paket',
}
tools['mk-sbuild']=tools['mk-sbuild'].replace('ögonblicksbildsk chroot','ögonblicksbilds-chroot')
REVIEW['ubuntu-dev-tools']=('Användbara verktyg för Ubuntu-utvecklare',
 wrap('Det här är en samling användbara verktyg som Ubuntu-utvecklare använder för att förenkla sitt paketeringsarbete.')+P+
 wrap('Sådana verktyg är bland annat:')+P+bullets([k+' – '+v for k,v in tools.items()],'-'))
