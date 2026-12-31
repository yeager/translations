"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libfindbin-libs-perl':('Perl-modul för relativa sökvägar till bibliotekskataloger',
 wrap('FindBin::libs är en Perl-modul som hittar och använder eller exporterar kataloger baserat på $FindBin::Bin.')+P+
 wrap('Det gör det möjligt att använda bibliotek som lagras på sökvägar relativa till programmet, vilket är användbart för utvecklare.')),
'liblwt-ocaml-dev':('Bibliotek med kooperativa, lätta trådar för OCaml',
 wrap('Lwt är ett bibliotek för kooperativa trådar implementerat i monadisk stil. Till skillnad från preemptiva trådar använder kooperativa trådar ingen schemaläggare för att fördela processortid mellan trådarna. I stället måste varje tråd meddela att den vill låta de andra köra.')+P+
 wrap('Det här paketet innehåller allt som behövs för att utveckla program med kärnbiblioteket Lwt för OCaml.')),
'libpam-biometric':('PAM-modul för biometrisk autentisering',
 wrap('Det här paketet tillhandahåller PAM-modulen som krävs för biometrisk autentisering i skrivbordsmiljön UKUI.')),
'libreact-ocaml-dev':('Funktionell reaktiv programmering i OCaml',
 wrap('React är en OCaml-modul för funktionell reaktiv programmering. Den ger stöd för programmering med tidsvarierande värden, applicativa händelser och signaler. React definierar inga primitiva händelser eller signaler, vilket låter klienten välja den konkreta tidslinjen.')+P+
 wrap('Det här paketet innehåller utvecklingsfiler för React.')),
'libsac-java':('Java-bibliotek med ett enkelt API för CSS',
 wrap('SAC är ett standardgränssnitt för CSS-tolkar och är tänkt att fungera med CSS1, CSS2, CSS3 (som för närvarande utvecklas) och andra CSS-härledda språk.')+P+
 wrap('Det här paketet innehåller SAC-biblioteket för Java.')),
'libstatistics-descriptive-perl':('Perl-modul för grundläggande deskriptiv statistik',
 wrap('Statistics::Descriptive tillhandahåller grundläggande funktioner för deskriptiv statistik. Det har en objektorienterad utformning och stöder två olika typer av objekt för datalagring och beräkning, sparse och full. Med sparse-metoden lagras inga data och endast ett fåtal statistiska mått är tillgängliga. Med full-metoden behålls hela datamängden och ytterligare funktioner blir tillgängliga.')),
'libtypes-path-tiny-perl':('Typer och typkonverteringar för Path::Tiny för Moose och Moo',
 wrap('Types::Path::Tiny tillhandahåller typer och typkonverteringar som är användbara för att hantera Path::Tiny-objekt som Moose- eller Moo-attribut.')+P+
 wrap('Det hanterar två viktiga typer av konvertering:')+P+
 bullets(['Konvertering av objekt med överlagrad strängkonvertering','Konvertering till absoluta sökvägar'],'*')+P+
 wrap('Det kan också kontrollera att filer eller kataloger finns.')),
'lomiri-sounds':('Ljud för Lomiris operativmiljö',
 wrap('Lomiri-skalet är det primära användargränssnittet för mobila enheter baserade på Lomiri.')+P+
 wrap('Tillhandahåller ljudeffekter för aviseringar och ringsignaler i Lomiris operativmiljö.')),
'lua-event':('Bibliotek för asynkrona händelseaviseringar för Lua',
 wrap('Det här paketet innehåller bindningarna för libevent, ett synkront bibliotek för händelseaviseringar som tillhandahåller en mekanism för att köra en återanropsfunktion när en viss händelse inträffar på en filbeskrivare eller när en tidsgräns har nåtts.')),
}
