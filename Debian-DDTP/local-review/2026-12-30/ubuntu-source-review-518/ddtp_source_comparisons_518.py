"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
import textwrap
P='\n .\n'
REVIEW={
'libdata-serializer-perl':('Modul som serialiserar datastrukturer',
 wrap('Data::Serializer tillhandahåller ett enhetligt gränssnitt till de olika serialiseringsmoduler som finns tillgängliga. Det lägger till funktioner för både komprimering och kryptering.')),
'libdbix-class-helpers-perl':('Samling hjälpfunktioner för DBIx::Class',
 wrap('DBIx::Class::Helpers samlar många användbara hjälpfunktioner för DBIx::Class som förenklar vanliga uppgifter.')),
'libfcgi-procmanager-perl':('Perl-modul för att hantera FastCGI-program',
 wrap('FCGI::ProcManager fungerar som en processhanterare för FastCGI och låter utvecklare finjustera prestandan i sina webbprogram och dra nytta av copy-on-write-semantiken i UNIX-kärnans processystem. Den kan hantera ett antal FastCGI-servrar och hanterar signaler åt dem.')),
'libiconv-hook1':('Utökning av iconv för libapache-mod-encoding',
 wrap('Det här biblioteket tillhandahåller en iconv-kompatibel gränssnittsrutin för mod_encoding.')+P+wrap('I konfigurationsdirektivet för mod_encoding stöds dessutom följande kodningsnamn:')+P+
 '  MSSJIS\n  - Detta är nästan samma som SJIS men är en Microsoft-variant av det.'+P+
 '  JA-AUTO-SJIS-MS\n'+textwrap.fill('Detta är en särskild konverterare som automatiskt identifierar UTF-8/JIS/MSSJIS/SJIS/EUC-JP. Den utför själv ingen konvertering.',79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False)),
'libnet-interface-perl':('Perl-modul för att hantera värdens nätverksgränssnitt',
 wrap('Net::Interface är en modul som ger åtkomst till värdens nätverksgränssnitt på ett sätt som liknar ifconfig(8). Version 1.00 är en fullständig omskrivning och har stöd för både IPV6 och traditionell IPV4.')+P+wrap('Både läs- och skrivåtkomst till nätverksenheternas attribut, inklusive skapande av nya logiska och fysiska gränssnitt, är tillgänglig där operativsystemet och modulen stöder det.')+P+wrap('NOTE: Många av funktionerna i Net::Interface, särskilt de som anger gränssnittsvärden, kräver privilegierad åtkomst till operativsystemets resurser. Där det är möjligt misslyckas Net::Interface utan att avbryta när det saknas tillräckliga rättigheter för den begärda åtgärden eller när åtgärden inte stöds.')),
'libopenni-sensor-primesense0':('PrimeSense-sensormoduler för ramverket OpenNI',
 wrap("OpenNI är ett ramverk för att hämta data som stöder 'Natural Interaction', det vill säga skelettspårning, gestspårning och liknande sätt att hämta data från människor. Det här paketet tillhandahåller moduler för OpenNI som hämtar data från PrimeSense-kameran för bearbetning med OpenNI-mellanprogramvara som PrimeSense NITE.")+P+wrap('Paketet innehåller alla sensormoduler som behövs för att arbeta med PrimeSense-kameran i OpenNI.')),
'libtie-cache-perl':('Modul för LRU-cache i minnet',
 wrap('Modulen Tie::Cache implementerar en cache enligt principen minst nyligen använd (LRU) i minnet via ett tie-gränssnitt. Varje gång data lagras i den bundna hashen får nyckel/värde-paret en tidsstämpel, och när cachen fylls tas de äldsta posterna bort för att ge plats åt nya.')+P+wrap('Cachen ”minns” alltså bara de senast skrivna posterna, upp till cachens storlek. Detta kan vara särskilt användbart om du använder stora mängder data men oftast bara använder en liten del av dem.')),
'mon-client':('Moduler för gränssnitt mot paketet mon',
 wrap('Det här är Perl5-moduler för gränssnitt mot paketet Mon för systemövervakning. De är avsedda att användas tillsammans med servern mon 1.2.x. För närvarande är endast klientgränssnittet implementerat, men mer funktionalitet som särskilda loggningsrutiner och beständiga övervakare övervägs.')+P+wrap('"mon" är ett verktyg för att övervaka tjänsters tillgänglighet. Mer information finns på http://www.kernel.org/software/mon/')),
}
