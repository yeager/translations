from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'tkcon':('Utökad interaktiv konsol för utveckling i Tcl',
 wrap('TkCon är ett Tcl-skal och en konsol som passar utmärkt för att experimentera interaktivt med Tcl- och Tk-program.')+P+wrap('Funktioner:')+'\n'+bullets([
 'Kommandohistorik','Utökning av sökvägar (Unix-stil), procedur- och variabelnamn','Flera konsoler med eget tillstånd (via flera tolkar)','Fångar stdout och stderr i konsolfönstret (puts åsidosätts)','Klicka på ett felresultat för att visa stackspåret','Automatisk teckenmatchning (som i emacs)','Automatisk markering av procedurer','Kommunikation mellan konsoler och andra Tk-tolkar (även sådana som inte är Tcl-tolkar)'],'-')),
'tldr-py':('Python-klient för tldr, förenklade gemenskapsdrivna manualsidor',
 wrap('Ytterligare en Python-klient för tldr. tldr är en samling förenklade, gemenskapsdrivna manualsidor. I stället för de långa manualsidorna ger tldr flera enkla men kraftfulla exempel.')+P+wrap('tldr är en förenklad version av manualsidan. Ibland bör du läsa manualsidorna i lugn och ro.')),
'trustedqsl':('Signering av QSL-loggar för Logbook of the World (LoTW)',
 wrap('Bibliotek och verktyg med öppen källkod för att använda digitala signaturer för QSL-information inom amatörradio.')+P+wrap('En QSL är en bekräftelse på kontakt mellan två amatörradiostationer. ARRL:s Logbook of the World är en databas som samlar uppgifter om kontakter mellan amatörstationer (QSOn). Det här paketet tillhandahåller programmet tqsl för att underhålla dina digitala certifikat för LoTW samt signera och ladda upp QSO-loggfiler.')),
'wgerman-medical':('Tysk medicinsk ordlista för /usr/share/dict',
 wrap('Det här paketet tillhandahåller filen /usr/share/dict/german-medical med en lista över tyska medicinska ord. Listan kan användas av stavningskontroller och av program som look(1).')),
'xattr':('Verktyg för att hantera utökade filsystemsattribut',
 wrap('Verktyget xattr låter dig hantera de utökade filsystemsattribut som finns i vissa operativsystem, däribland GNU/Linux.')+P+wrap('Det här paketet innehåller kommandoradsverktyget xattr.')),
'xchm':('Visare för Compiled HTML Help-filer (CHM) för X',
 wrap('xCHM är en visare för Compiled HTML Help-filer (CHM). Den kan visa innehållsträdet om ett sådant finns, skriva ut aktuell sida och hantera historiken som vanligt. Du kan ändra typsnitt och söka efter text på alla sidor i filen eller i sidornas titlar.')+P+wrap('xCHM stöder inte JavaScript i böckerna.')),
'xfce4-dev-tools':('Skript som underlättar bygge av Xfce från git',
 wrap('xfce4-dev-tools ger ett enkelt sätt att hantera installation och underhåll av projekts byggmiljö. Det behövs för att bygga Xfce-program från git.')),
'arptables':('Administration av ARP-tabeller',
 wrap('Arptables används för att ställa in, underhålla och inspektera tabellerna med ARP-regler i Linux-kärnan. Det liknar iptables men arbetar på ARP-lagret i stället för IP-lagret.')),
'bgpq4':('Automatisk generering av BGP-filter från IRR-routningsdata',
 wrap('bgpq4 underlättar underhåll av BGP-filter genom att automatiskt generera prefixlistor, (utökade) åtkomstlistor, policytermer och AS-sökvägslistor från IRR-routningsdata. Det stöder IPv6-prefix- och åtkomstlistor, aggregering av genererade filter samt utdata som är kompatibla med Cisco, Juniper, Mikrotik, Nokia, OpenBGPD och BIRD.')+P+wrap('Det är en avknoppning av bgpq3. Som standard använder det en IRR-server från NTT.')),
'calindori':('Kalender för Plasma Mobile',
 wrap('Calindori är ett kalenderprogram som är lätt att använda med pekskärm. Det har utformats för mobila enheter men kan också köras i skrivbordsmiljöer.')),
'dares':('Rädda filer från skadade CD- och DVD-skivor (ncurses-gränssnitt)',
 wrap('Dares söker efter filer i en CD/DVD-avbild eller på en CD/DVD. Det fungerar även när filsystemet (ISO-9660 eller UDF) på skivan är skadat och inte längre kan monteras.')),
'elpa-ghub':('Minimal klient för GitHubs API',
 wrap('En minimal klient för GitHubs API.')+P+wrap('Biblioteket tillhandahåller bara HTTP-metoderna. I stället för att omsluta varje resurs rekommenderas https://developer.github.com/v3. Eftersom dokumentationssträngar saknas rekommenderas också att snabbt titta på källkoden, som är ganska enkel.')),
}
