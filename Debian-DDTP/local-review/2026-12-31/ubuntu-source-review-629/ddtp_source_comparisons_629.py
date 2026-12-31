"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'fonts-alee':('Fria Hangul-TrueType-typsnitt',
 wrap('Det här paketet innehåller fria TrueType-typsnitt för hangul skapade av A Lee.')+P+
 wrap('Bandal, Bangwool, Guseul, Eunjin och EunjinNakseo är allmänna Hangul-TrueType-typsnitt som innehåller koreanska stavelsetecken. Bandal, Bangwool, Eunjin och EunjinNakseo innehåller även Latin9-tecken (iso8859-15).')),
'fonts-cns11643-kai':('Kinesiskt TrueType-typsnitt, TW-Kai',
 wrap('Teckenuppsättningen CNS 11643 (Chinese National Standard 11643), officiellt även kallad ”Chinese Standard Interchange Code”, är officiellt standardteckenuppsättningen för Republiken Kina. (I praktiken är varianter av Big5 de facto-standard.)')+P+
 wrap('TW-Kai har släppts av RDEC, Executive Yuan, ROC. Det täcker teckenplan 1 till 9 som definieras av CNS11643.')),
'gnome-usage':('Enkel systemövervakare för GNOME',
 wrap('Usage är ett GNOME-program som låter dig övervaka systemresurser som processor (CPU), minne, nätverk och diskutrymme.')),
'ircii':('Internet Relay Chat-klient',
 wrap('Programmet ircII är ett termcap-baserat helskärmsgränssnitt till Internet Relay Chat. Det ger full åtkomst till alla normala IRC-funktioner och en mängd ytterligare alternativ. Den här versionen kan visa mIRC-färger. Det stöder ”/encrypt -cast”.')),
'libapache2-mod-log-sql-ssl':('Lagra Apache-förfrågningsloggar med SQL – SSL-utökning',
 wrap('mod_log_sql är en loggningsmodul för Apache som loggar alla förfrågningar till en databas.')+P+
 wrap('För loggning av SSL-anslutningsinformation (chiffer, hash osv.).')),
'libcrypto-equality-clojure':('Clojure-bibliotek som skyddar mot tidsbaserade attacker',
 wrap('crypto-equality är ett mycket litet Clojure-bibliotek som skyddar mot tidsbaserade attacker vid jämförelse av strängar eller bytesekvenser. Det är främst avsett för att jämföra värden från användare med hemligheter som programmet lagrar, till exempel token eller nycklar.')),
'libcrypto-random-clojure':('Säker slumptalsgenerator för Clojure',
 wrap('crypto-random är ett litet Clojure-bibliotek för att generera kryptografiskt säkra slumpmässiga byte och strängar.')),
'libdicomscope-jni':('OFFIS DICOM-visare (JNI-filer)',
 wrap('DICOMscope är en fri DICOM-visare som kan visa okomprimerade monokroma DICOM-bilder från alla bildmodaliteter och som stöder bildskärmskalibrering enligt DICOM del 14 samt presentationstillstånd.')+P+
 wrap('DICOMscope erbjuder en utskriftsklient (DICOM Basic Grayscale Print Management) som också implementerar den valfria SOP-klassen Presentation LUT.')+P+
 wrap('Utvecklingen av denna prototyp beställdes av ”Committee for the Advancement of DICOM” och den demonstrerades vid European Congress of Radiology ECR 1999. En förbättrad version utvecklades för ”DICOM Display Consistency Demonstration” vid RSNA InfoRAD 1999.')+P+
 wrap('Den aktuella utgåvan har demonstrerats vid ECR 2001 och innehåller många tillägg, bland annat en utskriftsserver, stöd för krypterad DICOM-kommunikation, digitala signaturer och strukturerad rapportering.')+P+
 wrap('Det här paketet innehåller de arkitekturberoende JNI-filerna.')),
'libgringotts2':('Bibliotek för inkapsling och kryptering av data med gringotts',
 wrap('Ett litet, lättanvänt, trådsäkert C-bibliotek som ursprungligen utvecklades för Gringotts. Syftet är att kapsla in data (allmänna data, både ASCII och binärdata) i en krypterad och komprimerad fil. Det använder starka krypteringsalgoritmer för att skydda data så väl som möjligt och låter användaren ha fullständig kontroll över alla algoritmer som används i processen.')+P+
 wrap('För kryptering använder libgringotts C-biblioteken MCrypt och MHash av Nikos Mavroyanopoulos.')),
'libiberty-dev':('Bibliotek med hjälpfunktioner som används av GNU-program',
 wrap('Biblioteket libib är en samling underrutiner som används av olika GNU-program och som saknas eller inte fungerar på vissa system.')+P+
 wrap('Det här biblioteket bör inte användas av annan programvara, men används tyvärr redan av sådan. Det finns ingen garanti för ett stabilt biblioteks-API och inget delat bibliotek tillhandahålls.')),
'libjava-classpath-clojure':('Granska Javas klassökväg från Clojure-program',
 wrap('java.classpath är ett Clojure-bibliotek som ger åtkomst till Javas klassökväg. Funktionen `classpath` returnerar en sekvens av java.io.File-objekt som representerar alla JAR-filer och kataloger på klassökvägen.')),
'libjbzip2-java':('Bibliotek för komprimering och dekomprimering med bzip2',
 wrap('jbzip2 är ett Java-bibliotek för komprimering och dekomprimering med bzip2. Det kan användas som ersättning för Apache-klasserna CBZip2InputStream / CBZip2OutputStream. Det förväntas vara ungefär lika snabbt vid komprimering men 5 % till 10 % snabbare vid dekomprimering.')),
'libjoptsimple-java':('Java-bibliotek för tolkning av kommandoradsalternativ',
 wrap('JOpt Simple är ett Java-bibliotek för att tolka kommandoradsalternativ, som de du kan skicka vid ett anrop till javac.')+P+
 wrap('För enkelhetens skull försöker JOpt Simple så långt som möjligt följa kommandoradssyntaxen i POSIX getopt() och GNU getopt_long(). Det strävar också efter att göra konfiguration av alternativtolken och hämtning av alternativ och deras argument enkelt och uttrycksfullt, utan att vara alltför klipskt.')),
}
