"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
import textwrap
P='\n .\n'
REVIEW={
'ruby-chunky-png':('Rent Ruby-bibliotek för läsning och skrivning av PNG på chunk-nivå',
 wrap('Det här biblioteket i ren Ruby kan läsa och skriva PNG-bilder utan att vara beroende av ett externt bildbibliotek som RMagick. Det strävar efter att vara minneseffektivt och rimligt snabbt.')+P+
 wrap('Funktioner:')+'\n'+bullets([
 'Avkodar alla bilder som PNG-standarden tillåter. Detta omfattar alla standardiserade färglägen, alla bitdjup samt alla alternativ för transparens, sammanflätning och filtrering.',
 'Kodning av bilder stöder alla färglägen (äkta färg, gråskala och indexerat) och transparens för alla dessa lägen. Det bästa färgläget väljs automatiskt utifrån antalet använda färger.',
 'Läs- och skrivåtkomst till bildens bildpunkter.',
 'Läs- och skrivåtkomst till alla bildmetadata som lagras i chunkar.',
 'Minneseffektivt (använder ett Fixnum, det vill säga 4 eller 8 byte minne per bildpunkt beroende på maskinvaran).',
 'Förhållandevis snabbt med Ruby-mått mätt genom att bara använda heltalsaritmetik och en mycket optimerad sparrutin.',
 'Samverkan med RMagick om du verkligen behöver det.'],'*')),
'ruby-posix-spawn':('Ruby-implementation av posix_spawn(2) för snabbare processkapning',
 wrap('Biblioteket posix-spawn har som mål att implementera en delmängd av Ruby 1.9-gränssnittet `Process::spawn` på ett sätt som utnyttjar snabba gränssnitt för att starta processer när de finns tillgängliga och tillhandahåller rimliga reservlösningar på system där de saknas.')+P+
 wrap('Anrop till `fork(2)` blir långsammare när föräldraprocessen använder mer minne eftersom sidtabellerna måste kopieras. Vid många vanliga användningar av fork(), där det följs av en av funktionerna i exec-familjen för att starta barnprocesser (`Kernel#system`, `IO::popen`, `Process::spawn`, med flera), går det att undvika denna extra kostnad genom att använda särskilda gränssnitt för att starta processer (`posix_spawn()`, `vfork()`, med flera).')),
'ruby-roadie':('Bibliotek för att skapa HTML-e-post',
 wrap('E-postklienter har dåligt stöd för stilmallar och vissa av dem blockerar hämtning av stilmallar. Det enklaste sättet att hantera detta är att använda inbäddade stilar (`style="..."`), men det är felbenäget och svårt att arbeta med eftersom du inte kan använda klasser eller återanvända formatering i din HTML.')+P+
 wrap('Roadie försöker förenkla sändningen av HTML-e-post genom att bädda in stilmallar och skriva om relativa URL:er åt dig.')),
'usermetricsservice':('Tjänst som exporterar anonyma användarmätvärden',
 wrap('Lobusermetrics låter program lagra intressanta numeriska data lokalt för senare presentation, exempelvis i Ubuntu Greeters ”flower”-infografik.')+P+
 textwrap.fill('Alla data lagras lokalt i /var/usermetrics/.',79,initial_indent='  - ',subsequent_indent='    ')+'\n'+textwrap.fill('Inga data samlas in centralt via en webbtjänst eller på annat sätt, och inga data skickas över internet.',79,initial_indent='  - ',subsequent_indent='    ')+P+
 wrap('De enda data som kan lagras är numeriska, exempelvis ”antal e-postmeddelanden” eller ”antal bilder tagna”. Inga personligt identifierande uppgifter lagras med det här biblioteket.')+P+
 wrap('Komponenterna i Libusermetrics används av operativmiljön Lomiri.')+P+
 wrap('Det här paketet innehåller tjänsten som lagrar mätvärdena.')),
'wlopm':('Strömhantering för Wayland-utgångar',
 wrap('wlopm är en enkel klient som implementerar zwlr-output-power-management-v1, vilket låter klienter styra strömhanteringslägen för utgångar som för närvarande ingår i kompositorns utrymme. Det gör att wlopm kan stänga av utgångar när systemet är inaktivt.')),
'aspell-ro':('Rumänsk ordbok för GNU aspell',
 wrap('Det här innehåller rumänska ordböcker som kan användas med aspell för att kontrollera och korrigera stavningen i rumänska texter.')+P+
 wrap('Varning! Observera att den nuvarande ordsamlingen är mycket liten och att stavningskontrollen därför kan rapportera många felaktiga stavfel.')),
'blueprint-compiler':('Märkspråk för GTK:s gränssnittsfiler',
 wrap('GtkBuilder-formatet i XML är ganska omfångsrikt och många programutvecklare tycker inte om att använda WYSIWYG-redigerare för att skapa gränssnitt. Blueprint-filer är avsedda att vara ett koncist och lättläst format som gör det enklare att skapa och redigera GTK-gränssnitt. Internt kompileras det till GtkBuilder-XML som en del av programmets byggsystem. Det tillför inga nya funktioner utan gör bara de befintliga funktionerna mer tillgängliga. ')+'\n'+
 wrap('Ett annat mål är att ha utmärkta utvecklarverktyg, inklusive en språkserver, så att det krävs mindre kunskap om formatet. Förhoppningen är att detta ska öka användningen av avancerade funktioner som GtkExpression.')),
'dh-make-perl':('Hjälpverktyg för att skapa Debianpaket från Perl-moduler',
 wrap('dh-make-perl skapar de filer som krävs för att bygga ett Debian-källkodspaket från ett Perl-paket. Det fungerar för de flesta enkla paket och är också användbart för att komma igång med paketering av Perl-moduler. Med ett Perl-paketnamn kan det också automatiskt hämta paketet från CPAN.')+P+
 wrap('dh-make-perl kan också hjälpa till att hålla innehållet i debian/ aktuellt när uppströmsberoenden eller Debians arbetssätt ändras. Det kan även hjälpa till att förbättra befintliga Perl-modulpaket.')+P+wrap('Innehåller varianterna cpan2deb och cpan2dsc.')),
}
