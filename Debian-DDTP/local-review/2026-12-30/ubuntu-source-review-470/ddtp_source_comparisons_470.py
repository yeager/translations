"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'wxpython-tools': ('Verktyg från wxPython-distributionen',
  wrap('wxWidgets, tidigare känt som wxWindows, är ett klassbibliotek för C++ som tillhandahåller grafiska gränssnittskomponenter och andra funktioner på flera populära plattformar, och även några impopulära.')+
  P+wrap('Paketet tillhandahåller stödverktyg och gemensamma filer för wxPython.')),
 '7zip-standalone': ('Filarkiverare med hög komprimeringsgrad (fristående 7-Zip)',
  wrap('7-Zip är en filarkiverare med hög komprimeringsgrad.')+
  P+wrap('”7zip-standalone” tillhandahåller:')+N+bullets([
   '/usr/bin/7zz: fristående körbar fil med alla funktioner utom insticksmoduler. Det innebär att 7zz inte fungerar med unRAR-modulen från paketet 7zip-rar. Använd paketet 7zip för unRAR-modulen.'],'*')+
  P+wrap('Obs! Om du vill skapa ett SFX-arkiv behöver du också paketet 7zip för SFX-stubmodulen.')),
 'libauthen-oath-perl': ('Perl-modul för engångslösenord enligt OATH',
  wrap('Authen::OATH implementerar algoritmerna HOTP och TOTP för engångslösenord enligt OATH (http://www.openauthentication.org).')+
  P+wrap('Alla nödvändiga parametrar har standardvärden som kan åsidosättas. Både totp() och htop() har klarat alla testvektorer som definieras i RFC-dokumenten för TOTP och HOTP.')+
  P+wrap('totp() och hotp() returnerar som standard 6 siffror och använder SHA. Därför räcker det att ange den hemliga nyckeln för att få ett giltigt OTP.')),
 'vdr-plugin-vnsiserver': ('VDR-insticksmodul för PVR-bakändar åt Kodi',
  wrap('vdr-plugin-vnsiserver tillhandahåller PVR-bakändar för Kodi-klienter som använder tillägget kodi-pvr-vdr-vnsi. Via VNSI (VDR-Network-Streaming-Interface) ansluter Kodi till insticksmodulen och får tillgång till olika VDR-funktioner som timers, kanaler, direktströmning av TV och inspelningar.')),
 'appmenu-registrar': ('Appmenu-registrator för DBusMenu',
  wrap('Paketet tillhandahåller en fristående Appmenu-registrator som låter andra program komma åt programmenyträdet för ett aktivt fönster.')+
  P+wrap('En sådan registrator är särskilt användbar för exempelvis:')+P+bullets([
   'Implementering av globala menyer där programmens menyer visas i skrivbordsmiljöns övre panelrad',
   'Att lägga till en webbläsare för programmenyer eller en sökmotor i HUD:er'],'*')+
  P+wrap('Registratorn använder protokollet som ursprungligen publicerades med skrivbordsmiljön Unity7. Den stöder alla funktioner i den implementationen.')+
  P+wrap('Funktionen för att dölja menyer i appmenu-gtk-module kräver att registratorn finns.')+
  P+wrap('Paketet är ett delprojekt i vala-panel-appmenu.')),
 'libconfig-file-perl': ('Enkel modul för tolkning av konfigurationsfiler',
  wrap('Config::File tolkar enkla konfigurationsfiler och lagrar värdena i en anonym hashreferens. Syntaxen för konfigurationsfilen är ganska enkel:')+
  P+'  # Detta är en kommentar'+N+'  VALUE_ONE = foo'+N+'  VALUE_TWO = $VALUE_ONE/bar'+N+
  '  VALUE_THREE = Värdet innehåller en \\# (hash). # Detta är en kommentar.'+N+
  '  COMPOSED_VALUE[one] = Den första delen av ett sammansatt värde'+N+
  '  COMPOSED_VALUE[two] = Den andra delen av ett sammansatt värde'),
 'libsys-statistics-linux-perl': ('Perl-modul för att samla systemstatistik',
  wrap('Sys::Statistics::Linux är en Perl-modul som tillhandahåller ett enkelt gränssnitt för att hämta information om ett Linux-system som körs, bland annat aktuell processorbelastning, minnesanvändning samt nätverks- och diskstatistik.')),
 'qflipper': ('Uppdaterare för Flipper Zero-firmware',
  wrap('qFlipper är ett skrivbordsprogram för att uppdatera firmware på Flipper Zero.')+
  P+wrap('Funktioner omfattar:')+N+bullets([
   'Uppdatera Flippers firmware och kompletterande data med ett knapptryck',
   'Reparera en trasig firmwareinstallation','Strömma Flippers skärm och styra den på avstånd',
   'Installera firmware från en .dfu-fil','Säkerhetskopiera och återställa inställningar, förlopp och parkopplingsdata',
   'Kommandoradsgränssnitt'],'*')),
 'gtkterm': ('Enkel serieterminal i GTK+',
  wrap('gtkterm är en enkel terminal i GTK+ för kommunikation med serieporten.')+
  P+wrap('Funktionerna omfattar:')+P+bullets([
   'Terminalfönster för serieport','Inställning av serieport (hastighet, paritet, bitar, stoppbitar, flödeskontroll)',
   'Användning av termios-API:et','Möjlighet att skicka en fil (endast rådata, inget protokoll)',
   'Fördröjning vid radslut när en fil skickas','Väntan på ett specialtecken före nästa rad när en fil skickas',
   'Möjlighet att växla styrledningar manuellt (DTR, CTS)',
   'Läser även av styrledningarnas tillstånd (RTS, CD, DSR, RI)'],'*')+
  P+wrap('Författare: Julien Schmitt <julien@jls-info.com>')),
}
_s,_l=REVIEW['wxpython-tools']
REVIEW['wxpython-tools']=(_s,_l.replace('grafiska gränssnittskomponenter','grafiska gränssnittskomponenter (GUI)'))
_s,_l=REVIEW['gtkterm']
REVIEW['gtkterm']=(_s,_l.replace('endast rådata,','endast rådata (RAW),'))
_s,_l=REVIEW['wxpython-tools']
REVIEW['wxpython-tools']=(_s,wrap(' '.join(_l.split(P,1)[0].split()))+P+_l.split(P,1)[1])
