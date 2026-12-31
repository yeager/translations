from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'httping':('Ping-liknande program för HTTP-förfrågningar',
 wrap('httping fungerar som ping för HTTP. Det skickar förfrågningar till ett värdnamn eller en fjärr-URL och visar hur lång tid det tar att ansluta, skicka en HTTP-förfrågan och hämta svaret (endast huvudet).')+P+wrap('Det stöder SSL och flera olika sätt att användas på.')),
'inorwegian':('Norsk ordbok för ispell',
 wrap('Det här paketet tillhandahåller den norska ordboken för att kontrollera och rätta stavning i norska texter med ispell.')),
'irssi-plugin-otr':('Insticksmodul för Off-The-Record-meddelanden i Irssi',
 wrap('Den här insticksmodulen lägger till stöd för Off-The-Record-meddelanden (OTR) i IRC-klienten Irssi. Den är främst utformad för gatewayen BitlBee IRC2IM men fungerar i alla frågefönster, förutsatt att din samtalspartners IRC-klient stöder OTR.')+P+wrap('OTR låter dig ha privata snabbmeddelandesamtal genom att erbjuda:')+'\n'+bullets([
 'Kryptering – ingen annan kan läsa dina snabbmeddelanden.',
 'Autentisering – du kan vara säker på att den du talar med är den du tror.',
 'Förnekbarhet – meddelandena du skickar har _inte_ digitala signaturer som en tredje part kan kontrollera. Vem som helst kan förfalska meddelanden efter ett samtal så att de ser ut att komma från dig. _Under_ ett samtal kan parterna däremot vara säkra på att meddelandena de ser är äkta och oförändrade.',
 'Framåtsekretess – om du förlorar kontrollen över dina privata nycklar röjs inga tidigare samtal.'],'*')),
'lbreakouthd-data':('Spel med boll och racket – datafiler',
 wrap('LBreakoutHD är en nyversion av LBreakout2, ett spel som liknar Breakout och xboing. Spelaren styr ett racket längst ned på skärmen och använder det för att studsa en eller flera bollar som förstör tegelstenar. Med racketen kan man också fånga olika extrafunktioner med positiva eller negativa effekter.')+P+wrap('Det här paketet innehåller datafilerna för LBreakoutHD.')),
'libauthen-radius-perl':('Modul för att autentisera användare med RADIUS',
 wrap('Authen::Radius är en Perl-modul som stöder autentisering av inloggningsuppgifter mot en RADIUS-databas. Den tillåter också hämtning och ändring av en användares inställningar. Attributpar med namn och värde översätts automatiskt av den inlästa ordboken.')),
'libgsecuredelete0':('Omslagsbibliotek för secure-delete-verktygen',
 wrap('GSecureDelete är ett GObject-omslagsbibliotek för verktygen secure-delete (srm, sfill, sswap och smem). Det syftar till att göra verktygen enklare att använda från program genom att tillhandahålla ett enkelt men fullständigt API för att anropa dem.')),
'libid3-tools':('ID3 Tag Library: verktyg',
 wrap('Det här paketet innehåller några verktyg som hör till id3lib, programbiblioteket för att hantera ID3v1- och ID3v2-taggar. Verktygen är: id3cp, id3tag, id3convert, id3info.')),
'libjs-jquery-throttle-debounce':('Bibliotek med omslag för att begränsa funktionsanrop',
 wrap('jQuery throttle / debounce låter dig begränsa anropsfrekvensen för dina funktioner på flera användbara sätt:')+P+bullets([
 'Om du skickar ”delay” och ”callback” till ”$.throttle” returneras en ny funktion som körs högst en gång per ”delay” millisekunder.',
 'Om du skickar ”delay” och ”callback” till ”$.debounce” returneras en ny funktion som bara körs en gång och slår samman flera på varandra följande anrop till en enda körning i början eller slutet.'],'*')+P+wrap('jQuery behövs egentligen inte för biblioteket eftersom inget internt använder några jQuery-metoder eller egenskaper. jQuery används bara som namnrymd för dessa metoder.')+P+wrap('Det här paketet installerar körningsbiblioteket.')),
'libjson-java':('Bibliotek för att omvandla Java-objekt och XML till JSON och tillbaka',
 wrap('JSON-lib är ett Java-bibliotek för att omvandla beans, avbildningar, samlingar, Java-arrayer och XML till JSON och tillbaka till beans och DynaBeans.')+P+wrap('JSON (JavaScript Object Notation) är ett lättviktigt format för datautbyte. Det är lätt för människor att läsa och skriva och lätt för maskiner att tolka och generera. Det bygger på en delmängd av programmeringsspråket JavaScript, standarden ECMA-262 tredje utgåvan från december 1999. JSON är ett textformat som är helt språkoberoende men använder konventioner som är bekanta för programmerare i C-familjens språk, däribland C, C++, C#, Java, JavaScript, Perl, Python och många andra. Dessa egenskaper gör JSON till ett idealiskt språk för datautbyte.')),
'libnet-ntp-perl':('Perlmodul för att fråga NTP-servrar',
 wrap('Net::NTP är en liten Perl-modul för att fråga en NTP- (Network Time Protocol) tidsserver om aktuell tid. Den exporterar en enda metod (get_ntp_response) och returnerar en associativ array baserad på RFC1305 och RFC2030. Svaret från servern görs mer lättläst så att informationen kan bearbetas vidare. Tidsstämplar anges till exempel i epoktid, så man kan använda funktionen localtime för att få en ännu mer lättläst representation av tidsstämpeln.')),
'libnginx-mod-http-auth-spnego':('SPNEGO-autentiseringsmodul för Nginx',
 wrap('Den här modulen aktiverar autentisering med Simple and Protected GSSAPI Negotiation Mechanism (SPNEGO, RFC4559).')+P+wrap('För närvarande stöds bara Kerberos, inklusive obegränsad och begränsad delegering (S4U2Proxy).')),
'libpar-dist-perl':('Perlmodul för att skapa och hantera PAR-distributioner',
 wrap('Modulen PAR::Dist skapar och hanterar PAR-distributioner. Dessa är arkitekturspecifika .par-filer som innehåller allt under blib/ i en CPAN-distribution efter make- eller Build-steget, en META.yml som beskriver originaldistributionens metadata och en MANIFEST som listar alla filer i den. Digitalt signerade PAR-distributioner innehåller även en SIGNATURE-fil.')),
}
