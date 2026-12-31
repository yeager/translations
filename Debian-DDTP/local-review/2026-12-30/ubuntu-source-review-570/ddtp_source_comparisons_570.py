"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-onnxruntime':('Plattformsoberoende ML-accelerator för inferens och träning (Python-bindningar)',
 wrap('ONNX Runtime är en prestandainriktad, komplett motor för utvärdering av modeller i Open Neural Network Exchange (ONNX), med en öppen och utbyggbar arkitektur för att fortlöpande hantera den senaste utvecklingen inom AI och djupinlärning. ONNX Runtime håller jämna steg med ONNX-standarden genom att fullständigt implementera alla ONNX-operatorer och stöder alla ONNX-versioner (1.2+) med både framåt- och bakåtkompatibilitet. Se sidan om ONNX-opset-kompatibilitet för detaljer.')+P+
 wrap('Det här paketet tillhandahåller Python-bindningarna för onnxruntime.')),
'python3-pyfzf':('Python-omslag för fzf (kommandoradsverktyg för ungefärlig sökning)',
 wrap('pyfzf är ett Python-omslag för fzf, ett allmänt kommandoradsverktyg för ungefärlig sökning.')),
'python3-throttler':('Enkel hastighetsbegränsning med asyncio-stöd för Python 3',
 wrap('Python-paket utan beroenden för enkel hastighetsbegränsning med stöd för asyncio.')),
'python3-yte':('Mallmotor för YAML med Python-uttryck',
 wrap('YTE är en mallmotor för YAML-format som använder YAML-strukturen i kombination med Python-uttryck för att dynamiskt bygga YAML-dokument.')+P+
 wrap('Grundidén med YTE är att förlita sig på YAML-strukturen för att möjliggöra villkor, loopar och andra godtyckliga Python-uttryck för att dynamiskt återge YAML-filer. Python-uttryck deklareras genom att ett ? placeras framför dem var som helst i YAML-filen. Varje sådant värde utvärderas automatiskt av YTE och ger vanlig YAML som resultat. Viktigt är att YTE-mallar fortfarande är giltiga YAML-filer (för YAML är ?-uttrycken bara strängar).')),
'ruby-websocket-driver':('Hanterare för WebSocket-protokollet med utbytbart I/O',
 wrap('Den här modulen tillhandahåller en fullständig implementation av WebSocket-protokollen som kan kopplas till valfritt TCP-bibliotek. Den syftar till att förenkla genom att skilja protokolldetaljerna från I/O-lagret, så att användarna bara behöver implementera kod för att strömma data in och ut utan att behöva känna till hur protokollet faktiskt fungerar.')+P+
 wrap('Se det som ett komplett WebSocket-system med utbytbart I/O.')),
'scid-data':('Datafiler för schackdatabasprogrammet scid',
 wrap('Shane’s Chess Information Database är ett schackdatabasprogram med grafiskt gränssnitt. Du kan bläddra i databaser med schackpartier, redigera dem och söka efter partier enligt olika kriterier. Scid använder ett eget kompakt och snabbt databasformat men kan konvertera till och från PGN. Det går också att spela live på internet och öva taktiska kunskaper.')+P+
 wrap('Det här paketet innehåller Scids datafiler.')),
'shorewall-init':('Initiering av Shorewall',
 wrap('Det här paketet tillhandahåller två relaterade funktioner:')+P+
 '    a)  Det gör det möjligt att stänga brandväggen innan\n        nätverksenheter aktiveras. Det förhindrar oönskade\n        anslutningar mellan det att nätverket aktiveras och\n        brandväggen startas.'+P+
 '    b)  Det integreras med NetworkManager och distributionens\n        ifup/ifdown-system för händelsestyrd start och avstängning.'+P+
 wrap('De två funktionerna kan aktiveras var för sig.')+P+
 wrap('När Shorewall-init installeras första gången gör det ingenting förrän du konfigurerar det.')),
'slapd-contrib':('Bidragna insticksprogram för OpenLDAP slapd',
 wrap('Det här paketet innehåller ett antal överlägg och insticksprogram för slapd som bidragits av OpenLDAP-gemenskapen. De distribueras som en del av OpenLDAP Software men stöds inte nödvändigtvis av OpenLDAP-projektet.')),
'terminus':('Nedfällbar eller fönsterbaserad terminal för X11 och Wayland',
 wrap('En terminal av nyare generation (efter Guake) för X11 och Wayland med ett nedfällbart läge som liknar Quake-konsolen och aktiveras med en snabbtangent. Andra funktioner är en tillbakarullningsbuffert, flera flikar, delad skärm både horisontellt och vertikalt samt de vanliga kompatibilitetsfunktionerna.')),
'vdr-plugin-xineliboutput':('VDR-insticksprogram för Xine-baserade sofdevice-gränssnitt',
 wrap('Det här VDR-insticksprogrammet tillhandahåller en ström med ljud, video och styrdata som flera lokala och fjärranslutna gränssnitt baserade på libxine kan använda.')),
'wdutch':('Lista över nederländska ord',
 wrap('Det här paketet innehåller en alfabetisk lista över nederländska ord.')+P+
 wrap('Ordlistan från OpenTaal-projektet använder den officiella stavningen från 2005 och har godkänts officiellt av TaalUnie.')+P+
 wrap('Se paketet idutch för samma ordlista i ett format som passar stavningskontrollen Ispell.')),
'xiphos-data':('Datafiler för bibelstudieprogrammet Xiphos',
 wrap('Xiphos är ett bibelstudieprogram för GNOME-skrivbordet, baserat på The SWORD Project från CrossWire Bible Society, ett ramverk för att utveckla verktyg för bibelstudier och tillhörande texter som kommentarer och ordböcker.')+P+
 wrap('Det här paketet innehåller de datafiler som behövs för att använda Xiphos.')),
}
