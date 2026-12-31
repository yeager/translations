"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libdata-visitor-perl':('Besökarimplementation för Perl-datastrukturer',
 wrap('Data::Visitor är en enkel besökarimplementation för Perl-datastrukturer. Det har en huvudsaklig fördelningsmetod, visit, som tar ett enda Perl-värde och sedan anropar de metoder som passar för värdet.')),
'libdatetime-format-dateparse-perl':('Perl-modul för att tolka Date::Parse-kompatibla format',
 wrap('DateTime::Format::DateParse är en mycket enkel bekvämlighetsmodul som omsluter modulen Date::Parse (se libtimedate-perl) och skapar DateTime-objekt från angivna strängar.')),
'libdesktop-notify-perl':('Perl-modul för kommunikation med ramverket för skrivbordsaviseringar',
 wrap('Den här modulen tillhandahåller ett Perl-gränssnitt till ramverket för skrivbordsaviseringar.')+P+
 wrap('Ramverket låter program visa popup-aviseringar på ett X-skrivbord. Det implementeras med två komponenter, en demon som visar aviseringarna och ett klientbibliotek som program använder för att skicka aviseringar till demonen. Komponenterna kommunicerar via meddelandebussen DBus.')+P+
 wrap('Den här modulen har samma syfte som libnotify och tillhandahåller ett objektorienterat Perl-gränssnitt. Det är en separat implementation av specifikationen med Net::DBus och använder inget gränssnitt till själva libnotify.')),
'libdujour-version-check-clojure':('Kontroll av aktuella versioner för Clojure',
 wrap('dujour-version-check tillhandahåller ett enkelt sätt att kontrollera versioner mot en uppdateringsservers URL.')),
'libdynapath-clojure':('Clojure-protokoll och hjälpfunktioner för klassladdare',
 wrap('dynapath tillhandahåller ett protokoll och hjälpfunktioner för klassladdare som gör deras effektiva klassökvägar läsbara och/eller ändringsbara.')),
'libfile-map-perl':('Perl-modul för enkel och säker minnesavbildning',
 wrap('File::Map avbildar filer eller anonymt minne i Perl-variabler som kan läsas precis som andra variabler. Filer avbildas automatiskt bort när skalärvariabeln förstörs, även i flertrådade program.')+P+
 wrap('Avbildat minne delas mellan trådar och förgrenade processer och kan återlämnas till systemet när det inte längre behövs. File::Map har inbyggt stöd för trådsynkronisering och är både säkert och snabbt.')),
'libhtml-formattext-withlinks-andtables-perl':('Perl-modul för HTML till text med bevarade tabeller',
 wrap('HTML::FormatText::WithLinks::AndTables inspirerades av HTML::FormatText::WithLinks, som har visat sig vara en användbar motsvarighet till ”lynx -dump”.')+P+
 wrap('Den här modulen kan i grundläggande mening göra detsamma. Målet var att kunna ta en enkel HTML-baserad e-postmall och även konvertera den till text med <TABLE>-strukturen bevarad för att inkluderas som ”multipart/alternative”-innehåll.')+P+
 wrap('Den bevarar dessutom både formateringen som anges av <TD>-taggens ”align”-attribut och flerradig text inuti ett <TD>-element, förutsatt att den delas upp med <BR/>-taggar.')),
'libjava-jmx-clojure':('Skapa och konsumera JMX-bönor från Clojure',
 wrap('java.jmx är ett Clojure-bibliotek för att skapa och konsumera JMX-bönor.')),
'libkitchensink-clojure':('Hjälpbibliotek för Puppet Labs Clojure-projekt',
 wrap('kitchensink är ett bibliotek med hjälpfunktioner som är gemensamma för flera av Puppet Labs Clojure-projekt.')),
'libmetacpan-client-perl':('MetaCPAN API-klient',
 wrap('MetaCPAN::Client är en förhoppningsvis komplett API-kompatibel klient för MetaCPAN (https://metacpan.org) med DWIM-funktioner för att göra tillvaron enklare.')+P+
 wrap('Den här modulen har tre syften:')+P+
 bullets(['Tillhandahålla 100% av MetaCPAN API','Vara resurssnål för att möjliggöra flexibel användning','Göra som jag menar (DWIM)'],'*')),
'libnaga-java':('Förenklade asynkrona NIO-socklar i Java',
 wrap('Naga syftar till att vara ett mycket litet NIO-bibliotek som tillhandahåller några Java-klasser som omsluter vanliga Socket och ServerSocket med asynkrona NIO-motsvarigheter.')+P+
 wrap('Allt detta drivs från en enda tråd, vilket gör det användbart för både klientprogrammering (exempelvis för att utföra I/O i AWT-tråden utan behov av trådar) och serverprogrammering (1 tråd för alla anslutningar i stället för 2 trådar per anslutning).')+P+
 wrap('Naga innehåller koden som behövs för att komma igång med NIO utan att själv behöva koda delvis lästa buffertar och ställa in olika selection key-flaggor.')),
'libpalm-perl':('Moduler för att hantera databasfiler i pdb- och prc-format',
 wrap('Palm är en samling Perl-moduler som är användbara för att hantera databaser för Palm Pilot, däribland Palm::ToDo, Palm::Datebook, Palm::Address och Palm::Memo.')),
}

# Keep the literal command together across line wrapping.
short, long = REVIEW["libhtml-formattext-withlinks-andtables-perl"]
long = long.replace("”lynx -dump”", chr(96)+"lynx -dump"+chr(96))
REVIEW["libhtml-formattext-withlinks-andtables-perl"] = short, long
