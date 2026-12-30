"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'elpa-tablist':('Tablist lägger till markeringar och filter till tabulated-list-mode',
 wrap('Det ger också på sätt och vis tabellerade listbuffertar ett utseende som i dired.')+P+
 wrap('Det kan användas genom att härleda från tablist-mode och vissa funktioner genom att använda tablist-minor-mode i en tabulated-list-mode-buffert.')),
'expat':('C-bibliotek för XML-tolkning, exempelprogram',
 wrap('Det här paketet innehåller xmlwf, ett exempelprogram för expat, C-biblioteket för att tolka XML. Argumenten till xmlwf är en eller flera filer vars XML-välformning ska kontrolleras.')),
'fangfrisch':('Uppdatera och verifiera inofficiella Clam Anti-Virus-signaturer',
 wrap('Det här är ett systerprogram till Clam Anti-Virus-verktyget freshclam. Det låter dig hämta virusdefinitionsfiler som inte ingår i officiella ClamAV, exempelvis från Sanesecurity, URLhaus och andra. Fangfrisch har utformats med säkerhet i åtanke och ska endast köras av en användare utan särskilda rättigheter.')),
'fastnetmon':('Snabb DDoS-analysator med stöd för sFlow, NetFlow och spegling',
 wrap('FastNetMon är en mycket högpresterande detektor för distribuerade överbelastningsangrepp (DDoS) som bygger på flera motorer för paketinsamling, NetFlow, IPFIX och sFlow.')+P+
 wrap('Den kan upptäcka värdar i dina nätverk som skickar eller tar emot stora mängder paket, byte eller flöden per sekund. Den kan anropa ett externt skript för att meddela dig, stänga av en server eller dirigera klientens trafik till ett svart hål.')+P+
 wrap('För att aktivera sFlow anger du IP-adressen till servern som kör FastNetMon och porten (konfigurerbar) 6343. För att aktivera NetFlow anger du IP-adressen till servern som kör FastNetMon och porten (konfigurerbar) 2055.')+P+
 wrap('Det här paketet innehåller community-utgåvan.')),
'foomuuri':('Tvåvägsbrandvägg med flera zoner för nftables',
 wrap('Foomuuri är en brandväggsgenerator för nftables som bygger på begreppet zoner. Den passar alla system från persondatorer till företagsbrandväggar och stöder avancerade funktioner som ett rikt regelspråk, uppdelning av IPv4- och IPv6-regler, dynamiska DNS-uppslagningar, ett D-Bus-API och firewalld-emulering för NetworkManagers zonstöd.')),
'gpredict-doc':('Satellitspårningsprogram, dokumentation',
 wrap('Gpredict är ett program för satellitspårning och banprognoser i realtid för Linux-skrivbordet. Det använder propagationsalgoritmerna SGP4/SDP4 tillsammans med NORAD:s tvåradselement (TLE).')+P+
 wrap('Några av Gpredicts kärnfunktioner är:')+P+
 bullets(['Spårning av ett stort antal satelliter, endast begränsat av datorns fysiska minne och processorkraft','Visa spårningsdata i listor, kartor, polärdiagram och valfri kombination av dessa','Ha många moduler öppna samtidigt, antingen på flikar eller i egna fönster. Modulerna kan också köras i helskärmsläge','Använd flera markstationer','Förutsäg kommande passager','Gpredict kan köras i realtid, simulerad realtid (framåt och bakåt) och med manuell tidsstyrning','Detaljerad information i både realtids- och icke-realtidsläge','Doppleravstämning av radioapparater via Hamlib rigctld','Styrning av antennrotorer via Hamlib rotctld'],'*')+P+
 wrap('Det här paketet innehåller dokumentationen och andra arkitekturoberoende filer.')),
'gtklock':('GTK-baserad skärmlåsare för Wayland',
 wrap('gtklock är en enkel men effektiv skärmlåsare för wlroots-baserade program, ett alternativ till swaylock. Det har omfattande konfigurationsmöjligheter och kan anpassas med GTK-teman.')),
'kooha':('Spela in din skärm med ett elegant gränssnitt',
 wrap('Kooha kan spela in skärmen. Det har följande funktioner:')+'\n'+
 bullets(['Inspelning av ljud från mikrofonen, datorn eller båda','Stöd för formaten WebM, MP4, GIF och Matroska','Inspelning av ett visst område eller en bildskärm','Experimentell maskinvaruaccelererad kodning'])),
}
