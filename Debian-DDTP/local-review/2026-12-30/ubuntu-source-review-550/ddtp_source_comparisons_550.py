"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'libcss-dom-perl':('Gränssnitt till Document Object Model för Cascading Style Sheets',
 wrap('Den här uppsättningen moduler tillhandahåller de CSS-specifika gränssnitt som beskrivs i W3C:s DOM-rekommendation. Klassen CSS::DOM implementerar själv DOM-gränssnitten StyleSheet och CSSStyleSheet.')),
'libdata-url-java':('Stöd för data-URL:er enligt RFC 2397',
 wrap('Stöd för data-URL:er enligt specifikationen i RFC 2397 (https://www.ietf.org/rfc/rfc2397.txt)')),
'libfilesys-notify-simple-perl':('Enkel filsystemsövervakare',
 wrap('Filesys::Notify::Simple är en Perl-modul som tillhandahåller ett enkelt och enhetligt gränssnitt för att få aviseringar om ändringar på en angiven sökväg i filsystemet. Den kan använda inotify2 på Linux, fsevents på Mac OS X, kqueue på FreeBSD och FindFirstChangeNotification på Windows och gör annars en fullständig genomsökning av katalogen.')),
'libgit2-dev':('Git-bibliotek på låg nivå (utvecklingsfiler)',
 wrap('libgit2 är en portabel implementation i ren C av kärnmetoderna i det distribuerade versionshanteringssystemet Git, tillhandahållen som ett återinträdesbart länkbart bibliotek med ett stabilt API.')+P+
 wrap('Det här paketet innehåller utvecklingsfilerna för libgit2.')),
'libiconloader-java':('Smart ikonladdare för Java med stöd för HiDPI-bilder (Retina)',
 wrap('Det här behövs för att läsa in bilder i darcula, som har samma författare.')),
'libjetty9-extra-java':('Java-motor för servlets och webbserver, extrabibliotek',
 wrap('Jetty är en HTTP-servletserver med öppen källkod skriven till 100 % i Java. Den har utformats för att vara resurssnål, snabb, möjlig att bädda in, utbyggbar och flexibel och är därmed en idealisk plattform för dynamiska HTTP-begäranden från alla Java-program. Extrabiblioteken omfattar jetty-management, jetty-naming, jetty-servlet-tester, jetty-ajp, jetty-java5-threadpool, jetty-client, jetty-rewrite-handler, jetty-plus och jetty-annotations')),
'libmldbm-sync-perl':('Perl-modul för säker samtidig åtkomst till MLDBM-databaser',
 wrap('MLDBM::Sync omsluter MLDBM-gränssnittet genom att hantera samtidig åtkomst till MLDBM-databaser med fillåsning och uttryckligen tömma I/O-buffertar vid låsning och upplåsning. Det nya API:et [Read]Lock()/UnLock() kan användas för att serialisera begäranden logiskt och förbättra prestandan för samlade läsningar och skrivningar.')),
'libmodule-refresh-perl':('Verktyg för att uppdatera %INC-filer när de ändras på disk',
 wrap('Module::Refresh är en generalisering av funktionerna i Apache::StatINC och Apache::Reload. Det är utformat för att underlätta enkel iterativ utveckling i en beständig miljö.')+P+
 wrap('Det kräver inte mod_perl.')),
'libmoosex-strictconstructor-perl':('Låt objektkonstruktorer avbryta vid okända attribut',
 wrap('Att använda ”use MooseX::StrictConstructor” i stället för enbart ”use Moose” gör konstruktorerna strikta. Om konstruktorn anropas med ett attributargument som klassen inte deklarerar anropar den ”Carp::confess()”. Det är ett bra sätt att fånga små skrivfel.')),
'libresidfp0':('Bibliotek för programvaruemulering av MOS 6581/8580-SID-kretsen',
 wrap('Libresidfp är en baklängeskonstruerad programvaruemulering av MOS 6581 SID-kretsen (Sound Interface Device). Kretsen användes i Commodore 64. Biblioteket kan länkas in i program som emulerar MOS 6510 MPU för att spela musik skapad för C64-datorn.')),
'libstring-approx-perl':('Perl-tillägg för ungefärlig matchning (fuzzy matching)',
 wrap('String::Approx låter dig matcha och ersätta strängar ungefärligt. Med det kan du efterlikna fel som skrivfel och stavfel, närbesläktade ordformer (colour color), genetiska mutationer (GAG ACT) och förkortningar (McScot, MacScot).')),
'libxml-generator-perl':('Perl-modul för att skapa XML-filer',
 wrap('XML::Generator är en enkel Perl-modul som hjälper till att generera XML. Du kan skapa ett generatorobjekt och sedan anropa en metod för varje tagg och ange innehållet som argument till metoden.')),
}
