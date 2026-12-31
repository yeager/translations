"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libfile-share-perl':('Ersättare för File::ShareDir för utvecklingsmiljöer',
 wrap('File::Share är en direkt ersättare för File::ShareDir. Det stöder funktionerna dist_dir och dist_file, men funktionerna har utökats för att förstå när utvecklarens lokala ./share/-katalog ska användas.')),
'libgsmsd8t64':('Hjälpbibliotek för SMS-demonen',
 wrap('Gammu är ett kommandoradsverktyg och ett bibliotek för att arbeta med mobiltelefoner från många tillverkare. Stödet varierar mellan modeller, men grundläggande funktioner bör fungera med de flesta. Programmet kan hantera kontakter, meddelanden (SMS, EMS och MMS), kalender, uppgifter, filsystem, inbyggd radio, kamera med mera. Det stöder också demonläge för att skicka och ta emot SMS.')+P+
 wrap('Telefoner som för närvarande stöds omfattar:')+P+
 bullets(['Många Nokia-modeller.','Alcatel BE5 (501/701), BF5 (715), BH4 (535/735).','Telefoner med AT-stöd (Siemens, Nokia, Alcatel, IPAQ).','Telefoner med OBEX- och IrMC-stöd (Sony-Ericsson, Motorola).','Symbian-telefoner via gnapplet.'],'*')+P+
 wrap('Det här paketet innehåller det delade biblioteket för Gammus SMS-demon.')),
'libhttp-body-perl':('Modul för att bearbeta data från HTTP POST-förfrågningar',
 wrap('HTTP::Body är en Perl-modul för att bearbeta data från HTTP POST-förfrågningar. Den stöder application/x-www-form-urlencoded, application/octet-stream och multipart/form-data.')),
'libqdox2-java':('Tolkar snabbt deklarationer och Javadoc från Java-källkod',
 wrap('QDox tolkar snabbt Java-källkod för att hitta viktiga delar:')+'\n'+
 bullets(['Klass- och gränssnittsdefinitioner','Medlemsdeklarationer','Importsatser','JavaDoc-kommentarer'],'*')+P+
 wrap('QDox ignorerar alla andra delar av Java-källkoden, exempelvis själva metodimplementationerna, för att undvika extra arbete. QDox returnerar en enkel dokumentmodell som bara innehåller deklarationerna och tillräckligt med information för att vara användbar.')+P+
 wrap('Det här är version 2 av QDox, som inte är bakåtkompatibel med tidigare versioner.')),
'libscope-upper-perl':('Modul för att hantera yttre räckvidder',
 wrap('Scope::Upper är en Perl-modul som låter Perl-program skjuta upp åtgärder vid körning tills kontrollflödet återgår till en yttre räckvidd. Den gör det för närvarande möjligt för utvecklare att:')+P+
 bullets(['Koppla en åtgärd till slutet av en yttre räckvidd med ”reap”','Lokalisera variabler, array-/hashvärden eller borttagningar av element i yttre kontexter med respektive ”localize”, ”localize_elem” och ”localize_delete”','Omedelbart returnera värden till en yttre nivå med ”unwind” och ta reda på vilken kontext som användes då med ”want_at”'],'*')),
'libspread-sheet-widget0':('Delat GTK+-bibliotek för visning och hantering av tvådimensionella tabelldata',
 wrap('GNU Spread Sheet Widget är ett bibliotek för Gtk+ som tillhandahåller en komponent för att visa och hantera 2-dimensionella tabelldata på ett sätt som liknar många populära kalkylbladsprogram.')+P+
 wrap('Konstruktionen följer modellen modell–vy–kontroll och har komplexiteten O(1) i både tid och utrymme. Det innebär att den är effektiv och snabb även för mycket stora data.')+P+
 wrap('Vanliga funktioner i grafiska användargränssnitt som klipp ut och klistra in, dra och släpp samt rad- och kolumnetiketter ingår också.')),
'nbdkit-plugin-python':('Python-insticksmodul för nbdkit',
 wrap('Den här insticksmodulen gör det möjligt att skriva insticksmoduler för nbdkit i Python.')),
'node-http-proxy-agent':('Implementation av http.Agent för HTTP(S)-proxy',
 wrap('node-http-proxy-agent tillhandahåller en implementation av http.Agent som ansluter till en angiven HTTP- eller HTTPS-proxyserver och kan användas med den inbyggda http-modulen.')),
'opencubicplayer':('Open Cubic Player, portering till UNIX',
 wrap('Det här är en portering av Open Cubic Player från DOS till UNIX. Det tillhandahåller ett trevligt textbaserat gränssnitt med några valfria grafiska funktioner. Det spelar moduler, sids, wave, ljud-cd, midi, ogg, flac, adlib, mp3, ahx, qoa, hvl och ym.')),
'persepolis':('Grafisk hämtningshanterare',
 wrap('Persepolis är en grafisk hämtningshanterare.')+P+
 wrap('Persepolis förenklar filhämtning genom att tillhandahålla ett grafiskt gränssnitt och innehåller dessutom extrafunktioner som schemalagda hämtningar.')),
'pgcli':('CLI för PostgreSQL med komplettering och syntaxfärgning',
 wrap('pgcli är ett kommandoradsgränssnitt för PostgreSQL med automatisk komplettering och syntaxfärgning. Det kan också skriva ut tabelldata i ett lättläst format.')),
'php-invoker':('Anropa anropbara objekt med en tidsgräns',
 wrap('PHP_Invoker är en verktygsklass för att anropa anropbara objekt med en tidsgräns. Den används av PHPUnit. PHPUnit är en svit för enhetstester för PHP, utformad efter testramverket xUnit.')),
}
