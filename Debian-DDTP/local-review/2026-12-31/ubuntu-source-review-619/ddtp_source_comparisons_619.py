"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'metacam':('Extrahera EXIF-information från digitalkamerafiler',
 wrap('EXIF (Exchangeable Image File Format) är en standard för att lagra utbytesinformation i bildfiler, särskilt sådana med JPEG-komprimering. De flesta digitalkameror, inklusive mobiltelefoner, använder numera EXIF-formatet.')+P+
 wrap('Formatet ingår i DCF-standarden som skapades av JEIDA för att främja samverkan mellan bildutrustning. Utöver standardfälten i EXIF stöder MetaCam även tillverkarspecifika tillägg från Nikon, Olympus, Canon och Casio.')+P+
 wrap('Det här programmet är användbart vid forensiska undersökningar.')),
'mini-httpd':('Liten HTTP-server',
 wrap('mini-httpd implementerar alla grundläggande funktioner i en HTTPD, inklusive metoderna GET, HEAD och POST, vanliga MIME-typer, grundläggande autentisering, virtuella värdar, CGI, kataloglistning, omdirigering vid avslutande snedstreck, standardloggning och anpassade felsidor. Den kan också konfigureras för SSL och IPv6.')),
'mupen64plus-qt':('Anpassningsbar startare för Mupen64Plus',
 wrap('Mupen64Plus-Qt är en anpassningsbar startare för standardgränssnittet för konsolen i Mupen64Plus. Det stöder hämtning av spelinformation och omslagsbilder från thegamesdb.net.')),
'n2n':('Nätverksdemon för dator-till-dator-VPN',
 wrap('n2n är ett VPN-program med öppen källkod som använder en dator-till-dator-arkitektur för nätverksmedlemskap och routning.')),
'nco':('Kommandoradsoperatorer för analys av netCDF-filer',
 wrap('NCO är en samling program som kallas operatorer. Operatorerna är fristående kommandoradsprogram som kan köras i ett POSIX-skal. De tar emot en eller flera netCDF-filer, utför operationer (till exempel medelvärdesberäkning och urval av delområden) och skapar en netCDF-utdatafil. NCO utformades ursprungligen för att bearbeta och analysera klimatdata men fungerar med alla datamängder i netCDF-format.')),
'node-clipanion':('Typsäkert CLI-bibliotek utan körningsberoenden',
 wrap('Clipanion härleder typer för de alternativ du deklarerar, så att du slipper skriva dubbla typer och hålla dem synkroniserade.')+P+
 wrap('Kärnan är implementerad med en funktionell metod som låter de flesta paketeringsverktyg behålla enbart det du faktiskt använder.')+P+
 wrap('Clipanion stöder underkommandon, arrayer, räknare, körningskontexter, felhantering, proxyhantering av alternativ och mycket mer.')+P+
 wrap('Clipanion används för att driva Yarn, ett av de mer komplexa CLI-verktygen som JavaScript-gemenskapen använder dagligen.')),
'php-net-url2':('Klass för tolkning och hantering av URL:er',
 wrap('Tillhandahåller tolkning av URL:er till deras beståndsdelar (schema, värd, sökväg osv.), generering av URL:er och upplösning av relativa URL:er.')),
'php-parsedown':('Tolk för Markdown',
 wrap('Snabb och utbyggbar Markdown-tolk.')),
'procyon-decompiler':('Procyon Java-dekompilator',
 wrap('Procyon är en Java-dekompilator som hanterar språktillägg från Java 5 och senare som de flesta andra dekompilatorer inte hanterar. Det utmärker sig också på områden där andra brister. Procyon hanterar särskilt väl:')+'\n'+bullets([
 'Enum-deklarationer','Switch-satser för enum och strängar','Lokala klasser (både anonyma och namngivna)','Annotationer','Lambda-uttryck och metodreferenser i Java 8'],'*')),
'puppet-lint':('Kontrollera att Puppet-manifest följer stilguiden',
 wrap('Kontrollerar dina Puppet-manifest mot Puppet Labs stilguide och meddelar dig om eventuella avvikelser.')+P+
 wrap('Det här programmet kontrollerar avstånd, indrag, blanktecken, citering, villkor och klasser.')),
'python3-discord':('API-omslag för Discord skrivet i Python',
 wrap('Discord.py är ett modernt, lättanvänt och funktionsrikt API-omslag för Discord med stöd för asynkron programmering.')+P+
 wrap('Viktiga funktioner:')+'\n'+bullets(['Modernt Python-API med async och await','Korrekt hantering av hastighetsgränser','Optimerat för både hastighet och minnesanvändning'],'*')),
}
