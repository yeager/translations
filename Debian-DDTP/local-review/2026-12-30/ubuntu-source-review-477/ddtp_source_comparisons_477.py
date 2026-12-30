"""Contextual source comparisons using exact paragraph hints."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'libudunits2-dev': ('Utvecklingsfiler för paketet libunits för fysikaliska enheter',
  wrap('Paketet UDUNITS stöder enheter för fysikaliska storheter, exempelvis meter och sekunder. Det stöder konvertering mellan sträng- och binärrepresentationer av enheter, aritmetisk bearbetning av enheter och konvertering av numeriska värden mellan kompatibla enheter. Paketet är skrivet i C.')+
  P+wrap('Paketet tillhandahåller inkluderingsfiler och statiska bibliotek för utveckling.')),
 'libstartup-notification0-dev': ('Bibliotek för visuell återkoppling vid programstart (utvecklingshuvudfiler)',
  wrap('startup-notification är ett bibliotek som låter program ge användaren visuell återkoppling om att de håller på att starta. Detta görs vanligtvis med en upptagenmarkör. Biblioteket används för närvarande av GNOME-program men ingår i freedesktop.orgs samling skrivbordsoberoende bibliotek.')+
  P+wrap('Det här paketet innehåller utvecklingshuvudfilerna.')),
 'iscsiuio': ('Demon för avlastning av iSCSI till QLogic-enheter',
  wrap('Open-iSCSI-projektet är en högpresterande, transportoberoende implementation av iSCSI enligt RFC3720 för flera plattformar.')+
  P+wrap('Verktyget ska användas tillsammans med Linux-drivrutinen för QLogic NetXtreme II (kärnmodulerna heter ”bnx2” och ”bnx2x”), QLogic CNIC-drivrutinen och QLogic iSCSI-drivrutinen (kärnmodulen heter ”bnx2i”).')+
  P+wrap('Detta verktyg i användarrymden används tillsammans med följande QLogic-nätverksstyrenheter:')+N+
  '    bnx2:  BCM5706, BCM5708, BCM5709'+N+
  '    bnx2x: BCM57710, BCM57711, BCM57711E, BCM57712, BCM57712E,'+N+
  '           BCM57800, BCM57810, BCM57840'+
  P+wrap('Verktyget tillhandahåller ARP- och DHCP-funktionerna för iSCSI-avlastning. Kommunikationen med drivrutinen sker via Userspace I/O (kärnmodulen heter ”uio”).')+
  P+wrap('Paketet krävs för att avlasta iSCSI till dessa enheter.')),
 'tcl9.0': ('Tcl (Tool Command Language) v9.0 – skal',
  wrap('Tcl är ett kraftfullt, lättanvänt, plattformsoberoende tolkat skriptspråk som kan bäddas in i andra program. Paketet innehåller Tcl-skalet som behövs för att köra Tcl-skript. Den här versionen har stöd för trådar.')),
 'openarena-oacmp1': ('OpenArena Community Map Pack 1',
  wrap('OpenArena är ett innehållspaket med öppen källkod för Quake III-motorn som i praktiken skapar ett fritt fristående spel liknande Quake III Arena.')+
  P+wrap('Paketet innehåller ytterligare kartor (banor) som släpptes 2014 av OpenArena-gemenskapen.')),
 'nethack-x11': ('Äventyrsspel i fängelsehålor – X11-gränssnitt',
  wrap('NetHack är ett underbart fånigt men beroendeframkallande äventyrsspel i stil med Dungeons & Dragons. Du spelar en figur från en av många klasser, exempelvis trollkarl, spejare eller turist, och kämpar dig nedåt för att hämta Yendors amulett åt din gud (försök säga det namnet baklänges!). På vägen kan du stöta på en och annan kvantmekaniker, kanske kung Arthur eller, om du har riktigt tur, det glupska bugblatterodjuret från Traal.')+
  P+wrap('Du bör installera ett gränssnitt för NetHack om du vill spela. Alla innehåller originalversionen utan grafik och kan installeras samtidigt:')+N+bullets([
   'nethack-console: utan grafik, bara vanlig NetHack',
   'nethack-x11: ursprunglig grafisk version baserad på X11/Athena',
   'nethack-qt: Qt-versionen'])+
  P+wrap('Det här paketet tillhandahåller textversionen och den grafiska versionen av NetHack baserad på X11/Athena.')),
 'uim-qt6-immodule': ('Universal Input Method – inmatningsmodul för Qt 6.x',
  wrap('Uim är ett bibliotek med inmatningsmoduler som stöder olika skriftsystem och kan fungera som gränssnitt för flera inmatningsmetoder. Dessa omfattar Anthy, Canna, PRIME och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och M17n för många andra språk. De flesta funktionerna är implementerade i Scheme, vilket gör det enkelt och flexibelt.')+
  P+wrap('Paketet innehåller en inmatningsmodul som gör det möjligt att använda uim i Qt 6.x.')),
 'idutch': ('Nederländsk ordbok för Ispell',
  wrap('En nederländsk rättstavningsordbok för rättstavningsprogrammet Ispell.')+
  P+wrap('Den här ordboken från OpenTaal-projektet använder den officiella stavningen från 2005 och har godkänts officiellt av TaalUnie.')+
  P+wrap('För en enkel ordlista, se i stället paketet wdutch.')),
 'heimdall-flash-frontend': ('Verktyg för installation av fast programvara på Samsung Galaxy S – Qt-GUI',
  wrap('Heimdall är ett verktyg för att installera fast programvara (även kallad ROM) på Samsung Galaxy S-enheter via USB. Det använder samma protokoll som Odin, Samsungs interna uppdateringsverktyg för fast programvara, som endast finns för Windows.')+
  P+wrap('Paketet innehåller ett Qt-baserat gränssnitt för hantering av Galaxy-enheter.')),
 'soapysdr0.8-module-remote': ('Använd SoapySDR-enheter över nätverk (klientmodul)',
  wrap('Projektet SoapyRemote tillhandahåller en klientmodul och en server som gör det möjligt att från klienten lista och använda maskinvara som stöds av SoapySDR-moduler på servern som om modulerna vore lokala.')+
  P+wrap('Paketet innehåller klientmodulen.')),
}
_s,_l=REVIEW['libstartup-notification0-dev']
REVIEW['libstartup-notification0-dev']=(
 'Bibliotek för visuell återkoppling vid programstart (headerfiler)',
 wrap('startup-notification är ett bibliotek som låter program ge användaren visuell återkoppling om att de håller på att starta. Detta görs vanligtvis med en upptagenmarkör. Biblioteket används för närvarande av GNOME-program men ingår i freedesktop.orgs samling skrivbordsoberoende bibliotek.')+
 P+wrap('Det här paketet innehåller headerfilerna för utveckling.'))
