"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
def separated(items, marker='*'):
 return P.join(bullets([item],marker) for item in items)
REVIEW={
 'libclass-container-perl':('Perl-modul för att sammanfoga objektramverk transparent',
 wrap('Modulen Class::Container underlättar byggandet av ramverk med flera samverkande klasser. Den utformades först för HTML::Mason, där Compiler, Lexer, Interpreter, Resolver, Component, Buffer och flera andra objekt måste kunna skapa varandra transparent och skicka rätt parametrar till rätt klass, eventuellt genom att ersätta något av objekten med egna underklasser.')+P+wrap('De viktigaste funktionerna i Class::Container är:')+P+separated(['Deklaration av parametrar som används av varje medlem i ett klassramverk','Transparent överföring av konstruktörsparametrar till den klass som behöver dem','Möjlighet att automatiskt och transparent skapa ett (automatiskt) eller flera (manuellt) inneslutna objekt'],'*')),
 'libtest-longstring-perl':('Modul för att testa likhet mellan strängar',
 wrap('Test::LongString är en Perl-testmodul med funktioner för att testa likheten mellan långa strängar. Vid fel ger den mer användbar diagnostisk information genom att:')+P+bullets(['Rapportera längden på de strängar som har jämförts','Rapportera längden på strängarnas gemensamma prefix','Automatiskt återge icke-ASCII-tecken som \\x{xx}'],'*')),
 'openvpn-auth-ldap':('OpenVPN-modul för LDAP-autentisering',
 wrap('En insticksmodul som implementerar autentisering med användarnamn och lösenord via LDAP för OpenVPN 2.x. Den har följande funktioner:')+P+bullets(['Enkel konfigurationsfil i Apache-stil.','Åtkomstbegränsningar baserade på LDAP-grupper.','Autentiserar mot alla LDAP-servrar som stöder enkla LDAP-bindningar, inklusive Active Directory.'])),
 'libglazedlists-java':('Java-bibliotek för listtransformation',
 wrap('Glazed Lists har följande funktioner:')+'\n'+bullets(['API-kompatibilitet med ArrayList','Generiska TableModels','Enkel dynamisk filtrering och sortering','Hög prestanda','Utformat för samtidighet','Swing eller SWT','Fritt och öppet'])),
 'libjarjar-java':('Ompaketering av tredjeparts-jar-filer',
 wrap('Ett verktyg som gör det enkelt att ompaketera Java-bibliotek och bädda in dem i din egen distribution. Detta är användbart av två skäl:')+P+bullets(['Du kan enkelt distribuera en enda jar-fil utan externa beroenden.','Du kan undvika problem när ditt bibliotek beror på en viss version av ett bibliotek som kan stå i konflikt med beroendena för ett annat bibliotek.'])),
 'python3-zarr':('Blockindelade, komprimerade, N-dimensionella arrayer för Python',
 wrap('Zarr är ett Python-paket som tillhandahåller en implementation av komprimerade, blockindelade, N-dimensionella arrayer, utformade för parallellberäkningar. Några av funktionerna är:')+P+bullets(['Skapa N-dimensionella arrayer med valfri NumPy-datatyp.','Dela upp arrayer längs valfri dimension.','Komprimera block med den snabba Blosc-metakompressorn eller med zlib, BZ2 eller LZMA.','Lagra arrayer i minnet, på disk, i en zip-fil, på S3 och så vidare.','Läsa en array samtidigt från flera trådar eller processer.','Skriva till en array samtidigt från flera trådar eller processer.','Ordna arrayer i hierarkier via grupper.','Använda filter för att förbehandla data och förbättra komprimeringen.'])),
}
