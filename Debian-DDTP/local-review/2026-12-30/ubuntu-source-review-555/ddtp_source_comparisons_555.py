"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'node-agent-base':('Node.js-omslag kring klassen http.Agent',
 wrap('node-agent-base tillhandahåller en abstrakt klass som måste definiera en connect()-funktion. Funktionen ansvarar för att skapa den underliggande sockel som HTTP-klientens förfrågningar använder.')),
'node-playwright':('JavaScript-ramverk för webbtestning och automatisering',
 wrap('node-playwright är ett ramverk för webbtestning och automatisering. Det gör det möjligt att testa Chromium, Firefox och WebKit med ett enda API. Playwright är byggt för att möjliggöra aktuell, kapabel, tillförlitlig och snabb webbläsarautomatisering över flera webbläsare.')),
'oneko':('Katt jagar pekaren (nu en mus) på skärmen',
 wrap('En katt (neko) jagar pekaren (nu en mus) på skärmen medan du arbetar. Alternativt jagar en hund ett ben. Det finns menyalternativ för att enkelt starta och stoppa programmet i katt- och hundläge. Andra varianter och detaljerade inställningar finns via kommandoradsflaggor.')),
'python3-bluez':('Python 3-omslag kring BlueZ för snabb Bluetooth-utveckling',
 wrap('PyBluez är ett försök att skapa Python-omslag kring BlueZ så att Python-utvecklare kan använda systemets Bluetooth-resurser. PyBluez fungerar på datorer som kör GNU/Linux och Bluetooth-stacken bluez.')+P+
 wrap('Det här paketet tillhandahåller Python 3-modulen ”bluetooth”.')),
'python3-gavo-utils':('Stödbibliotek för det virtuella observatoriet',
 wrap('Biblioteket ”python3-gavoutils” är en samling hjälpfunktioner och klasser som används av olika VO-bibliotek och program.')+P+
 wrap('Samlingen ger bland annat stöd för memoisation, formatering och textbearbetning. Den innehåller bindningar för PostgreSQL-tillägget pgsphere, verktygsfunktioner för att hantera FITS-filer och matematikrelaterade hjälpfunktioner.')),
'python3-multipart':('Python-tolk för multipart/form-data',
 wrap('Den här modulen tillhandahåller en snabb, inkrementell och icke-blockerande tolk för multipart/form-data (HTML5, RFC7578), samt blockerande alternativ för enklare användning i WSGI- eller CGI-program:')+P+bullets([
 'PushMultipartParser: Snabb inkrementell, icke-blockerande SansIO-tolk för ASGI, asyncio och andra miljöer med begränsningar för in- och utmatning, tid eller minne.',
 'MultipartParser: Strömmande tolk som läser från en byteström och returnerar MultipartPart-instanser som buffrats i minnet eller på disk.',
 'WSGI Helper: Funktioner och behållare på hög nivå för WSGI- eller CGI-program med stöd för både multipart-formulär och URL-kodade formulär.'],'*')),
'python3-sgp4':('Följ jordsatelliters TLE-banor med en aktuell version av sgp4 från 2010',
 wrap('Det här Python-paketet beräknar position och hastighet för en satellit i bana runt jorden utifrån satellitens TLE-banelement från exempelvis Celestrak.')+P+
 wrap('Det implementerar den senaste versionen av SGP4 och körs regelbundet mot SGP4-testsviten för att säkerställa att dess positionsförutsägelser för satelliter överensstämmer med förutsägelserna från standardimplementationen av algoritmen i C++ inom 0,1 mm. Detta fel är mycket mindre än de 1–3 km/dygn som satelliterna själva avviker från de ideala banor som beskrivs i TLE-filerna.')+P+
 wrap('Funktionsnamnen från C++ har behållits eftersom användare redan kan vara bekanta med biblioteket i andra språk.')),
'python3-uncertainties':('Python 3-modul för beräkningar med osäkerheter',
 wrap('uncertainties är en Python3-modul som gör det möjligt att utföra beräkningar som')+P+
 '   (0.2 +/- 0.01) * 2 = 0.4 +/- 0.02'+P+
 wrap('automatiskt. Även mycket mer komplexa matematiska uttryck som innehåller tal med osäkerheter kan beräknas automatiskt.')+P+
 wrap('Korrelationer mellan uttryck beaktas korrekt. Exempelvis är x-x därför exakt noll. De osäkerheter som modulen ger motsvarar dem som förutsägs av teorin för felutbredning.')),
'qml-module-lomiri-thumbnailer':('QML-gränssnitt för miniatyrbildsgeneratorn',
 wrap('Lomiri Thumbnailer är ett API för Lomiri-miljön för att skapa och cachelagra miniatyrbilder av lokala och fjärrlagrade medier.')+P+
 wrap('Det här paketet tillhandahåller bildleverantörer som ger åtkomst till miniatyrbildsgeneratorn från Qt Quick 2 / QML-program.')),
'ruby-actioncable':('WebSocket-ramverk för Rails (del av Rails)',
 wrap('Action Cable integrerar WebSockets sömlöst med resten av ditt Rails-program. Det gör det möjligt att skriva realtidsfunktioner i Ruby i samma stil och form som resten av programmet, samtidigt som de har god prestanda och är skalbara. Det är en komplett lösning som tillhandahåller både ett JavaScript-ramverk på klientsidan och ett Ruby-ramverk på serversidan. Du har åtkomst till hela din domänmodell skriven med Active Record eller valfri ORM.')),
'ruby-cairo':('Bindningar till Cairo för språket Ruby',
 wrap('Cairo är ett plattformsoberoende bibliotek som tillhandahåller kantutjämnad vektorbaserad rendering för flera målbakändar. Det här paketet innehåller bibliotek för att använda Cairo med programspråket Ruby. Det är troligen användbart tillsammans med Ruby-bindningar för andra bibliotek som GTK+.')),
'ruby-ffi-yajl':('Ruby FFI-omslag kring YAJL 2.x',
 wrap('ffi-yajl är en Ruby-adapter för JSON-tolknings- och genereringsbiblioteket yajl. Det stöder flera mekanismer för Ruby-tillägg i C, däribland MRI:s inbyggda tillägg och FFI, för att vara kompatibelt med så många Ruby-implementationer som möjligt och samtidigt ge god prestanda där det är möjligt.')),
}
