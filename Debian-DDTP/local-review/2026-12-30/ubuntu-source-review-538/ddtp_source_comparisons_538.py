"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'aumix-common':('Enkelt textbaserat mixerprogram (gemensamma filer)',
 wrap('aumix är ett litet och lättanvänt program för att styra mixern på ditt ljudkort. Det körs i textläge med ncurses-biblioteket eller från kommandoraden (icke-interaktivt). Det kan läsa standardinställningar från en fil och även automatiskt spara och återställa mixerinställningarna vid avstängning och uppstart.')+P+
 wrap('Det här paketet tillhandahåller arkitekturoberoende filer för aumix.')),
'budgie-session':('Sessionshanterare för Budgie',
 wrap('Sessionshanteraren för Budgie ansvarar för att starta kärnkomponenterna i skrivbordsmiljön Budgie.')+P+
 wrap('Det här paketet innehåller översättningarna och datafilerna som krävs för en Budgie-skrivbordssession.')),
'fonts-denemo':('Typsnitt med notskriftssymboler för Denemo',
 wrap('Denemo är en fri (GPL) grafisk redigerare för notskrift som låter dig snabbt mata in noter som sätts med notsättningsprogrammet LilyPond. Det skapar noter direkt från din inmatning som överträffar den kommersiella konkurrensen. Du kan komponera, transkribera, arrangera, lyssna på musiken och mycket mer.')+P+
 wrap('Det här paketet innehåller typsnitten med notskriftssymboler.')),
'gvproxy':('Säker nätverksstack för containermiljöer (program)',
 wrap('Det här paketet tillhandahåller en nätverksstack liknande libslirp eller VPNKit, men skriven i Go. Det bygger på gVisor.')+P+
 wrap('Det här paketet tillhandahåller proxy- och omslagsverktyget för användning med qemu')),
'libcgi-psgi-perl':('Anpassa CGI.pm till PSGI-protokollet',
 wrap('CGI::PSGI är avsett för utvecklare av webbprogramsramverk som för närvarande använder CGI för att hantera frågeparametrar och vill att ramverken ska följa PSGI-protokollet.')),
'libdata-ical-perl':('Perl-modul för att hantera iCalendar-filer (RFC2445)',
 wrap('Data::ICal tillhandahåller en implementation av Perl-objekt som representerar ett givet VCALENDAR-objekt enligt iCalendar-protokollet (RFC 2445, MIME-typen ”text/calendar”), som det implementeras i många populära kalenderprogram som Apples iCal.')+P+
 wrap('Varje Data::ICal-objekt är en samling ”poster”, vilka är objekt i en underklass till Data::ICal::Entry. De typer av poster som definieras av iCalendar (som kallar dem ”komponenter”) omfattar händelser, uppgifter, journalposter, indikatorer för ledig/upptagen tid och tidszonsbeskrivningar, men den här modulen implementerar för närvarande bara uppgifter och händelser.')),
'libdata-uuid-perl':('Globalt/universellt unika identifierare (GUID/UUID)',
 wrap('Data::UUID tillhandahåller ett ramverk för att generera UUID version 3 (Universally Unique Identifiers, även kallade GUID, Globally Unique Identifiers). Ett UUID är 128 bitar långt och garanteras skilja sig från alla andra UUID/GUID som genereras fram till år 3400.')+P+
 wrap('UUID:er användes ursprungligen i Network Computing System (NCS) och senare i Open Software Foundation:s (OSF) Distributed Computing Environment. För närvarande använder många olika tekniker UUID:er för att ge olika programvarukomponenter en unik identitet. Microsoft COM/DCOM använder exempelvis GUID:er i stor utsträckning för att unikt identifiera klasser, program och komponenter i nätverksanslutna system.')+P+
 wrap('Algoritmen för UUID-generering som används av det här tillägget beskrivs i Internet Draft ”UUIDs and GUIDs” av Paul J. Leach och Rich Salz. (Se RFC 4122.) Det tillhandahåller ett rimligt effektivt och tillförlitligt ramverk för att generera UUID:er och stöder ganska höga allokeringshastigheter, 10 miljoner per sekund per maskin, och lämpar sig därför för att identifiera både extremt kortlivade och mycket beständiga objekt på ett givet system såväl som över nätverket.')),
'libffmpeg-nvenc-dev':('FFmpeg-headerfiler för gränssnitt till kodek-API:er från NVIDIA',
 wrap('NVIDIAs NVDEC (tidigare NVCUVID) och NVENC erbjuder avlastning av videodekodning och kodning från CPU:n till GPU:n. NVDEC och NVENC stöds av NVIDIA-kort från och med 2012.')+P+
 wrap('Det här paketet innehåller headerfiler som definierar API:et för att använda NVENC och NVDEC i program, exempelvis i ffmpeg.')),
}
