"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={}
for name,font in [('dyuthi','Dyuthi'),('keraleeyam','Keraleeyam'),('suruma','Suruma'),('uroob','Uroob')]:
 REVIEW['fonts-smc-'+name]=(font+', typsnitt för malayalam',
  wrap('Det här paketet tillhandahåller typsnittet '+font+' för malayalamskrift, som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.'))
REVIEW.update({
'kalk':('Kraftfull plattformsoberoende kalkylator baserad på ramverket Kirigami',
 wrap('Kalk är en kalkylator med konvergerande gränssnitt byggd med ramverket Kirigami. Även om den främst är avsedd för mobila plattformar kan den också användas på skrivbordet.')+P+
 wrap('Kalk började som en förgrening av Liris kalkylator men har utvecklats kraftigt och delar inte längre samma kodbas med den.')),
'libapache2-mod-auth-mellon':('SAML 2.0-autentiseringsmodul för Apache',
 wrap('mod-auth-mellon är en Apache-modul som gör det möjligt att autentisera en webbplats användare mot en identitetsleverantör (IdP) med stöd för SAML 2.0. Den kan bevilja åtkomst till sökvägar och tillhandahålla attribut till andra moduler och program.')),
'libconfig-auto-perl':('Automatisk tolk för konfigurationsfiler',
 wrap('Config::Auto låter utvecklare tolka konfigurationsfiler utan att behöva ange filformatet, även om det går att ange det.')+P+
 wrap('Det söker till och med efter konfigurationsfilen på vanliga platser (arbetskatalogen, hemkatalogen och /etc) och provar några vanliga namn om sökvägen inte anges i anropet.')+P+
 wrap('Det avgör sedan filens format, tolkar den och returnerar en datastruktur som innehåller konfigurationsdata. Strukturens format beror på filens format.')+P+
 wrap('För närvarande känner libconfig-auto-perl till konfigurationsfiler med kolon-, blankstegs- och likhetsteckenseparerade värden samt filer i XML-, Perl-, Windows INI-, BIND9- och irssi-format, men filer i BIND9- eller irssi-format kan inte tolkas.')),
'libconfig-model-perl':('Modul för att beskriva och redigera konfigurationsdata',
 wrap('Config::Model är ett Perl-ramverk som gör det möjligt för projektutvecklare att tillhandahålla ett interaktivt konfigurationssystem för sin programvara. Det stöder olika användargränssnitt, grafiska, curses-baserade eller i en vanlig terminal. Det hanterar konfigurationsfiler semantiskt snarare än syntaktiskt, vilket innebär att utvecklare kan ange datastrukturen och dess begränsningar tillsammans med en mekanism för att läsa och skriva filerna.')+P+
 wrap('Med informationen om struktur och begränsningar genererar Config::Model interaktiva konfigurationsredigerare som innehåller hjälp och datavalidering. Det är lika enkelt att använda grafiska gränssnitt (via Tk) som curses- och ReadLine-baserade terminalgränssnitt.')+P+
 wrap('Config::Model tillhandahåller också en funktion för att hjälpa till att uppgradera konfigurationsdata som kan utlösas vid paketuppgraderingar.')+P+
 wrap('Config::Model tillhandahåller konfigurationsmodell och redigerare för:')+'\n'+bullets(['popularity-contest','fstab (/etc/fstab)'])+P+
 wrap('Andra konfigurationsredigerare finns i andra libconfig-model-*-perl-paket.')+P+
 wrap('Beroende på vilka föreslagna eller rekommenderade moduler som installerats tillhandahåller Config::Model flera användargränssnitt:')+'\n'+
 bullets(['Skalliknande gränssnitt (med någon av lib-term-readline-*-perl)','Virtuellt filsystem där varje konfigurationsparameter motsvarar en fil (med paketen libfilesys-fuse3-perl och fuse)','Grafiskt användargränssnitt (med libconfig-model-tkui-perl)'])),
'libdx4t64':('OpenDX (IBM Visualization Data Explorer), delade bibliotek',
 wrap('Data Explorer är ett system av verktyg och användargränssnitt för att visualisera data. I allmänna termer kan visualiseringen av data betraktas som en process i tre steg:')+'\n'+
 '    1. Beskriva och importera data\n    2. Bearbeta data genom ett visualiseringsprogram\n    3. Presentera den resulterande bilden.\n'+
 wrap('Det här paketet innehåller de delade biblioteken. Program som använder rutiner från OpenDX-klasserna beror vanligtvis på det.')),
'libheaptrack':('Profilerare för heapminne i Linux',
 wrap('Profilerare för användning av heapminne. Det använder LD_PRELOAD för att spåra alla anrop till de grundläggande funktionerna för minnesallokering och loggar dem. Även bakåtspårningar hämtas och loggas. Det kan dessutom skapa ett histogram över allokeringsstorlekar för olika antal anrop. Heaptrack mäter följande:')+P+
 bullets(['Förbrukning av heapminne (som Massif).','Antal anrop till allokeringsfunktioner (som callgrind).','Totalt allokerat minne, utan att räkna av frigjort minne.','Läckt minne (som memcheck).'],'*')+P+
 wrap('Heaptrack utmärker sig genom att kunna ansluta till körande processer, förbruka betydligt mindre minne än Valgrind och påverka ett programs interaktivitet mindre. Heaptrack är användbart för att felsöka minnesläckor och kraftigt ökande minnesanvändning.')+P+
 wrap('Paketet innehåller de delade biblioteken.')),
'libhtml-mason-psgihandler-perl':('PSGI-hanterare för HTML::Mason',
 wrap('HTML::Mason::PSGIHandler är en PSGI-hanterare för HTML::Mason. Den bygger på HTML::Mason::CGIHandler och gör det möjligt att bearbeta Mason-mallar på alla webbservrar som stöder PSGI.')),
'libio-async-perl':('Moduler för asynkron händelsestyrd programmering',
 wrap('Samlingen moduler IO::Async gör det möjligt att skriva program som utför asynkrona in- och utmatningsoperationer med filhandtag.')+P+
 wrap('Ett typiskt program som använder dem består av en enda underklass till IO::Async::Loop som fungerar som behållare för andra objekt som utför det faktiska in- och utmatningsarbete som programmet behöver. Förutom in- och utmatningshandtag stöder loopen även timers och signalhanterare och innehåller mer funktionalitet på högre nivå som bygger på dessa grundläggande delar.')),
})
