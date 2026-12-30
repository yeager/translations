"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'slurmdbd':('Säkert gränssnitt till Slurm-databas för hela organisationen',
 wrap('Slurm Workload Manager är ett resurshanterings- och jobbschemaläggningssystem för kluster med öppen källkod som strävar efter att vara enkelt, skalbart, portabelt, feltolerant och oberoende av sammankopplingsteknik.')+'\n'+
 wrap('Det här paketet innehåller SlurmDBD (Slurm DataBase Daemon), som kan användas för att säkert hantera redovisningsdata för flera Slurm-kluster centralt, samt sacctmgr, ett kommando för att hantera användarkonton i SlurmDBD.')),
'super':('Kör kommandon med root som setuid-identitet',
 wrap('Super låter angivna användare köra skript eller andra kommandon som om de vore root. Det kan också ställa in användar- och/eller grupp-ID per kommando innan kommandot körs. Det är avsett som ett säkert alternativ till att göra skript setuid root.')),
'tigervnc-xorg-extension':('X-serverutökning för Virtual Network Computing',
 wrap('VNC står för Virtual Network Computing. Det är i huvudsak ett system för fjärrvisning som låter dig se en datormiljös ”skrivbord” inte bara på den dator där den körs utan var som helst på internet och från en mängd olika datorarkitekturer. För detta ändamål implementerar det en klient/server-modell.')+P+
 wrap('Det här paketet innehåller en anslutningskomponent för X-servern så att VNC-klienter kan ansluta direkt till ditt lokala X-skrivbord.')),
'apprise':('Pushaviseringar som fungerar med nästan alla plattformar',
 wrap('Låter dig skicka aviseringar till fler än 70 aviseringstjänster. Särskilt stöd finns för Apprise API, AWS SES, Telegram, Discord, Slack, Amazon SNS, Gotify, Google Chat, Faast, IFTTT, Matrix, Microsoft Teams med flera.')+P+
 wrap('Det finns en liten inbyggd konfigurationshanterare som valfritt kan nås via webbläsaren och låter dig skapa och spara så många konfigurationer du vill. Varje konfiguration skiljs från de andra genom en unik {KEY} som du bestämmer.')),
'aspell-sl':('Slovensk ordbok för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för slovenska i GNU Aspells stavningskontroll.')),
'bitshuffle':('Filter för bättre komprimering av typade binärdata',
 wrap('Bitshuffle är en algoritm som ordnar om typade binärdata för bättre komprimering, samt ett Python/C-paket som implementerar algoritmen inom NumPy-ramverket.')+P+
 wrap('Biblioteket kan användas tillsammans med HDF5 för att komprimera och dekomprimera datamängder och är integrerat via ramverket för dynamiskt laddade filter. Bitshuffle är HDF5-filter nummer 32008.')+P+
 wrap('Algoritmiskt ligger Bitshuffle nära HDF5:s Shuffle-filter, men arbetar på bitnivå i stället för bytenivå. Genom att ordna en typad dataarray som en matris med elementen som rader och bitarna i elementen som kolumner ”transponerar” Bitshuffle matrisen så att alla minst signifikanta bitar hamnar på en rad och så vidare. Transponeringen görs inom datablock på ungefär 8 kB.')+P+
 wrap('Detta komprimerar inte data i sig, utan ordnar bara om dem för effektivare komprimering. För själva komprimeringen behövs ett komprimeringsbibliotek. Bitshuffle har utformats för att passa väl med Marc Lehmanns LZF och med LZ4. Eftersom Bitshuffle ändrar data på bitnivå är det osannolikt att avancerade entropireducerande komprimeringsbibliotek som GZIP och BZIP ger märkbart bättre komprimering än enklare och snabbare algoritmer som eliminerar duplicerade strängar, såsom LZF och LZ4. Bitshuffle innehåller därför rutiner och HDF5-filteralternativ för att tillämpa LZ4-komprimering på varje block efter omordningen.')+P+
 wrap('Bitshuffle-algoritmen förlitar sig på att närliggande element i en datamängd är starkt korrelerade för att förbättra komprimeringen. Korrelationer som sträcker sig över minst 24 element i datamängden kan utnyttjas för bättre komprimering.')),
'calamares-settings-debian':('Debian-tema och inställningar för installationsprogrammet Calamares',
 wrap('Calamares är ett generellt installationsramverk för Linux-distributioner. Som standard innehåller det en uppsättning standardtexter och bilder. Det här paketet tillhandahåller de senaste Debian-bilderna samt skript som stöder EFI-installationer.')+P+
 wrap('Det fungerar också som exempel på hur derivat kan skapa egna calamares-settings-paket.')),
'cgpt':('Verktyg för att ändra GPT med stöd för Chromium OS-tillägg',
 wrap('Cgpt är ett verktyg för att ändra GUID Partition Table från kommandoraden. Det stöder också Chromium OS-tillägg som gör det möjligt att ändra prioriteten för kärnpartitioner.')),
}
