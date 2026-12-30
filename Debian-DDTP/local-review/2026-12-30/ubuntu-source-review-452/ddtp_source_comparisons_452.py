"""Locally compared server, XML and desktop descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'opensmtpd':('Säker, tillförlitlig, resurssnål och lättkonfigurerad SMTP-server',
  wrap('OpenSMTPD-servern strävar efter att vara:')+'\n'+bullets([
   'Så säker som möjligt. Den använder privilegieseparation för att begränsa följderna av möjliga säkerhetsfel.',
   'Så tillförlitlig som möjligt. E-post som har accepterats får inte gå förlorad.',
   'Resurssnål genom att täcka vanliga användningsfall.',
   'Lätt att konfigurera med syntax som påminner om OpenBSD:s Packet Filter (PF).',
   'Snabb och effektiv med godtagbar prestanda även för stora köer.'],'*')),
 'subversion-tools':('Diverse verktyg för Apache Subversion',
  wrap('Det här paketet innehåller olika verktyg för Apache Subversion-klienter och -servrar:')+'\n'+bullets([
   'svn-backup-dumps: skript för inkrementell säkerhetskopiering via dumpfiler',
   'svn-bisect: sök efter en regression genom att halvera revisionsintervallet',
   'svn-clean: ta bort versionshanteringsfria filer från en arbetskopia',
   'svn-hot-backup: säkerhetskopieringsskript främst för BDB-förråd',
   'svn_apply_autoprops: tillämpa egenskapsinställningar från .subversion/config på ett befintligt förråd',
   "svn_load_dirs: mer avancerat alternativ till 'svn import'",
   'svnwrap: ange umask till 002 innan svn eller svnserve anropas',
   'fsfs-access-map: konvertera strace-utdata till en FSFS-åtkomstkarta',
   'Flera exempel på krokskript: commit-access-control, commit-email, log-police, mailer, svnperms, verify-po'],'*')+
  '\n .\n'+wrap('Obs! Vissa av skripten underhålls inte av uppströmsprojektet och kan ändras radikalt eller försvinna i framtida versioner. Några kräver paket i listan Recommends.')),
 'ruby-erubis':('Snabb och utökningsbar eRuby-implementation med stöd för flera språk',
  wrap('Erubis är en mycket snabb eRuby-implementation med följande funktioner:')+'\n'+bullets([
   'Stöd för flera språk (Ruby/PHP/C/Java/Scheme/Perl/JavaScript)',
   'Stöd för automatisk escapning','Automatisk trimning av blanksteg runt <% %>',
   'Anpassningsbart inbäddningsmönster (standard <% %>)',
   'Stöd för bearbetningsinstruktioner (PI) som inbäddningsmönster',
   'Ett kontextobjekt finns och det är enkelt att kombinera eRuby-mallar med YAML-filer',
   'En print-sats finns','Lätt att utöka och anpassa i en underklass','Stöd för Ruby on Rails'],'*')),
 'ksystemlog':('Visare för systemloggar',
  wrap('KSystemLog visar systemets alla loggar grupperade efter Allmänt (standardlogg, autentisering, kärna, X.org med flera) och valfria tjänster (Apache, Cups med flera). Det innehåller många funktioner för att göra loggfilerna lättlästa:')+
  '\n'+bullets(['Färgläggning av loggrader efter allvarlighetsgrad','Flikvy för att visa flera loggar samtidigt',
    'Automatisk visning av nya loggrader','Detaljerad information om varje loggrad'],'*')+
  '\n .\n'+wrap('Det här paketet ingår i KDE:s administrationsmodul.')),
 'python3-zict':('Verktyg för muterbara avbildningar för Python 3',
  wrap('Gränssnittet för ordböcker och muterbara avbildningar är kraftfullt och mångsidigt.')+
  '\n .\n'+bullets([
   'Lagrar data på olika platser, exempelvis i minnet, på disk eller i arkivfiler.',
   'Hanterar gamla data med olika principer, såsom LRU eller slumpmässig utkastning.',
   'Kan koda eller omvandla data när de läggs till eller tas bort ur avbildningen, exempelvis genom komprimering eller kodning.'],'*')+
  '\n .\n'+wrap('Det här paketet innehåller Python 3-versionen.')),
 'libevas1-engines-x':('Evas-modul med X11-motorerna',
  paras('Evas är ett renodlat API för ritytor på flera visningssystem. Det kan rita kantutjämnad text och mjukt över- och underprovtagningsskalade bilder, alfablanda objekt med mera.',
        'Det abstraherar bort visningssystemets egenskaper för grafikritning genom att implementera en rityta där grafiska objekt kan skapas, hanteras och ändras. Därefter hanterar det renderingskedjan på ett sätt som är optimerat för den underliggande enheten för att minimera omritningar, via ett programeffektivt API.',
        'Det här är en del av Enlightenment Foundation Libraries (EFL).',
        'Det här paketet innehåller de X11-relaterade Evas-motormodulerna:')+
  '\n'+bullets(['GL/X11','Programvarubaserad X11 (Xlib/XCB)'])),
 'librngom-java':('Java-bibliotek för tolkning av RELAX NG-grammatiker',
  paras('RNGOM är ett Java-bibliotek med öppen källkod för att tolka RELAX NG-grammatiker.',
        'RNGOM kan bland annat:')+'\n'+bullets([
   'tolka XML-syntaxen','tolka den kompakta syntaxen',
   'kontrollera alla semantiska begränsningar enligt specifikationen',
   'tolka RELAX NG till programdefinierade datastrukturer',
   'bygga en standarddatastruktur baserad på den binariserade enkla syntaxen eller en annan datastruktur som bevarar mer av den tolkade informationen',
   'tolka främmande element och attribut i ett schema','tolka kommentarer i ett schema'],'*')),
 'libstax-ex-java':('Utökat StAX-API',
  wrap('Projektet utvecklar några utökningar som kompletterar JSR-173 StAX-API:t inom följande områden:')+'\n .\n'+bullets([
   'Möjliggör återanvändning av tolkinstanser, vilket är viktigt i miljöer med höga prestandakrav som JAXB och JAX-WS.',
   'Förbättrar stödet för läsning från XML-informationsmängder som inte är textbaserade, exempelvis FastInfoset.',
   'Förbättrar stödet för namnrymder.'],'*')),
 'nginx-light':('Nginx webb- och proxyserver (grundversion)',
  paras('Nginx (”engine X”) är en webb- och omvänd proxyserver med hög prestanda, skapad av Igor Sysoev. Den kan användas både som fristående webbserver och som proxy för att minska belastningen på bakomliggande HTTP- eller e-postservrar.',
        'Det här metapaketet tillhandahåller en mycket liten version av nginx med endast den minimala uppsättningen funktioner och moduler.',
        'STANDARDMODULER FÖR HTTP: Core, Access, Auth Basic, Auto Index, Empty GIF, FastCGI, Map, Proxy, Rewrite, SCGI, uWSGI.',
        'VALFRIA HTTP-MODULER: Auth Request, Charset, Gzip, Gzip Precompression, Headers, HTTP/2, Index, Log, Real IP, Slice, SSI, SSL, Stub Status, Thread Pool, WebDAV, Upstream.',
        'TREDJEPARTSMODULER: Echo.')),
 'r-cran-xml':('GNU R-paket för tolkning och generering av XML',
  wrap('Det här paketet tillhandahåller funktioner för språket R för att:')+'\n .\n'+bullets([
   'tolka XML-filer, URL:er och strängar med antingen DOM (Document Object Model), som bygger på träd, eller den händelsestyrda mekanismen SAX (Simple API for XML)',
   'generera XML-innehåll till buffertar, filer, URL:er och interna XML-träd',
   'läsa DTD:er som R-objekt'],'*')),
}
