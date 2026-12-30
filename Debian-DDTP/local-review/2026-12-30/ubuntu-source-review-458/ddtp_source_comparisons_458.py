"""Source comparisons for the next Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets

REVIEW = {
 'libx11-protocol-other-perl': ('Diverse hjälpfunktioner för X11::Protocol',
  wrap('X11::Protocol::Other tillhandahåller diverse tillägg och hjälpfunktioner för X11::Protocol. Följande moduler ingår:')+'\n .\n'+bullets([
   'X11::Protocol::Other: diverse hjälpfunktioner',
   'X11::Protocol::ChooseWindow: användaren klickar på ett fönster',
   'X11::Protocol::GrabServer: serverlåsning med objektorienterad blockräckvidd',
   'X11::Protocol::WM: funktioner för fönsterhanterare',
   'X11::Protocol::XSetRoot: ställ in rotfönstrets bakgrund',
   'X11::AtomConstants: atomer',
   'X11::CursorFont: markörnamn',
   'Encode::X11: koda och avkoda sammansatt text',
   'X11::Protocol::Ext::Composite: dolt fönsterinnehåll',
   'X11::Protocol::Ext::DAMAGE: ändringar i fönster och pixmappar',
   'X11::Protocol::Ext::DOUBLE_BUFFER: växling av ritning utanför skärmen',
   'X11::Protocol::Ext::MIT_SCREEN_SAVER: extern skärmsläckare',
   'X11::Protocol::Ext::MIT_SHM: bilder via delat minne',
   'X11::Protocol::Ext::MIT_SUNDRY_NONSTANDARD: äldre felaktigt läge',
   'X11::Protocol::Ext::TOG_CUP: hjälpfunktioner för färgkartor',
   'X11::Protocol::Ext::XFree86_DGA: direktåtkomst till bildminnet',
   'X11::Protocol::Ext::XFIXES: olika regioner, markörer och urvalshändelser',
   'X11::Protocol::Ext::XINERAMA.pm: flera bildskärmar som en stor skärm',
   'X11::Protocol::Ext::X_Resource: statistik över serveranvändning'])),
 'rtl-sdr': ('Programvarudefinierad radiomottagare för Realtek RTL2832U (verktyg)',
  wrap('rtl-sdr är en programvarudefinierad radiomottagare (SDR) för vissa billiga DVB-T/DAB(+)-USB-mottagare med chipet Realtek RTL2832U.')+
  '\n .\n'+wrap('Paketet innehåller en uppsättning kommandoradsverktyg:')+'\n'+bullets([
   'rtl_adsb: en enkel ADS-B-avkodare för DVB-T-mottagare med RTL2832',
   'rtl_eeprom: ett verktyg för EEPROM-programmering för DVB-T-mottagare med RTL2832',
   'rtl_fm: en smalbandsdemodulator för DVB-T-mottagare med RTL2832',
   'rtl_sdr: en I/Q-inspelare för DVB-T-mottagare med RTL2832',
   'rtl_tcp: en I/Q-spektrumserver för DVB-T-mottagare med RTL2832',
   'rtl_test: ett prestandatestverktyg för DVB-T-mottagare med RTL2832'],'*')),
 'patchelf': ('Ändra egenskaper hos ELF-körbara filer',
  wrap('PatchELF är ett enkelt verktyg för att ändra befintliga körbara ELF-filer och bibliotek. Det kan bland annat göra följande:')+'\n .\n'+bullets([
   'Ändra den dynamiska laddaren ("ELF-tolken") för körbara filer',
   'Ändra RPATH för körbara filer och bibliotek',
   'Ta bort deklarerade beroenden till dynamiska bibliotek (DT_NEEDED-poster)'],'*')),
 'samhain': ('System för integritetskontroll och larm om intrång på värdar',
  wrap('Samhain kontrollerar integriteten och upptäcker intrång på enskilda värdar och i stora UNIX-baserade nätverk. Det stöder central övervakning och kraftfulla nya funktioner för att köra oupptäckt i minnet med steganografi.')+
  '\n .\n'+wrap('Viktigaste funktionerna:')+'\n'+bullets([
   'Fullständig integritetskontroll',
   'Använder kryptografiska kontrollsummor för att upptäcka filändringar',
   'Kan hitta oönskade SUID-program var som helst på disken',
   'Centraliserad övervakning',
   'Inbyggt stöd för loggning till en central server via krypterade och autentiserade anslutningar',
   'Skydd mot manipulering',
   'Databas och konfiguration kan signeras',
   'Loggposter och e-postrapporter signeras',
   'Stöd för dold drift'],'*')),
 'drumgizmo': ('Ljudsamplingsinsticksmodul och fristående program som simulerar ett riktigt trumset',
  wrap('DrumGizmos främsta syfte är att simulera ett riktigt trumset. Funktioner:')+'\n'+bullets([
   'Fristående program, även tillgängligt som Lv2-insticksmodul',
   'Flera samplingslager för olika anslagsstyrkor för varje trumma',
   'Flerkanalsutmatning så att du kan mixa precis som med ett riktigt trumset',
   'Valfri inbyggd humaniserare som analyserar MIDI-noterna och justerar anslagsstyrkorna i realtid',
   'Simulering av ljudläckage mellan mikrofoner',
   'Öppet filformat för trumset så att du kan skapa egna trumset',
   'Fristående MIDI-renderare som skapar .wav-filer, 1 per kanal',
   'Fristående MIDI-inmatning så att DrumGizmo kan användas som programvarusampler för elektroniska trumset'])+
   '\n .\n'+wrap('För att använda DrumGizmo behöver du hämta kompatibla ljuddata för trumset som skapats av gemenskapen (till exempel på www.drumgizmo.org) eller skapa ett eget med DGEdit (i paketet dgedit).')),
}

_s, _l = REVIEW['libx11-protocol-other-perl']
REVIEW['libx11-protocol-other-perl'] = (_s, _l.replace('bildminnet', 'bildminnet (RAM)'))
_s, _l = REVIEW['drumgizmo']
REVIEW['drumgizmo'] = ('Ljudsampler och fristående program som simulerar ett trumset', _l)
REVIEW['netperf'] = ('Prestandatest för nätverk',
 wrap('Netperf är ett prestandatest för många olika typer av nätverk. Det testar både enkelriktad genomströmning och latens från ände till ände. Följande miljöer kan för närvarande mätas med netperf:')+'\n'+bullets([
 'TCP och UDP via BSD-socklar', 'DLPI', 'Unix-domänsocklar', 'IPv6'],'*'))
