"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'unicode':('Visa egenskaper för Unicode-tecken',
 wrap('unicode är ett enkelt kommandoradsverktyg som visar egenskaper för ett angivet Unicode-tecken eller söker i Unicode-databasen efter ett angivet namn.')),
'xfce4-eyes-plugin':('Ögon som följer muspekaren för Xfce4-panelen',
 wrap('Det här insticksprogrammet lägger till ögon i Xfce-panelen som följer markören, likt programmet xeyes.')+P+wrap('Det finns flera olika teman att välja bland, så att du kan ha något ganska normalt som tittar på dig eller ett bisarrt monster som stirrar på muspekaren.')),
'xmahjongg':('Patience med brickor',
 wrap('Xmahjongg är en enkel implementation av det populära patiencespelet Mah Jongg. Målet är att ta bort alla 144 brickor från spelområdet genom att matcha dem två åt gången. Xmahjongg är den klassiska versionen med små systemkrav och tillräckligt med estetiska funktioner och spelfunktioner för att ge timtal av nöje.')),
'aspell-sk':('Slovakisk ordbok för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för slovakiska i GNU Aspells stavningskontroll.')+P+wrap('Det här paketet byggs från den slovakiska ordboken för hunspell.')),
'avra':('Assemblerare för Atmels AVR-mikrokontroller',
 wrap('Avra är en assemblerare för Atmels familj av 8-bitars AVR-RISC-mikrokontroller. Den är till största delen kompatibel med Atmels egen assemblerare men lägger till nya funktioner som bättre makrostöd och ytterligare preprocessordirektiv.')),
'binutils-powerpc64le-linux-gnu':('GNU-verktyg för binärfiler för målet powerpc64le-linux-gnu',
 wrap('Det här paketet tillhandahåller GNU:s assemblerare, länkare och verktyg för binärfiler för målet powerpc64le-linux-gnu.')+P+wrap('Du behöver bara det här paketet om du planerar att korskompilera program för powerpc64le-linux-gnu och powerpc64le-linux-gnu inte är din nativa plattform.')),
'binutils-riscv64-unknown-elf':('GNU:s assemblerare, länkare och binärverktyg för Risc-V',
 wrap('Binutils för körning direkt på maskinvaran på inbäddade Risc-V-kretsar, både 32- och 64-bitarsversioner. Programmen i det här paketet används för att bearbeta binär- och objektfiler som kan ha skapats för Risc-V-arkitekturen.')),
'budgie-desktop-view':('Skrivbordsikoner för Budgie Desktop',
 wrap('Budgie Desktop är en GTK+-baserad skrivbordsmiljö som fokuserar på enkelhet och elegans. Den tillhandahåller ett gränssnitt med en traditionell skrivbordsmodell som använder ett anpassningsbart panelbaserat menysystem. Budgie Desktop är skriven från grunden med hjälp av många GNOME-baserade undersystem som GNOME-Session och Mutter.')+P+
 wrap('Budgie Desktop View tillhandahåller:')+'\n'+
 wrap('Alternativ för att aktivera och komma åt ”särskilda” kataloger som hemkatalogen och papperskorgen.')+'\n'+
 wrap('Visning av aktiva enhets- och volymmonteringar (inklusive monterbara flyttbara medier).')+'\n'+
 wrap('En ordnad lista över skrivbordskatalogens innehåll med kataloger före filer och med en sortering som tar hänsyn till språk och region.')+'\n'+
 wrap('Storlek på ikoner som kan ändras oberoende av filhanteraren.')+'\n'+
 wrap('Högerklicksmenyer på bakgrunden för snabb åtkomst till Budgie Desktop- och systeminställningar, samt alternativ för att öppna en fil i standardprogrammet eller via terminalen.')+P+
 wrap('Budgie Desktop View är utformad för Budgie Desktop')),
}
