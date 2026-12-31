"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libprismatic-schema-clojure':('Clojure(Script)-bibliotek för deklarativ databeskrivning och validering',
 wrap('Schema är ett uttrycksfullt språk för att beskriva datastrukturer med en rad funktioner:')+P+
 bullets(['Datavalidering med beskrivande felmeddelanden om fel (riktade till programmerare)',
 'Annotering av funktionsargument och returvärden med valfri validering vid körning',
 'Schemastyrd datatypomvandling som automatiskt, koncist och säkert kan konvertera komplexa datatyper'],'*')),
'libpspell-dev':('Utvecklingsfiler för program med stöd för pspell',
 wrap('Det här paketet innehåller huvudfiler och statiska bibliotek för att utveckla program med stöd för det portabla stavningsgränssnittet (pspell).')+P+
 wrap('Du behöver det här paketet ENDAST (ONLY) om du tänker bygga program som länkar mot pspells statiska bibliotek. Du behöver inte installera paketet om du bara vill använda programmet Aspell för stavningskontroll.')),
'libpuppetlabs-http-client-clojure':('Clojure-omslag kring libhttpasyncclient-java',
 wrap('puppetlabs-http-client är ett omslag kring Apache HttpAsyncClient som tillhandahåller ytterligare funktioner för att konfigurera SSL på ett sätt som är kompatibelt med Puppet.')),
'libpuppetlabs-i18n-clojure':('Clojure-bibliotek för internationalisering',
 wrap('puppetlabs-i18n tillhandahåller hjälpfunktioner för åtkomst till JVM:s lokaliseringsfunktioner och automatiserar hanteringen av meddelanden och resursknippen. Verktygen för översättare använder GNU gettext så att de kan arbeta med PO-filer, som används allmänt och har ett stort utbud av verktyg.')),
'libpuppetlabs-ring-middleware-clojure':('Gemensam Ring-mellanprogramvara för Puppet-projekt',
 wrap('Det här är mellanprogramvara för Ring avsedd för webbtjänsten Trapperkeeper Jetty9. Paketet innehåller också gemensam Ring-mellanprogramvara för Puppet-projekt och hjälpfunktioner som ska användas med den.')),
'libraynes-fs-clojure':('Hjälpbibliotek för filsystem i Clojure',
 wrap('raynes-fs är en samling funktioner som samverkar med filsystemet. Det omsluter java.io.File och stöder simulering av ett beteende liknande en aktuell arbetskatalog i JVM.')),
'libring-codec-clojure':('Clojure-bibliotek för kodning och avkodning av data',
 wrap('ring-codec tillhandahåller funktioner för att koda och avkoda data i format som är vanliga i webbprogram:')+P+
 bullets(['Procentkodning och avkodning','URL-kodning och avkodning','Base64-kodning och avkodning','Formulärkodning och avkodning'],'*')),
'libring-servlet-clojure':('Bibliotek för webbprogram i Clojure, servlet-verktyg',
 wrap('Ring är ett bibliotek för webbprogram i Clojure inspirerat av Pythons WSGI och Rubys Rack. Genom att abstrahera HTTP-detaljerna till ett enkelt, enhetligt API gör Ring det möjligt att bygga webbprogram av modulära komponenter som kan delas mellan olika program, webbservrar och webbramverk.')+P+
 wrap('Det här paketet innehåller RINGS bibliotek med servlet-hjälpfunktioner.')),
'librole-basic-perl':('Enkel implementation av roller',
 wrap('Role::Basic tillhandahåller en enkel implementation av roller utan att använda Moose.')),
'libslingshot-clojure':('Utökat bibliotek för throw och catch i Clojure',
 wrap('Slingshot är ett Clojure-bibliotek som tillhandahåller utökade ersättare för throw och catch, try+ och throw+.')+P+
 wrap('Båda är till 100% kompatibla med Clojures och Javas inbyggda try och throw, både i källkod och vid körning. De tillhandahåller också nya funktioner som förenklar användningen genom att utnyttja Clojures funktioner som kartor, poster och destrukturering. Bland annat:')+P+
 bullets(['throw+ kan kasta valfritt Java-objekt, inte bara sådana vars klass härleds från java.lang.Throwable (exempelvis Clojure-kartor eller poster)',
 'catch-satser i try+ kan fånga alla Java-objekt som kastats av throw+, Clojures throw eller Javas throw',
 'Selektorer i catch-satser kan matcha klassnamn, nyckel-värdevektorer, predikat med mera',
 'Information om kontexten där ett undantag kastades är tillgänglig via ett dolt argument som exempelvis innehåller det fångade objektet, undantagsmeddelanden och stackspår'],'*')),
'libssl-utils-clojure':('Bibliotek för hantering av SSL-certifikat i JVM',
 wrap('ssl-utils tillhandahåller ett bibliotek som förenklar hanteringen av SSL-certifikat i JVM. Det stöder hantering av ett begränsat antal X.509-certifikatutökningar.')),
'libstring-camelcase-perl':('Perl-modul för att konvertera strängar till och från CamelCase',
 wrap('String::CamelCase tillhandahåller funktioner för att konvertera strängar till och från CamelCase. Det inkluderar också wordsplit som returnerar en lista över orden i strängen, oavsett om de skrivits med versala ordinitialer eller separerats med understreck.')),
}

short, long = REVIEW["libslingshot-clojure"]
long = long.replace("\n  * ", "\n .\n  * ")
REVIEW["libslingshot-clojure"] = short, long
