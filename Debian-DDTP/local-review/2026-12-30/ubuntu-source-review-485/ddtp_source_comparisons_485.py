"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'libauthen-passphrase-perl':('Perl-modul som kapslar in hashade lösenord och lösenfraser som objekt',
 wrap('Authen::Passphrase är basklassen för ett system av objekt som kapslar in lösenfraser. Ett objekt av denna typ är en lösenfrasigenkännare som har till uppgift att avgöra om en angiven lösenfras är den rätta. Av säkerhetsskäl känner sådana igenkännare vanligtvis inte själva till lösenfrasen de söker, utan kan bara känna igen den när de ser den. Det finns många metoder för detta och syftet med klassen är att tillhandahålla ett enhetligt gränssnitt till dem alla och dölja detaljerna.')+P+wrap('Det här paketet innehåller implementationer av flera specifika metoder för lösenfraser utöver basklassen.')+P+wrap('DENNA MODUL ÄR FÖRÅLDRAD (THIS MODULE IS DEPRECATED). För en modul som är mer utbyggbar och mindre begränsad av äldre algoritmer kan du i stället använda Crypt::Passphrase.')),
 'python3-catalogus':('Klasser för registerliknande koppling mellan namn och objekt',
 wrap('Catalogus tillhandahåller ett enkelt och utbyggbart registersystem som låter dig:')+P+bullets(['Registrera objekt efter namn','Hämta objekt efter namn','Läsa in objekt vid behov','Upprätthålla typsäkerhet med stöd för generiska typer'],'*')),
 'python3-vcsgraph':('Grafalgoritmer för versionshanteringssystem',
 wrap('Det här paketet innehåller grafrelaterade algoritmer som är användbara för versionshanteringssystem, bland annat:')+P+bullets(['Topologisk sortering (tsort)','Grafoperationer (graph)'])+P+wrap('Paketet innehåller en implementation i Rust för prestandakritiska operationer via PyO3-bindningar.')),
 'rapidjson-dev':('Snabb JSON-tolk och generator för C++ med SAX-/DOM-liknande API',
 wrap('RapidJSON är ett försök att skapa den snabbaste JSON-tolken och generatorn.')+P+bullets([
 'Litet men komplett. Stöder både SAX- och DOM-liknande API. SAX-tolken omfattar bara några hundra kodrader.',
 'Snabbt. I samma storleksordning som strlen(). Valfritt stöd för SSE2/SSE4.2 för acceleration.',
 'Självständigt. Minimalt beroende av standardbibliotek. Inget beroende av BOOST eller ens STL.',
 'Kompakt. Varje JSON-värde upptar 16 respektive 20 byte på 32- respektive 64-bitarsmaskiner, utöver lagring av textsträngar. Med den anpassade minnesallokeraren allokerar tolken minne kompakt under tolkningen.',
 'Fullständig efterlevnad av RFC7159. Stöder UTF-8, UTF-16 och UTF-32.',
 'Stöder både tolkning på plats, där strängar avkodas direkt i JSON-källtexten, och icke-destruktiv tolkning, där strängar avkodas till nya buffertar.',
 'Tolkar tal som int/unsigned/int64_t/uint64_t/double beroende på indata.',
 'Stöder anpassad minnesallokering. Standardallokeraren för minnespoolen kan också få en användarbuffert, exempelvis på användarens heap eller programmets stack, för att minimera allokering.'])),
 'libgradle-plugins-java':('Kraftfullt byggsystem för JVM – alla insticksmoduler',
 wrap('Gradle är ett byggverktyg med fokus på byggautomatisering och stöd för utveckling i flera språk. Om du bygger, testar, publicerar och distribuerar programvara på valfri plattform erbjuder Gradle en flexibel modell som kan stödja hela utvecklingscykeln från kompilering och paketering av kod till publicering av webbplatser. Gradle har utformats för att stödja byggautomatisering i flera språk och plattformar, däribland Java, Scala, Android, C/C++ och Groovy, och är nära integrerat med utvecklingsverktyg och servrar för kontinuerlig integration som Eclipse, IntelliJ och Jenkins.')+P+wrap('Det här paketet innehåller de vanliga Gradle-insticksmodulerna utom:')+P+bullets(['Zinc-kompilatorn','Kotlin DSL','AWS S3','Google APIs'],'*')),
 'libobjenesis-java':('Java-bibliotek för att skapa ett nytt objekt av en viss klass',
 wrap('Objenesis är ett litet Java-bibliotek som har ett enda syfte, att skapa ett nytt objekt av en viss klass. Java stöder redan denna dynamiska instansiering av klasser med Class.newInstance(). Det fungerar dock bara om klassen har en lämplig konstruktor. Det finns många fall där en klass inte kan instansieras på detta sätt, exempelvis när klassen har:')+'\n'+bullets(['Konstruktorer som kräver argument.','Konstruktorer som har sidoeffekter.','Konstruktorer som kastar undantag.'],'*')+'\n'+wrap('Därför ser man ofta begränsningar i bibliotek som säger att klasser måste ha en standardkonstruktor. Objenesis försöker övervinna dessa begränsningar genom att kringgå konstruktorn när objekt instansieras.')),
 'restic-rest-server':('HTTP-server med hög prestanda för Restics REST-bakände-API',
 wrap('REST Server ger ett säkert och effektivt sätt att säkerhetskopiera data på distans med säkerhetskopieringsklienten restic och rest:-URL:er.')+P+wrap('För att autentisera användare stöder servern en .htpasswd-fil. Privata arkiv per användare kan aktiveras för att begränsa vad varje användare kommer åt. Den stöder också HTTPS som transport i stället för HTTP.')+P+wrap('Ett läge för enbart tillägg tillåter att nya säkerhetskopior skapas men förhindrar att befintliga säkerhetskopior raderas eller ändras. Det stöds också.')+P+wrap('Den kan även exponera Prometheus-mätvärden och paketet innehåller en exempelpanel för Grafana.')+P+wrap('REST Server använder exakt samma katalogstruktur som den lokala bakänden, så du bör kunna komma åt den både lokalt och via HTTP, även samtidigt.')),
 'fonts-tlwg-sawasdee-ttf':('Thailändskt TrueType-typsnitt Sawasdee',
 wrap('Det här paketet tillhandahåller det dekorativa thailändska typsnittet Sawasdee från TLWG i TrueType-format.')+P+wrap('Typsnittet har rundade thailändska glyfer för dekoration. Det kan också användas för stilfull brödtext.')),
}
