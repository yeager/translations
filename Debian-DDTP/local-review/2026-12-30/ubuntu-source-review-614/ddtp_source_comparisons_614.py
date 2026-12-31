"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'lua-ldap':('LDAP-bibliotek för Lua',
 wrap('Det här paketet innehåller LDAP-biblioteket för Lua som kan användas för att:')+'\n'+bullets([
 'Ansluta till en LDAP-server (OpenLDAP eller ADSI/WinLDAP);',
 'Utföra valfri operation (söka, lägga till, jämföra, ta bort, ändra och byta namn);',
 'Hämta poster och referenser från sökresultatet.'],'*')+P+wrap('Det här paketet innehåller körningsbiblioteket.')),
'makedumpfile':('Verktyg för att extrahera VMcore',
 wrap('Det här programmet används för att extrahera en delmängd av minnet som är tillgängligt via /dev/mem eller /proc/vmcore (för kraschdumpar). Det används för att skapa minnesavbilder utan överflödig information (nollsidor, användarprogram osv.).')),
'miniupnpd-nftables':('Lättviktig UPnP IGD- och PCP/NAT-PMP-demon – nftables-bakände',
 wrap('MiniUPnPd är en liten demon som kan installeras på en NAT-router för att tillhandahålla portmappningstjänster för UPnP IGD och PCP/NAT-PMP. Klienter i det lokala nätverket (LAN) kan då begära portmappningar. Den är kompatibel med dator-till-dator-program, meddelandeprogram och spelkonsoler som ansluter till onlinetjänster (inklusive Xbox LIVE och PlayStation Network).')+P+wrap('Det här paketet tillhandahåller miniupnpd med nftables-bakände.')),
'mysecureshell':('SFTP-server med åtkomstlistor (ACL)',
 wrap('MySecureShell har skapats för att ge de sftp/scp-protokoll som OpenSSH tillhandahåller fler funktioner. Som standard ger OpenSSH anslutna användare stor frihet, vilket innebär att du måste lita på dem.')+P+
 wrap('Målet med MySecureShell är att erbjuda OpenSSH:s kraft och säkerhet med utökade funktioner (som ACL) för att begränsa anslutna användare.')+P+
 wrap('MySecureShell skapades eftersom OpenSSH saknar funktioner för filöverföring. OpenSSH utformades inte som en lösning för filöverföring, och därför skapades MySecureShell.')+P+
 wrap('MySecureShell är ett skal för användare och ingår inte som en ändring av OpenSSH. Det har följande fördelar:')+'\n'+bullets([
 'Undviker att införa säkerhetshål i OpenSSH','Är inte beroende av en viss OpenSSH-version','Kräver ingen omkompilering av OpenSSH'],'*')),
'oomd':('OOM-hanterare i användarutrymmet för Linux-system',
 wrap('oomd använder PSI och cgroupv2 för att övervaka hela systemet. oomd vidtar sedan korrigerande åtgärder i användarutrymmet innan minnesbrist (OOM) uppstår i kärnan. Åtgärderna konfigureras via ett flexibelt insticksmodulsystem där egen kod kan skrivas. Som standard avslutas de processer som orsakar problemet. Detta ger stor flexibilitet eftersom varje arbetslast kan ha egna skyddsregler. Dessutom minimeras tiden i låsningstillstånd i kärnan.')),
'pcb-rnd-core':('Körbar pcb-rnd med kärnfunktionerna',
 wrap('Innehåller datamodellen, de vanligaste åtgärdskommandona och det inbyggda filformatet. Kan användas utan grafiskt gränssnitt, i batchläge eller med skript för automatiserad bearbetning, eller med ett grafiskt gränssnitt (GUI), om pcb-rnd-lib-gui och librnd:s grafiska HID:er är installerade).')),
'phoc':('Wayland-kompositor för mobiltelefoner',
 wrap('Phoc är en wlroots-baserad Wayland-kompositor som främst används på mobila enheter som telefoner och surfplattor.')+P+wrap('Du vill troligen använda Phosh (telefonskalet) tillsammans med den.')),
'photoflare':('Enkel men kraftfull bildredigerare',
 wrap('PhotoFlare är ett försök att göra snabb, enkel men kraftfull bildredigering tillgänglig för alla. PhotoFlare är inspirerad av bildredigeraren PhotoFiltre, som bara finns för ett annat operativsystem. PhotoFlare är utformad för nybörjare med målet att ge dem ett verktyg som är lätt att lära sig och använda.')),
'python3-infinity':('Ett allsidigt oändlighetsvärde för Python',
 wrap('Det här paketet tillhandahåller ett allsidigt oändlighetsvärde för Python. Objektet ”inf” kan sedan jämföras med andra Python-objekt eller användas i matematiska uttryck.')),
'python3-mido':('Python 3-modul för MIDI-meddelanden och portar',
 wrap('En Python 3-modul med praktiska meddelandeobjekt och fullständigt stöd för de 18 meddelanden som definieras av MIDI-standarden. Mido stöder MIDI-filer (läsa, skriva, skapa och spela upp) med fullständig åtkomst till alla meddelanden i filen, inklusive alla vanliga metameddelanden. Det implementerar MIDI över TCP/IP med sockelportar, vilket möjliggör trådlös MIDI mellan två datorer. Program för att spela upp MIDI-filer, lista portar och tillhandahålla och vidarebefordra portar över ett nätverk ingår också.')),
'python3-pyqt6.qtbluetooth':('Python-bindningar för Bluetooth-modulen i Qt 6',
 wrap('Qt Bluetooth API ger anslutningsmöjligheter mellan enheter med Bluetooth-stöd.')+P+wrap('Det här paketet innehåller QtBluetooth-modulen i PyQt6.')),
}
