"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'cmake-format':('Källkodsformaterare för CMake-listfiler',
 wrap('Innehåller flera verktyg för att formatera och kontrollera CMake-konfigurationsfiler.')+P+
 bullets(['cmake-annotate kan skapa formaterad HTML från dina listfiler.','cmake-format kan formatera dina listfiler snyggt.','cmake-lint kan kontrollera dina listfiler efter problem.'],'*')),
'cronie':('Demon för processchemaläggning',
 wrap('cronie är en demon som kör angivna program vid schemalagda tidpunkter och valfritt skickar genererade utdata till användaren via e-post. Det är en förgrening av ursprungliga ISC cron och innehåller många förbättringar, såsom:')+'\n'+
 bullets(['Stöd för inotify (endast Linux)','Stöd för klustring','Fullständigt PAM-stöd'])+P+
 wrap('cronie är helt kompatibelt med ISC cron (Debians vanliga jobbschemaläggare) och kan användas som en direkt ersättare.')),
'cu':('Ring upp ett annat system',
 wrap('Kommandot cu används för att ringa upp ett annat system och fungera som en uppringningsterminal, främst över en seriell anslutning. Det kan också utföra enkla filöverföringar utan felkontroll.')+P+
 wrap('cu ingår i UUCP-källkoden men har delats ut i ett eget paket eftersom det kan vara användbart även om du inte använder uucp.')),
'cup':('LALR-tolkgenerator för Java(tm)',
 wrap('CUP är ”Constructor of Useful Parsers”, ett system för att generera tolkar från enkla LALR-specifikationer. Det fyller samma funktion som det mycket använda programmet YACC och erbjuder faktiskt de flesta av YACC:s funktioner. CUP är dock skrivet i Java, använder specifikationer med inbäddad Java-kod och skapar tolkar som är implementerade i Java.')),
'famfamfam-silk':('Fri, mjuk ikonuppsättning med över 700 ikoner på 16×16 bildpunkter',
 wrap('”Silk” är en fri ikonuppsättning med mjukt rundade konturer som innehåller över 700 ikoner på 16 gånger 16 bildpunkter i PNG-format. Med ett stort urval av ikoner finns det säkert något som faller dig i smaken.')),
'gwakeonlan':('Väck datorer med Wake on LAN',
 wrap('gWakeOnLan är ett GTK+-verktyg för att väcka avstängda datorer med funktionen Wake on LAN. Både lokalt läge och internetläge stöds.')+P+
 wrap('Datorerna som ska väckas måste stängas av med mottagning av Wake on LAN-magicpaket aktiverad.')),
'ipcalc-ng':('Parameterkalkylator för IPv4- och IPv6-adresser',
 wrap('Det här är ett modernt konsolverktyg som hjälper till med beräkningar av nätverksadresser för IPv4 och IPv6.')+P+
 wrap('Det kan både skriva ut lättläst information om ett nätverk eller en adress och användas av skript eller andra program.')+P+
 wrap('Det är också ett utmärkt verktyg för att lära ut och lära sig om beräkningar av nätverksadresser.')+P+
 wrap('Det kan skriva ut en sammanfattning av den angivna nätverksadressen, har flera kommandoradsalternativ för den information som ska skrivas ut och stöder IPv6 transparent. Dessutom använder det libGeoIP, om det finns tillgängligt, för att tillhandahålla geografisk information.')),
'kdesvn-kio-plugins':('Subversions I/O-moduler för KDE',
 wrap('Det här paketet innehåller KIO-moduler för svn, svn+file, svn+http, svn+https och svn+ssh. Det gör att du kan komma åt Subversion-arkiv inifrån alla KDE-program med stöd för KIO.')+P+
 wrap('Det här paketet ingår i kdesvn.')),
}
