"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'libmodule-depends-perl':('Perl-modul för att identifiera ett distributionspakets beroenden',
 wrap('Module::Depends extraherar modulberoenden från ett uppackat distributionsträd.')+P+wrap('Module::Depends utvärderar endast filerna {MY,}META.{json,yml} som följer med distributionen. Detta fungerar inte förrän alla distributioner innehåller sådana filer, så titta på Module::Depends::Intrusive.')),
'libmosquitto-dev':('Klientbibliotek för MQTT version 5.0/3.1.1/3.1, utvecklingsfiler',
 wrap('Det här är headerfilen och manualsidan för C-biblioteket libmosquitto1, ett bibliotek för att implementera MQTT-klienter för version 5.0/3.1.1/3.1. Paketet behövs för utveckling med libmosquitto1.')),
'libpicocli-java':('Litet bibliotek för kommandoradstolkning i Java-program',
 wrap('Picocli är ett ramverk i en enda fil för att skapa Java-program med kommandoradsgränssnitt och nästan ingen kod. Det stöder olika kommandoradssyntaxer, däribland POSIX, GNU och MS-DOS. Picocli skapar hjälptexter för användning med många anpassningsmöjligheter och med ANSI-färger och stilar. Program baserade på Picocli kan ha TAB-komplettering på kommandoraden som visar tillgängliga alternativ, alternativparametrar och underkommandon på alla nivåer av nästlade underkommandon.')),
'libposix-2008-perl':('Perl-gränssnitt till POSIX.1-2008 och senare',
 wrap('POSIX::2008 tillhandahåller många av de gränssnitt som anges i POSIX.1-2008 och senare och som kärnmodulen POSIX utelämnar, implementerar i Perl eller hanterar felaktigt.')+P+wrap('Det innehåller också ett antal icke-standardiserade gränssnitt och konstanter i Linux, BSD och Solaris som är utökningar av POSIX.')),
'libzmq-ffi-perl':('Versionsoberoende Perl-bindningar för zeromq med ffi',
 wrap('ZMQ::FFI erbjuder ett högnivågränssnitt för objektorienterad användning av zeromq som är oberoende av den underliggande libzmq-versionen. Där semantiken skiljer sig åt skickar det anropen till rätt bakomliggande implementation. Eftersom det använder ffi behövs varken XS eller kompilering. Från och med 1.00 är ZMQ::FFI implementerat med FFI::Platypus.')),
'mon':('Övervaka värdar, tjänster med mera och larma vid problem',
 wrap('"mon" är ett verktyg för att övervaka tjänsters tillgänglighet. Tjänster kan vara nätverksrelaterade, gälla miljöförhållanden eller vara något annat som kan testas med programvara. Om en tjänst är otillgänglig kan mon meddela dig via syslog, e-post, personsökare eller ett skript som du väljer. Du kan styra vem som får varje larm utifrån tid på dygnet eller veckodag och hur ofta ett befintligt problem ska larma på nytt.')+P+wrap('Mer information finns på http://mon.wiki.kernel.org')),
'powerman':('Centraliserad hantering av strömfördelningsenheter (PDU)',
 wrap('PowerMan är ett verktyg för att styra strömfördelningsenheter (PDU) från en central plats. Det lämpar sig för fjärrdrift i datacenter eller datorkluster.')+P+wrap('PowerMan har inbyggt stöd för flera RPC-varianter och konfiguration i stil med Expect gör det enklare att lägga till nya enheter.')+P+wrap('Det här paketet innehåller kärnsystemet och har stöd för Genders, HTTP-enheter och ett användargränssnitt i NCurses.')),
'python3-docstring-parser':('Tolkar dokumentationssträngar i Python i reST-, Google- och Numpydoc-format',
 wrap('Tolkar dokumentationssträngar i Python. Stöder för närvarande dokumentationssträngar i ReST-, Google-, Numpydoc- och Epydoc-stil.')),
}
