"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'jupyterhub':('Fleranvändarserver för Jupyter-notebooks',
 wrap('Med JupyterHub kan du skapa en hubb för flera användare som startar, hanterar och förmedlar anslutningar till flera instanser av Jupyters enanvändarserver för notebooks.')+P+
 wrap('Project Jupyter skapade JupyterHub för att stödja många användare. Hubben kan erbjuda notebook-servrar till en studentklass, en dataforskargrupp på ett företag, ett vetenskapligt forskningsprojekt eller en grupp för högpresterande beräkningar.')),
'libjaxrs-api-java':('Java-API för RESTful-tjänster (JAX-RS)',
 wrap('Java API for RESTful Web Services tillhandahåller portabla API:er för att utveckla, exponera och komma åt webbprogram som utformats och implementerats enligt principerna för REST-arkitekturstilen.')),
'libnet-xmpp-perl':('XMPP-bibliotek för Perl',
 wrap('Net::XMPP är ett praktiskt verktyg för alla Perl-skript som vill använda direktmeddelandeprotokollet XMPP. Det är ingen klient i sig men tillhandahåller alla nödvändiga bakändsfunktioner för att enkelt kunna skapa en CGI-klient eller en Perl-klient för kommandoraden.')),
'libpam-pwdfile':('PAM-modul som tillåter autentisering via en fil liknande /etc/passwd',
 wrap('Den här PAM-modulen låter dig använda en textfil med valfritt namn och en struktur som liknar /etc/passwd för att autentisera användare.')),
'libpocozip112':('Zip-bibliotek för C++ Portable Components (POCO)',
 wrap('POCO C++ Libraries är en samling C++-klassbibliotek med öppen källkod som förenklar och påskyndar utvecklingen av portabla, nätverkscentrerade program i C++. Biblioteken integreras väl med C++ Standard Library och fyller många av de funktionella luckor som det lämnar.')+P+
 wrap('POCO är byggt strikt enligt standarden ANSI/ISO C++, inklusive standardbiblioteket. Bidragsgivarna försöker hitta en god balans mellan att använda avancerade språkfunktioner och att hålla klasserna begripliga och koden ren, konsekvent och lätt att underhålla.')+P+
 wrap('Det här paketet tillhandahåller POCO:s Zip-bibliotek.')),
'libpoe-perl':('Händelsestyrd komponentarkitektur för Perl',
 wrap('POE står för ”Perl Object Environment” och tillhandahåller bibliotek för händelsestyrda tillståndsmaskiner, I/O-abstraktion och objekt­hantering. Det innehåller högnivågränssnitt för socklar, larm och fil-I/O. Det kan användas som en samarbetsbaserad trådmiljö och/eller en portabel komponentarkitektur.')),
'libre1':('Allmänt bibliotek för realtidskommunikation med stöd för asynkron I/O',
 wrap('Libre är ett portabelt och generellt bibliotek för realtidskommunikation med stöd för asynkron I/O och en komplett SIP-stack med stöd för protokoll som SDP, RTP/RTCP, STUN/TURN/ICE, BFCP, HTTP och en DNS-klient.')+P+
 wrap('Funktioner för närvarande:')+P+
 bullets(['SIP-stack (RFC 3261)','SDP','RTP och RTCP','SRTP och SRTCP (Secure RTP)','DNS-klient','STUN/TURN/ICE-stack','BFCP','HTTP-stack med klient/server','WebSockets','Jitterbuffert','Asynkron I/O (poll, epoll, select, kqueue)','UDP/TCP/TLS/DTLS-transport','JSON-tolk','RTMP och RTMPS (Real Time Messaging Protocol)'],'*')+P+
 wrap('Mål för utformningen:')+P+
 bullets(['Portabel POSIX-källkod (ANSI C89 och ISO C99)','Robust, snabbt och med liten minnesförbrukning','RFC-efterlevnad','Stöd för IPv4 och IPv6'],'*')),
'librem1':('Verktygsbibliotek för bearbetning av ljud och video i realtid',
 wrap('Ett kompakt, portabelt och generellt bibliotek för bearbetning av ljud och video i realtid.')+P+
 wrap('Biblioteket har följande funktioner:')+'\n'+bullets(['Ljudbuffring, mixning, kodekar och omsampling','Videomixning, omskalning och konvertering av pixelformat'],'*')+P+
 wrap('Biblioteket utformades med följande mål:')+'\n'+bullets(['Portabel POSIX-källkod (ANSI C89 och ISO C99)','Intuitiva och användarvänliga API:er','Robust, snabbt och med liten minnesförbrukning'],'*')),
'libxml-sax-writer-perl':('Perl-modul för en SAX2 XML-skrivare',
 wrap('XML::SAX::Writer hjälper till att serialisera SAX2-representationer av XML-dokument till strängar, filer och andra plana representationer. Det hanterar teckenkodningar, konventioner för XML-escapesekvenser och så vidare. Det betraktas fortfarande som alfa, även om det har använts i begränsad omfattning i sammanhang som XML::LibXML och AxKit XML Application Server.')),
'libxml-stream-perl':('Modul för att hantera strömmande XML-data',
 wrap('XML::Stream är en Perl-modul som tillhandahåller metoder för att ansluta till en fjärrserver, skicka en XML-ström till servern och ta emot och tolka en XML-ström från servern.')+P+
 wrap('Den bygger främst på arbete för Jabber Development Teams Etherx XML Router. Mer information finns på <URL:http://xmpp.org/protocols/streams/>')),
'marknote':('Enkelt program för hantering av Markdown-anteckningar',
 wrap('Det stöder många formateringsalternativ som är användbara för anteckningar, exempelvis fetstil, kursiv stil, understrykning och genomstrykning samt rubriker, listor, kryssrutor, bilder och mer.')),
'nmh':('Uppsättning program för e-posthantering',
 wrap('Det här är e-postanvändaragenten nmh (läsare/sändare), en kraftfull och utbyggbar e-postläsare för kommandoraden. nmh passar utmärkt för personer som tar emot och bearbetar mycket e-post.')+P+
 wrap('Till skillnad från de flesta e-postanvändaragenter är nmh inte ett enda program utan en uppsättning program som körs från skalet. Det låter användaren utnyttja skalets fulla kraft i samordning med nmh. Flera gränssnitt finns, exempelvis mh-e (ett Emacs-läge), xmh och exmh (X11-klienter).')+P+
 wrap('nmh baserades ursprungligen på MH version 6.8.3 och är avsett att vara en (mestadels) kompatibel direkt ersättare för MH.')),
}
