"""Locally compared network, radio and desktop descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets
REVIEW={
 'proton-vpn-cli':('Kommandoradsklient för ProtonVPN',
  wrap('ProtonVPN CLI används för att ansluta till ProtonVPN:s nätverk på Linux och ger säker och privat internetåtkomst direkt från terminalen.')+
  '\n .\n'+wrap('Viktiga funktioner:')+'\n'+bullets([
   'Stöd för protokollen WireGuard och OpenVPN',
   'Automatiskt serverval utifrån belastning och plats',
   'Dirigering via Secure Core genom länder med integritetsskyddande policyer',
   'Nödstopp och skydd mot DNS-läckor',
   'Stöd för delad tunnling',
   'Tor över VPN för större anonymitet'],'*')),
 'qthid-fcd-controller':('Styrenhet för Funcube Dongle',
  paras('Styrprogram för den programvarudefinierade radiomottagaren Funcube Dongle, byggt med HID API-biblioteket och Qt:s grafiska verktygslåda (GUI).',
        'Funcube Dongle är en liten programvarudefinierad radiomottagare för 64 MHz–1,7 GHz. Den ansluts till datorns USB-port och använder USB-ljud för att överföra komplexa I/Q-data till SDR-program. Kontroll-API:t för att ställa in frekvens, förstärkning, filter med mera använder USB HID-standarden.',
        'Det har fullständigt stöd för Funcube Dongle-API:t::')+'\n'+bullets([
   'Ändra frekvens och tillämpa frekvenskorrigering.',
   'Ändra RF-förstärkning och RF-filter.',
   'Ändra IF-förstärkning och IF-filter.',
   'LNA-förbättring, biasström med mera.',
   'I/Q-korrigering.',
   'Knappar för automatisk upprepad avstämning (klicka och håll ned för att skanna).',
   'Variabelt frekvenssteg.',
   'Uppgradera och verifiera den inbyggda programvaran.'],'*')),
 'python3-omemo-dr':('OMEMO double ratchet för Python',
  wrap('Den ursprungliga koden förgrenades från python-axolotl, som är en portning av libaxolotol-android till Python 3. Biblioteket definieras som ett ratcheting-protokoll med framåtsekretess som fungerar i både synkrona och asynkrona meddelandemiljöer.')),
 'tuigreet':('Grafisk terminalhälsning för greetd',
  wrap('Ett hälsningsgränssnitt i terminalen för inloggningshanteraren greetd använder Rust tui för att rita inloggningskomponenter i terminalen. Det stöder:')+
  '\n .\n'+bullets([
   'Visning av aktuellt datum och klockslag',
   'Hämtning av sessioner från /usr/share/xsessions och /usr/share/wayland-sessions',
   'Att komma ihåg den senaste användaren och den valda sessionen',
   'Avstängning och omstart',
   'Visning av alla användarnamn som NSS returnerar i en rullgardinsmeny'])),
 'xfce4-wavelan-plugin':('Plugin för WaveLAN-status för Xfce4-panelen',
  paras('WaveLAN-pluginet visar information om en WaveLAN-enhet.','Nuvarande funktioner är:')+'\n'+bullets([
   'Signaltillstånd – anger om en bärvåg har upptäckts.',
   'Signalkvalitet – den aktuella bärvågens kvalitet.',
   'Nätverksnamn – aktuellt SSID för WaveLAN-nätverket.'],'*')),
}
