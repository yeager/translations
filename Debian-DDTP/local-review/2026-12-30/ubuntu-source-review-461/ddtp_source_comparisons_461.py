"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets

REVIEW = {
 'python3-django-gravatar2': ('Python 3-bibliotek med grundläggande Gravatar-stöd',
  wrap('Python 3-bibliotek för Django som ger stöd för Gravatar.')+
  '\n .\n'+wrap('Det innehåller:')+'\n'+bullets([
   'Hjälpmetoder för att skapa en Gravatar-URL och kontrollera om en e-postadress har en Gravatar',
   'Malltaggar för att skapa en Gravatar-URL eller en Gravatar-<img>-tagg'],'*')),
 'pppconfig': ('Textmenybaserat verktyg för att konfigurera ppp',
  wrap('Det ger utförliga förklaringar i varje steg. pppconfig stöder autentiseringsmetoderna PAP, CHAP och chat. Det använder de vanliga ppp-konfigurationsfilerna och ställer in ppp så att standardkommandona pon och poff kan användas för att styra ppp.')+'\n'+
  wrap('Några funktioner som stöds av pppconfig:')+'\n'+bullets([
   'Flera internetleverantörer med separata namnservrar.', 'Modemidentifiering.',
   'Dynamisk DNS.', 'Uppringning vid behov.'])),
 'percona-toolkit': ('Kommandoradsverktyg för MySQL och systemuppgifter',
  wrap('Percona Toolkit är en samling avancerade kommandoradsverktyg för olika MySQL- och systemuppgifter som är för svåra eller komplicerade att utföra manuellt, bland annat:')+
  '\n .\n'+bullets(['Verifiera att primärserverns och replikernas data är konsistenta',
   'Arkivera rader effektivt', 'Hitta dubblerade index', 'Sammanfatta MySQL-servrar',
   'Analysera frågor från loggar och tcpdump', 'Samla viktig systeminformation när problem uppstår'])),
 'libcpuid18': ('C-bibliotek för identifiering av x86/ARM-processorer och deras funktioner (delat bibliotek)',
  wrap('libcpuid är ett litet C-bibliotek för att identifiera x86/ARM-processorer och deras funktioner. Med det kan du:')+
  '\n .\n'+bullets(['Hämta processorns tillverkare, modell, varumärkessträng och kodnamn samt information om funktioner som antal kärnor eller logiska CPU:er, cachestorlekar och CPU-frekvens',
   'Kontrollera om processorn har en viss instruktionsuppsättning, till exempel SSE2 eller 3DNow!',
   'Köra instruktionerna CPUID och RDTSC på ett portabelt sätt'])+
  '\n .\n'+wrap('Det här paketet innehåller det delade biblioteket libcpuid.')),
 'terminology-data': ('Data för Enlightenment-terminalemulatorn Terminology baserad på EFL',
  wrap('Den emulerar en något utökad vt100 med ytterligare funktioner och effekter:')+'\n'+bullets([
   'De flesta kontrollsekvenser som stöds av xterm, rxvt och Xterm 256 color med flera fungerar',
   'Bakgrundseffekter, transparens samt punktuppbyggda och skalbara teckensnitt stöds',
   'Teman för layout och utseende samt en visuell klocksignal',
   'Identifiering och hantering av URL:er, filsökvägar och e-postadresser',
   'Visning av länkinnehåll direkt i terminalen', 'Stöd för flera markeringar och buffertar för kopiering och inklistring',
   'Fungerar i X11, Wayland och direkt i Linux bildbuffert (fbcon)',
   'Styrs med fingrar eller pekning och skalas efter gränssnittets skalfaktorer',
   'Renderar med OpenGL eller OpenGL-ES2 eller i programvaruläge',
   'Kan visa multimedia direkt i terminalen, använda flera flikar och delas i flera paneler',
   'Textmarkering i block. Dra och släpp av textmarkeringar och länkar',
   'Kan strömma media från URL:er', 'Flikväxlaren visar levande miniatyrbilder',
   'Stöd för flera fönster och terminaler i en enda process'],'*')+
  '\n .\n'+wrap('Paketet tillhandahåller gemensamma data för alla arkitekturer.')),
 'tumbler-plugins-extra': ('D-Bus-tjänst för miniatyrbilder (ytterligare insticksmoduler)',
  wrap('Tumbler är en D-Bus-tjänst som program kan använda för att begära miniatyrbilder för olika URI-scheman och MIME-typer. Den implementerar D-Bus-specifikationen för miniatyrbildshantering som beskrivs på http://live.gnome.org/ThumbnailerSpec.')+
  '\n .\n'+wrap('Paketet lägger till följande insticksmoduler i tumbler:')+'\n'+bullets([
   'Miniatyrbilder av filmomslag', 'FFMpeg/Libav-miniatyrbilder för videofiler',
   'Miniatyrbilder för OpenDocument Format', 'Miniatyrbilder för Raw Digital Camera Images'])),
 'lv2vocoder': ('LV2-insticksmodul med vocoder',
  wrap('Du har kanske aldrig hört talas om en vocoder, men du har säkert hört en förut. Vocoders används ofta för att ge sång en robotliknande effekt i musik. Glada robotar använder Linux och LV2!')+
  '\n .\n'+wrap('Den här vocoder-modulen har 2 AUDIO-ingångar och 1 OUTPUT. Den första INPUT är signalen ”Formant”, vanligen en människas röst. Den andra INPUT är signalen ”Carrier”, ett slags kontinuerligt syntljud. Signalen ”Carrier” moduleras efter ”Formant”.')+
  '\n .\n'+wrap('Det finns ett antal styrportar. Den första är ”Number of bands”, som anger hur många frekvensband som ska användas (för närvarande högst 16). Övriga styrningar anger nivån för varje enskilt band och bör ha ett värde mellan 0.0 och 1.0. Band med lägre nummer har lägre frekvens och band med högre nummer har högre frekvens.')),
}
_s, _l = REVIEW['libcpuid18']
REVIEW['libcpuid18'] = ('Delat C-bibliotek för identifiering av x86/ARM-processorer', _l)
_s, _l = REVIEW['libcpuid18']
_l = _l.replace('identifiera x86/ARM-processorer', 'identifiera x86/ARM-processorer (CPU:er)')
_l = _l.replace('Hämta processorns tillverkare, modell, varumärkessträng och kodnamn samt information om funktioner som antal kärnor eller logiska CPU:er, cachestorlekar och CPU-frekvens',
              'Hämta processorns tillverkare, modell, varumärkessträng och kodnamn'+chr(10)+'  - Hämta information om CPU-funktioner som antal kärnor eller logiska CPU:er, cachestorlekar och CPU-frekvens')
REVIEW['libcpuid18'] = ('Delat C-bibliotek för identifiering av x86/ARM-CPU:er', _l)
_s, _l = REVIEW['libcpuid18']
_a, _b = _l.split(chr(10), 1)
REVIEW['libcpuid18'] = (_s, wrap(_a.strip())+chr(10)+_b)
REVIEW['libcpuid18'] = ('Delat C-bibliotek för identifiering av x86/ARM-CPU:er',
 wrap('libcpuid är ett litet C-bibliotek för att identifiera x86/ARM-processorer (CPU:er) och hämta information om deras funktioner. Med det kan du:')+
 chr(10)+' .'+chr(10)+bullets([
  'Hämta processorns tillverkare, modell, varumärkessträng och kodnamn',
  'Hämta information om CPU-funktioner som antal kärnor eller logiska CPU:er, cachestorlekar och CPU-frekvens',
  'Kontrollera om processorn har en viss instruktionsuppsättning, till exempel SSE2 eller 3DNow!',
  'Köra instruktionerna CPUID och RDTSC på ett portabelt sätt'])+
 chr(10)+' .'+chr(10)+wrap('Det här paketet innehåller det delade biblioteket libcpuid.'))
