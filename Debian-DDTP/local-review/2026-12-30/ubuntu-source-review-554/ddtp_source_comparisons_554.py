"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'gromit-mpx':('GTK+-baserat verktyg för skärmanteckningar med flera pekare',
 wrap('Gromit-MPX låter dig göra anteckningar på skärmen med flera pekdon samtidigt.')+P+
 wrap('Det är särskilt användbart vid presentationer för att markera eller peka ut intressanta saker.')+P+
 wrap('Gromit-MPX har stöd för XInput, så om du har en ritplatta kan du rita linjer med olika tjocklek och färg, sudda ut saker och så vidare.')),
'indicator-sensors':('Indikator för hårdvarusensorer',
 wrap('En programindikator som visar och övervakar avläsningar från olika hårdvarusensorer (temperatur, fläkthastigheter, spänningar med mera) i GNOME-skrivbordets panel.')),
'inn2':('Nyhetsservern InterNetNews',
 wrap('Det här paketet tillhandahåller INN 2.x, en mycket komplex nyhetsserverdemon som passar stora webbplatser. Paketet ”inn” finns fortfarande för mindre webbplatser som inte behöver komplexiteten hos INN 2.x.')+P+
 wrap('Nyhetstransporten är den del av systemet som lagrar artiklarna och listorna över tillgängliga grupper och tillhandahåller artiklarna på begäran. Den tar emot nyheter (publicerade lokalt eller från en nyhetsmatning), lagrar dem och skickar dem vidare till underordnade webbplatser. Varje artikel behålls en tid och raderas sedan, vilket kallas ”expiry”.')+P+
 wrap('Som standard installeras Debians INN med en ganska enkel konfiguration för enbart lokal användning.')+P+
 wrap('För att använda INN:s tjänster behöver du ett nyhetsläsarprogram på användarnivå, exempelvis pan. Nyhetsläsaren hämtar artiklar från servern och visar dem för användaren. Den kommer ihåg vilka artiklar användaren har sett så att de inte visas igen. Den tillhandahåller också ett gränssnitt för att publicera artiklar.')),
'kicad-demos':('Demonstrationsprojekt för KiCad',
 wrap('KiCad-projekten i det här paketet är olika typiska små användningsfall som kan användas för studier eller som grund för egna projekt.')+P+
 wrap('Bland projekten finns både lätta och enkla projekt med klassiska hålmonterade komponenter och ett eller två lager och mer komplexa projekt med ytmonterade komponenter (SMD) och flera lager.')),
'libdatetime-format-pg-perl':('Modul för att tolka och formatera PostgreSQL-datum och -tider',
 wrap('DateTime::Format::Pg förstår de format som PostgreSQL använder för datatyperna DATE, TIME, TIMESTAMP och INTERVAL. Det kan användas för att tolka dessa format och skapa objekt av typen DateTime eller DateTime::Duration. Det kan också ta ett DateTime- eller DateTime::Duration-objekt och skapa en sträng som representerar det i ett format som PostgreSQL accepterar.')),
'libdbix-searchbuilder-perl':('Perl-implementation av en enkel ORM',
 wrap('DBIx::SearchBuilder är en enkel implementation av en objektrelationell mappare (ORM). Den tillhandahåller en objektorienterad mekanism för att hämta och uppdatera data i en databas som är åtkomlig via DBI. Modulen liknar andra, mer populära lösningar som Rose::DB::Object (se librose-db-object-perl) och DBIx::Class (libdbix-class-perl).')),
'libdevel-argnames-perl':('Modul som ger åtkomst till variabelnamn för subrutiner',
 wrap('Devel::ArgNames tillhandahåller funktionen arg_names som returnerar namnen som är kopplade till @_. Det gör det enkelt att definiera en mer användarvänlig felsökningsfunktion som skriver ut värdena som skickas till en subrutin tillsammans med de tillhörande variabelnamnen.')),
'libdropwizard-metrics-java':('Samla in mätvärden på JVM- och programnivå för Java-program',
 wrap('Metrics tillhandahåller en kraftfull verktygslåda med metoder för att mäta beteendet hos viktiga komponenter i din Java-produktionsmiljö. Den innehåller moduler för vanliga bibliotek som Jetty, Logack, Log4j, Apache HttpClient, Ehcache, JDBI och Jersey samt rapporteringsbakändar som Ganglia och Graphite. Metrics ger insyn i hela programstacken.')),
'libgeo-ipfree-perl':('Modul för att slå upp land för en IPv4-adress',
 wrap('Geo::IPfree är en Perl-modul som avgör ursprungslandet för en godtycklig IPv4-adress. Den använder en lokal filbaserad databas för att tillhandahålla grundläggande geolokaliseringstjänster.')),
'libjs-elycharts':('JavaScript-bibliotek för att skapa statiska och interaktiva diagram',
 wrap('Det här JavaScript-biblioteket används för att skapa statiska och interaktiva diagram. Det stöder dynamisk ändring av data, musspårning och markering av specifika delar i diagrammet. Det innehåller också en mängd animeringar och omvandlingar för att visa hur diagrammet utvecklas.')),
'nemo-gtkhash':('Nemo-tillägg för att beräkna kontrollsummor med mera med gtkhash',
 wrap('GtkHash-tillägget för nemo låter användaren beräkna meddelandesammandrag eller kontrollsummor med biblioteket mhash. De hashfunktioner som för närvarande stöds omfattar MD5, MD6, SHA1, SHA256, SHA512, RIPEMD, TIGER och WHIRLPOOL.')),
'nis':('Network Information Service (NIS)',
 wrap('Det här metapaketet tillhandahåller verktyg för att konfigurera och underhålla en NIS-domän. NIS, ursprungligen känt som Yellow Pages (YP), används främst för att låta flera datorer i ett nätverk dela samma kontoinformation, exempelvis lösenordsfilen.')+P+
 wrap('Paketet beror på demon-, klient- och verktygskomponenter som också kan användas fristående för att tillhandahålla tjänster för flera värdar:')+'\n'+bullets(['ypserv','ypbind-mt','yp-tools'])+P+
 wrap('Läs och följ /usr/share/doc/nis/nis.debian.howto för att konfigurera servrar och klienter på rätt sätt.')),
}
