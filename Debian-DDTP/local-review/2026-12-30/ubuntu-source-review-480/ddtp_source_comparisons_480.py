"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'minizip':('Komprimeringsbibliotek – minizip-verktyg',
 wrap('minizip är ett minimalistiskt bibliotek som stöder komprimering, extrahering, visning och hantering av zip-filer.')+P+wrap('Det här paketet innehåller verktygen minizip och miniunzip.')),
 'libplack-test-agent-perl':('Objektorienterat gränssnitt för testning av Plack/PSGI-program på låg nivå',
 wrap('Plack är en uppsättning verktyg som liknar Rubys Rack eller Pythons Paste för WSGI. Det implementerar standardgränssnittet Perl Server Gateway Interface (PSGI), som gör att utvecklare kan frikoppla sina ramverk för webbprogram från den lokala webbservermiljön.')+P+wrap('Plack::Test::Agent är ett objektorienterat gränssnitt för att testa PSGI-program. Det kan utföra GET- och POST-förfrågningar mot PSGI-program antingen i samma process eller över HTTP via en bakände som är kompatibel med Plack::Handler.')+P+wrap('Det här är en experimentell modul och dess gränssnitt kan komma att ändras.')),
 'node-highlight.js':('JavaScript-bibliotek för syntaxmarkering – NodeJS',
 wrap('Highlight.js är ett JavaScript-bibliotek som automatiskt känner igen språket i kodblock på en webbsida och syntaxmarkerar dem. Biblioteket stöder fler än femtio språk och levereras med fler än tjugo stilteman.')+P+wrap('Det här paketet innehåller biblioteket highlight.js som kan användas som en NodeJS-modul.')),
 'woff2':('Verktyg för att konvertera typsnitt till WOFF 2.0',
 wrap('woff2 är ett bibliotek för att konvertera typsnitt från TTF-formatet till WOFF 2.0-formatet. Biblioteket kan också dekomprimera från WOFF 2.0 till TTF.')+P+wrap('WOFF 2.0-formatet använder komprimeringsalgoritmen Brotli för att komprimera typsnitt som lämpar sig för användning i CSS-regler av typen @font-face. WOFF 2.0 är en W3C Candidate Recommendation.')+P+wrap('Det här paketet innehåller verktygen woff2_compress, woff2_decompress och woff2_info.')),
 'bazaar':('Ny programbutik för Flatpak med Adwaita och GTK4',
 wrap('Bazaar är en ny programbutik med fokus på att upptäcka och installera program och tillägg från Flatpak-fjärrarkiv, särskilt Flathub.')+P+wrap('Den betonar stödet till utvecklarna som gör Linux-skrivbordet möjligt.')+P+wrap('Bazaar har en flik med ett handplockat urval som distributörer kan konfigurera för en mer lokal upplevelse.')+P+wrap('Bazaar är ett GNOME Circle-program.')),
 'libfftw3-mpi-dev':('MPI-bibliotek för snabba Fouriertransformer – utvecklingsfiler',
 wrap('FFTW-biblioteket beräknar snabba Fouriertransformer (FFT) i en eller flera dimensioner. Det är mycket snabbt. Detta paket innehåller det statiskt länkade biblioteket, huvudfiler och testprogram.')+P+wrap('Det här paketet innehåller huvudfilerna och de statiska biblioteken för MPI-biblioteken. Se libfftw3-doc för dokumentation.')),
 'libcommons-collections4-java':('Apache Commons Collections – utökad samlings-API för Java',
 wrap('Java Collections Framework var ett betydande tillägg i JDK 1.2. Det lade till många kraftfulla datastrukturer som påskyndar utvecklingen av de flesta större Java-program. Sedan dess har det blivit den erkända standarden för hantering av samlingar i Java.')+P+wrap('Commons Collections syftar till att bygga vidare på JDK-klasserna genom att tillhandahålla nya gränssnitt, implementationer och verktyg. Några av funktionerna är:')+P+bullets([
 'Gränssnittet Bag för samlingar med ett visst antal kopior av varje objekt',
 'BidiMap för avbildningar som kan slås upp både från värde till nyckel och från nyckel till värde',
 'MapIterator för enkel och snabb genomgång av avbildningar',
 'Transformerande dekoratorer som ändrar varje objekt när det läggs till i samlingen',
 'Sammansatta samlingar som får flera samlingar att se ut som en enda',
 'Ordnade avbildningar och mängder som behåller den ordning elementen lades till i, inklusive en LRU-baserad avbildning',
 'Referensavbildningar som låter nycklar och/eller värden samlas in av skräpsamlaren under noggrann kontroll',
 'Många jämförarimplementationer',
 'Många iteratorimplementationer',
 'Adapterklasser från arrayer och uppräkningar till samlingar',
 'Verktyg för att testa eller skapa vanliga mängdteoretiska egenskaper som union, snitt och transitiv slutning'], '*')),
 'libgd-tools':('GD-kommandoradsverktyg och exempelkod',
 wrap('GD är ett grafikbibliotek. Det låter din kod snabbt rita bilder med linjer, bågar, text och flera färger, klippa och klistra från andra bilder, fylla sammanhängande områden och skriva resultatet till en PNG-fil. Detta är särskilt användbart i webbprogram, där PNG är ett av de format som de flesta webbläsare godtar för infogade bilder.')+P+wrap('Det här är några enkla kommandoradsverktyg och exempel på kod som använder grafikbiblioteket GD.')),
}
