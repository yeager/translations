"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'free42-nologo':('Free42 är en ny implementation av räknaren HP-42S',
 wrap('Det är en fullständig omskrivning som inte använder någon HP-kod och inte kräver någon ROM-avbild av HP-42S. Det går att läsa in och spara program. En FPU krävs.')),
'gmediarender':('Liten UPnP-medieåtergivare utan grafiskt gränssnitt',
 wrap('gmediarender är en UPnP-medieåtergivare för POSIX-kompatibla system, som Linux eller UNIX. Den implementerar serverkomponenten som ger UPnP-styrenheter möjlighet att återge medieinnehåll (ljud, video och bilder) från en UPnP-medieserver.')+P+
 wrap('gmrender-resurrect är en avknoppning av GMediaRender, vars utveckling uppströms lades ned.')),
'gnu-efi':('Bibliotek för utveckling av EFI-program',
 wrap('GNU-verktygskedja för att bygga program som kan köras i den miljö som Intels EFI (Extensible Firmware Interface) tillhandahåller. EFI är en specifikation för fast programvara motsvarande ”BIOS” på systemen ia64 (IPF), IA-32 (x86) och x86_64.')),
'hexcompare':('Verktyg för att jämföra och identifiera binärfiler',
 wrap('hexcompare är ett curses-baserat verktyg för att jämföra två binärfiler och identifiera skillnader mellan dem. Skillnaderna visas sedan visuellt med ett interaktivt blockdiagram. Hexcompare är användbart vid forensiska undersökningar när du har två filer och vill jämföra dem för att se om de är identiska eller likartade.')),
'jekyll':('Enkel statisk webbplatsgenerator med bloggstöd',
 wrap('Jekyll är en enkel statisk webbplatsgenerator med bloggstöd. Det tar en mallkatalog (som representerar en webbplats i råform), kör den genom Textile- eller Markdown- och Liquid-konverterare och skapar en komplett statisk webbplats som kan tillhandahållas med Apache eller en valfri webbserver.')+P+
 wrap('Det här är också motorn bakom GitHub Pages (http://pages.github.com), som du kan använda för att lagra projektets sida eller blogg direkt på GitHub.')+P+
 wrap('Det finns många tilläggsmoduler och bara de vanligaste föreslås av paketet. Sök efter fler med ”jekyll plugin”.')),
'labplot-data':('Datafiler för LabPlot',
 wrap('LabPlot är ett enkelt sätt att skapa, hantera och redigera diagram. Det låter dig skapa diagram baserade på data från ett kalkylblad eller på data som importerats från externa filer. Diagram kan exporteras till flera punktbilds- och vektorgrafikformat.')+P+
 wrap('Det här paketet innehåller datafilerna för LabPlot.')),
'libconfig-std-perl':('Läs och spara konfigurationsfiler i ett standardformat',
 wrap('Config::Std implementerar ännu ett förbannat system för konfigurationsfiler.')+P+
 wrap('Konfigurationsspråket är avsiktligt enkelt och begränsat och modulen anstränger sig för att bevara så mycket information som möjligt (sektionsordning, kommentarer osv.) när en konfigurationsfil uppdateras.')),
'libdshconfig1':('Bibliotek för tolkning av konfigurationsfiler för dsh – körningsbibliotek',
 wrap('Körningsbibliotek för tolkning av konfigurationsfiler, som krävs för att köra program med stöd för dsh-konfigurationsfiler.')+P+
 wrap('dsh använder det här biblioteket för att tolka konfigurationsfiler.')),
'libenv-sanctify-perl':('Perl-modul för lexikalt avgränsad miljö (%ENV)',
 wrap('Env::Sanctify är en modul som ger lexikalt avgränsad hantering och återställning av %ENV. Med den här modulen kan man lägga till eller ändra miljövariabler och senare återställa miljön manuellt eller automatiskt när objektets räckvidd upphör.')+P+
 wrap('Det här är användbart för att hantera miljön som förgrenade processer och underprocesser ärver.')),
}
