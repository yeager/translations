"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'node-blueimp-md5':('JavaScript-bibliotek som implementerar MD5-hashalgoritmen',
 wrap('JavaScript-implementation av MD5. Kompatibel med servermiljöer som Node.js, modulladdare som RequireJS eller webpack och alla webbläsare.')+P+
 wrap('Meddelandesammandragsalgoritmen MD5 är kryptografiskt bruten men fortfarande en ofta använd hashfunktion som skapar ett 128-bitars hashvärde.')),
'nvptx-tools':('Samling verktyg för GCC-verktygskedjor för nvptx-none',
 wrap('Verktygen består av:')+'\n'+bullets(['nvptx-none-as: ”assemblerare” för PTX.','nvptx-none-ld: ”länkare” för PTX.','nvptx-none-run: kör PTX-binärfiler som kompilerats med -mmainkernel.'])+'\n'+
 wrap('Dessutom installeras följande symboliska länkar:')+'\n'+bullets(["nvptx-none-ar: länk till GNU/Linux-värdsystemets ar.","nvptx-none-ranlib: länk till GNU/Linux-värdsystemets ranlib."])),
'pgloader':('Extrahera, omvandla och läs in data i PostgreSQL',
 wrap('pgloader importerar data från olika slags källor och läser in dem i PostgreSQL med COPY.')+P+
 wrap('Kommandospråket beskrivs i manualsidan och gör det möjligt att ange var datakällan finns, dess format samt hur data ska bearbetas och omvandlas.')+P+
 wrap('Källformaten som stöds omfattar CSV, platta filer med fast bredd, dBase3-filer (DBF) samt SQLite- och MySQL-databaser. För de flesta av dessa format kan pgloader automatiskt identifiera schemat och skapa tabeller och index i PostgreSQL. För MySQL går det att redigera CAST-regler direkt från pgloader-kommandot.')),
'php-kissifrot-php-ixr':('Incutios XML-RPC-bibliotek (IXR)',
 wrap('Det här är en förgrening av det ursprungliga SVN-arkivet för Incutios PHP XML-RPC-bibliotek (IXR), som fanns på Google Code.')+P+
 wrap('Incutios XML-RPC-bibliotek (IXR) är främst utformat för att vara lättanvänt. Det innehåller både klient- och serverklasser och är utformat för att dölja så mycket som möjligt av XML-RPC:s funktion som möjligt för användaren. En viktig funktion är automatisk typomvandling från PHP-typer till XML-RPC-typer och omvänt. Det gör att utvecklare kan skriva webbtjänster med mycket liten kunskap om den underliggande XML-RPC-standarden.')+P+
 wrap('Det enkla gränssnittet döljer ett stort antal ytterligare XML-RPC-specifikationer. Biblioteket har alla funktioner som krävs för mer omfattande implementationer av webbtjänster.')+P+
 wrap('https://scripts.incutio.com/xmlrpc/')+'\n'+wrap('https://web.archive.org/web/20160115201135/http://scripts.incutio.com/xmlrpc/')),
'pychess':('Funktionsrik och lättanvänd schackklient',
 wrap('Målet med pychess är att tillhandahålla en funktionsrik, snygg och lättanvänd schackklient för GNOME-skrivbordet.')+P+
 wrap('Klienten ska kunna användas både av dem som är helt nya på schack och av dem som vill använda en dator för att ytterligare förbättra sitt spel.')+P+
 wrap('Funktioner omfattar:')+'\n'+bullets(['Gränssnitt med flikar','Läs- och skrivstöd för pgn och epd','Tips och spionläge','Stöd för xboard/cecp-motorer','Inbyggd motor baserad på Python','Öppningsbok med SQLite','Rent gränssnitt och rena dialogrutor','Inbyggd kontroll av drag','Markering av tillåtna drag','Stöd för att dra och släppa'], ' ')),
'python3-oscrypto':('Kryptografibibliotek för Python',
 wrap('TLS-socklar (SSL), nyckelgenerering, kryptering, dekryptering, signering, verifiering och KDF:er med operativsystemets kryptografibibliotek. Det kräver ingen kompilator och förlitar sig på operativsystemet för korrigeringar. Det fungerar på Windows, OS X och Linux/BSD.')),
'ruby-activejob':('Ramverk för jobb med utbytbara köer (del av Rails)',
 wrap('Active Job är ett ramverk för att deklarera jobb och köra dem på en mängd olika köbakänder. Jobben kan vara allt från regelbunden rensning till debiteringar och utskick. Allt som kan delas upp i små arbetsenheter och köras parallellt passar.')),
'ruby-rbpdf':('Ruby-bibliotek för att skapa PDF',
 wrap('Mallinsticksmodul som gör det möjligt att inkludera RBPDF-mallfiler med ERB-stöd, vilket exempelvis kan användas för att skapa PDF-filer i webbprogram.')+P+
 wrap('Det här paketet tillhandahåller huvudbiblioteket.')),
}
