"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'fldigi':('Digitalt modemprogram för radioamatörer',
 wrap('Fldigi är ett modemprogram som stöder de flesta digitala trafikslag som används av radioamatörer i dag. Du kan också använda programmet för att kalibrera ljudkortet mot WWV eller göra ett frekvensmätningstest. Programmet har även en CW-avkodare. Fldigi är skrivet med hjälp av det grafiska gränssnittet (GUI) Fast Light Toolkit X.')),
 'gcc-riscv64-unknown-elf':('GCC-korskompilator för RISC-V-processorer',
 wrap('Kompilator för direkt körning utan operativsystem på inbyggda RISC-V-kretsar, både 32- och 64-bitars.')),
 'gpxviewer':('Visar GPS-spår som samlats in i GPX-format',
 wrap('Det här programmet låter användaren läsa in ett GPS-spår i GPX-filformat och visa det på ett överskådligt sätt. Några mätvärden visas, exempelvis varaktighet och högsta hastighet. Spåret visas också på en OpenStreetMap-karta där du kan panorera och zooma.')),
 'grub-xen-host':('GRand Unified Bootloader, version 2 (Xen-värdversion)',
 wrap('GRUB är en portabel och kraftfull starthanterare. Den här versionen av GRUB har en renare konstruktion än sina föregångare och tillhandahåller följande nya funktioner:')+P+bullets(['Skript i grub.cfg med BASH-liknande syntax.','Stöd för moderna partitionstabeller som GPT.','Modulärt skapande av grub.cfg via update-grub. Paket som tillhandahåller GRUB-tillägg kan lägga till egna skriptregler och utlösa uppdateringar genom att anropa update-grub.'])+P+wrap('Det här paketet ser till att GRUB-binäravbildningar som kan användas för att starta en Xen-gäst (PV-GRUB) finns i kontrolldomänens filsystem.')),
 'kiwix':('Offlineläsare för Wikipedia',
 wrap('Kiwix är en läsare och hanterare för frånkopplad användning av innehåll på nätet som Wikipedia, Project Gutenberg eller TED Talks. Kiwix låter dig läsa och söka i innehållet offline som om det fanns på nätet. I likhet med en webbläsare arbetar Kiwix med det hårt komprimerade ZIM-filformatet.')),
 'libclass-std-perl':('Modul för att skapa standardiserade ”inside-out”-klasser',
 wrap('Class::Std är en Perl-modul som tillhandahåller verktyg för att på ett smidigt och standardiserat sätt implementera klasstrukturen ”inside-out object”. Tillvägagångssättet, som också kallas flyweight-skalarer, lagrade attribut och inverterade index, beskrivs närmare i dokumentationen för paketet.')),
 'libcrypt-ssleay-perl':('OpenSSL-stöd för LWP',
 wrap('Den här Perl-modulen stöder HTTPS-protokollet under LWP, så att en LWP::UserAgent kan göra HTTPS-förfrågningar med GET, HEAD och POST. Se perldoc LWP för mer information om POST-förfrågningar.')+P+wrap('Paketet Crypt::SSLeay innehåller Net::SSL, som automatiskt läses in av LWP::Protocol::https vid HTTPS-förfrågningar och tillhandahåller den SSL-koppling som behövs för att modulen ska fungera via de föråldrade modulerna Crypt::SSLeay::CTX, Crypt::SSLeay::Conn och Crypt::SSLeay::X509.')+P+wrap('Arbetet med Crypt::SSLeay har fortsatt enbart för att ge HTTPS-stöd åt LWP, libwww-biblioteken för Perl. Om du vill komma åt OpenSSL-API:t via Perl kan du i stället titta på Sampos Net::SSLeay, som finns i Debian som paketet libnet-ssleay-perl.')),
 'libembree4-4':('Högeffektiva kärnor för strålspårning – körtidsbibliotek',
 wrap('Intel(R) Embree är en samling högeffektiva kärnor för strålspårning utvecklade hos Intel. Målgruppen är ingenjörer som utvecklar grafikprogram och vill förbättra prestandan i sina fotorealistiska renderingsprogram med Embrees prestandaoptimerade strålspårningskärnor. Kärnorna är optimerade för de senaste Intel(R)-processorerna med stöd för instruktionerna SSE, AVX, AVX2 och AVX-512. Intel(R) Embree stöder val av kod vid körning för att välja de genomgångs- och byggalgoritmer som bäst motsvarar processorns (CPU) instruktionsuppsättning.')+P+wrap('Det här paketet innehåller körtidsbiblioteket för att bygga program som använder Embree.')),
}
