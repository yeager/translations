"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'plasma-nano':('Plasma-skal för inbyggda enheter',
 wrap('Ett minimalt paket med Plasma-skalet avsett för inbyggda enheter.')),
'python3-lxc':('Verktyg för Linux Containers i användarrymden (Python 3-bindningar)',
 wrap('Containrar är isolerade områden i ett system med egna namnrymder för filsystem, nätverk, PID, IPC, CPU och minnesallokering. De kan skapas med funktionerna Control Group och Namespace som ingår i Linux-kärnan.')+P+
 wrap('Det här paketet innehåller bindningarna för Python 3.x.')),
'python3-searpc':('Python 3-bindningar för ramverket Searpc',
 wrap('Searpc hanterar serialisering och deserialisering i RPC. Transportdelen överlåts åt användarna.')+P+
 wrap('Det här paketet innehåller Python 3-bindningarna för Searpc.')),
'resvg':('SVG-renderingsbibliotek (kommandoradsverktyg)',
 wrap('resvg är ett kommandoradsverktyg för att rendera SVG-filer baserat på en statisk delmängd av SVG Full 1.1. Det är ett snabbt, litet och portabelt SVG-bibliotek med flera bakändar, utformat för specialfall.')+P+
 wrap('resvg stöder bakändarna Cairo och Qt.')),
'ruby-rgen':('Ramverk för modellering och generering i Ruby',
 wrap('RGen är ett ramverk för modelldriven programvaruutveckling (MDSD) i Ruby.')+P+
 wrap('Det hjälper dig att bygga metamodeller, skapa instanser av modeller, ändra och omvandla modeller och slutligen generera godtyckligt textinnehåll från dem.')),
'showfoto':('Bildvisare och bildredigerare för KDE',
 wrap('showFoto är den fristående bildredigeraren i digiKam-projektet.')+P+
 wrap('Den körs utan digiKams bilddatabasstöd men tillhandahåller alla bildredigerarens funktioner.')),
'sqop':('Tillståndslöst kommandoradsgränssnitt för OpenPGP med Sequoia',
 wrap('sqop erbjuder en Rust-baserad implementation av det tillståndslösa kommandoradsgränssnittet för OpenPGP.')+P+
 wrap('Detta standardbaserade gränssnitt är en implementation av https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/, avsedd för interoperabilitetstester och enkla OpenPGP-kommandon utan att lämna några spår i filsystemet. Det här paketet innehåller följande körbara filer byggda från Rust-paketet ”sequoia-sop”:')+'\n'+bullets(['sqop'])),
't-prot':('Visningsfilter för internetmeddelanden',
 wrap('Programmet tillhandahåller ”TOFU-Protection” för att förbättra läsbarheten hos e-post och nyhetsinlägg. TOFU är en tysk akronym för ”Text oben, Fullquote unten”, vilket syftar på den tyvärr utbredda svarsstril som lämnar alla citat otrimmade och bara lägger till lite text överst. Skriptet filtrerar irriterande sändlistefötter, långa signaturer och TOFU samt komprimerar följder av tomma rader, utropstecken och så vidare.')+P+
 wrap('Det erbjuder för närvarande exempelkonfigurationer för att använda t-prot med heirloom-mailx, INN 2, mailcap, Mutt eller slrn. Det bör gå att göra likadant med andra program som låter ett meddelande passera genom ett filter innan det visas. Om du använder ett sådant program är vi intresserade av att få din konfiguration.')),
'tmuxp':('Sessionshanterare för tmux',
 wrap('Sessionshanteraren för tmux stöder både JSON- och YAML-konfigurationer. Tillgängliga funktioner:')+'\n'+bullets([
 'Tillåter både enkla och mycket detaljerade konfigurationer',
 'Kan lagra och läsa in flera sessioner',
 'Kan använda egna startskript, exempelvis för att installera projektberoenden innan tmux laddas',
 'Sessionsfrysning: tar en ögonblicksbild av aktuell tmux-layout, sökvägar i panelerna och fönster-/sessionsnamn och skriver resultatet som en tmuxp-konfiguration'])+P+
 wrap('Det här är ett beroendepaket.')),
'vboot-kernel-utils':('Verifierade startverktyg för Chrome OS som krävs för att signera kärnor',
 wrap('Det här paketet tillhandahåller programmet futility, inklusive programmet vbutil_kernel som krävs för att signera anpassade kärnor så att de kan startas på Chrome OS-enheter, det vill säga Chromebook.')),
'widelands-data':('Fantasybaserat realtidsstrategispel (datafiler)',
 wrap('Det här paketet innehåller grafik och banor för Widelands.')+P+
 wrap('Widelands är ett strategispel som eftersträvar ett spelsätt liknande Settlers II från BlueByte.')+P+
 wrap('I spelet börjar du på ett litet landområde med bara några få användbara resurser. Med dem kan du bygga ett imperium med många tusen invånare. På vägen dit måste du bygga upp en ekonomisk infrastruktur, utforska omgivande marker och möta fiender som försöker styra världen precis som du.')),
'ares':('Noggrann multisystememulator',
 wrap('ares är en emulator för system från Atari, Nintendo, Sega, Sony, NEC, SNK, Microsoft, Coleco, Bandai och Benesse. Den härstammar från higan och bsnes och fokuserar på korrekthet och bevarande. SNES-emuleringen är särskilt komplett och välpolerad.')),
}
