"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'aspell-bg':('Bulgarisk ordbok för aspell',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för bulgariska i GNU Aspells stavningskontroll.')+P+
 wrap('Det innehåller både en rent bulgarisk och en blandad bulgarisk-engelsk ordbok som är användbar för att kontrollera stavningen i blandade texter.')),
'aspell-is':('Isländsk ordbok för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för isländska i GNU Aspells stavningskontroll.')),
'aspell-lt':('Aspell-ordbok för litauiska (LT)',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för litauiska i GNU Aspells stavningskontroll.')),
'cruft-ng':('Program för att analysera flyktiga restfiler på systemet',
 wrap('cruft-ng är ett program som undersöker ditt system efter sådant som inte borde finnas där men gör det, så kallat skräp, eller efter sådant som borde finnas där men saknas.')+P+
 wrap('cpigs fungerar som standard ungefär som dpigs men för flyktiga data. Det skriver ut paketet med mest flyktiga data, vanligen apt eller plocate. Det kan också dumpa hela sitt tillstånd till en CSV-fil för mer ingående analys.')+P+
 wrap('Både cruft-ng och cpigs baserar de flesta av sina resultat på databaserna för dpkg och plocate och använder också en inbyggd egen regeluppsättning för att matcha flyktiga filer')+'\n'+
 ' - '+wrap('även kallade ”ghost”-filer i rpm-baserade system - mot motsvarande motor.').lstrip()+P+
 wrap('Paket som vill dokumentera sådana flyktiga filer kan göra det med dh-cruft.')),
'debspawn':('Bygg i nspawn-behållare',
 wrap('Debspawn är ett verktyg för att bygga Debianpaket i en isolerad miljö med systemd-nspawn-behållare. Genom att använda behållare kan Debspawn isolera byggen från värdsystemet mycket bättre än traditionella chroot-baserade byggmiljöer.')+P+
 wrap('Debspawn är utformat för att vara både lättanvänt för människor och lätt att integrera i ett automatiserat paketbyggflöde.')),
'dvb-tools':('Samling kommandoradsverktyg för DVB',
 wrap('Det här är en serie verktyg för att testa och arbeta med DVB med dess senaste V5-API. Verktygen kan också arbeta med DVBv3-API:et.')+P+
 wrap('De nuvarande verktygen är:')+P+
 wrap('dvb-fe-tool: ett enkelt testprogram som läser från frontenden. Det låter dig också ändra det förvalda leveranssystemet. I framtiden kan det användas för att ändra valfri egenskap via kommandoraden.')+P+
 wrap('dvb-format-convert: konverterar från initiala avstämningsdatafiler för zap och scan till det nya formatet för DVBv5.')+P+
 wrap('dvbv5-scan: ett skanningsverktyg för DVBv5.')+P+
 wrap('dvbv5-zap: ett kanalvalsverktyg för DVBv5. Det låter dig ställa in en DVB-kanal och se en DVB-tjänst, exempelvis genom att ta emot video- och ljudströmmarna via ett annat program som använder dvr-enheten.')),
'elpa-lsp-mode':('Emacs-klient och bibliotek för Language Server Protocol',
 wrap('Ett Emacs Lisp-bibliotek för att implementera klienter till servrar som använder Microsofts Language Server Protocol (v3.0)[1].')+P+
 wrap('Biblioteket är utformat för att integreras med befintliga IDE-ramverk för Emacs (completion-at-point, xref från och med Emacs 25.1, flycheck med flera).')+P+
 wrap('[1]: https://github.com/Microsoft/language-server-protocol')),
'elpa-pdf-tools':('Visa och interagera med PDF i Emacs',
 wrap('Det här läget ersätter DocView för PDF-filer. Den viktigaste skillnaden är att sidor skapas vid behov och lagras i minnet.')+P+
 wrap('Du kan också hämta alla slags uppgifter om ett dokument, lägga till kommentarer, kopiera och klistra in, följa länkar med mera.')+P+
 wrap('Med synctex kan du också komma åt TeX-källan för en del av dokumentet.')),
}
