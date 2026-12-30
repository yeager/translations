"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'naspro-bridges':('Samling bryggor till LV2',
 wrap('NASPRO bridges är en samling bryggor till LV2 som efter installation låter användare använda insticksmoduler utvecklade för andra standarder i LV2-värdprogram.')+P+
 wrap('Den här utgåvan innehåller två sådana bryggor, en för LADSPA (+ LRDF) och en för DSSI.')+P+
 wrap('LADSPA-bryggan stöder alla funktioner i LADSPA och LRDF utom:')+'\n'+bullets(['run_adding() och set_run_adding_gain().','LRDF-fabriksförinställningar.'],'*')+'\n'+
 wrap('DSSI-bryggan stöder inte:')+'\n'+bullets(['Grafiska gränssnitt (GUI).','MIDI-program.','Maximalt antal händelser per run_synth() – det är 4096 och bör räcka i de flesta fall.','run_synth_adding() – som tidigare.','run_multiple_synths() och run_multiple_synths_adding() – det finns inget tillägg för det och det kan också vara omöjligt att stödja dem.'],'*')),
'python3-html5rdf':('HTML-tolk baserad på WHATWG:s HTML-specifikation',
 wrap('Ett bibliotek i ren Python för att tolka HTML till DOMFragment-objekt för användning i RDFLib.')+P+
 wrap('html5rdf är en förgrening av html5lib-modern, även känt som python3-html5lib.')),
'python3-pyosmium':('Bindningar till Osmium-biblioteket för Python 3',
 wrap('Modulen PyOsmium låter dig komma åt vissa funktioner i biblioteket Osmium från Python-kod.')+P+
 wrap('PyOsmium har omfattande stöd för alla typer av OSM-objekt, noder, vägar, relationer och ändringsuppsättningar. Det kan läsa OSM-filer i XML- och PBF-format, däribland ändringsfiler och filer med fullständig historik. Dess lättanvända hanterargränssnitt låter dig snabbt skriva funktioner för datafiltrering och konvertering.')+P+
 wrap('Det här paketet innehåller modulen PyOsmium för Python 3.')),
'python3-uritools':('RFC 3986-kompatibel ersättare för urlparse',
 wrap('Den här modulen tillhandahåller RFC 3986-kompatibla funktioner för att tolka, klassificera och sätta samman URI:er och URI-referenser och ersätter till stor del modulen urllib.parse i Pythons standardbibliotek.')+P+
 wrap('Av olika skäl följer Python 2-modulen urlparse inte aktuella internetstandarder, saknar Unicode-stöd och är i allmänhet oanvändbar med proprietära URI-scheman. urllib.parse i Python 3 förbättrar Unicode-stödet, men de andra problemen kvarstår.')+P+
 wrap('Modulen syftar till att tillhandahålla helt RFC 3986-kompatibla ersättare för vissa vanliga funktioner i urlparse och urllib.parse, samt ytterligare funktioner för att enkelt sätta samman URI:er från deras enskilda komponenter.')),
'timelimit':('Enkelt verktyg för att begränsa en process totala körtid',
 wrap('Verktyget timelimit kör ett kommando och avslutar den skapade processen efter en angiven tid med en angiven signal. Först skickas en ”varningssignal” och sedan, efter en tidsgräns, en ”dödssignal”, ungefär som init(8) fungerar vid avstängning.')),
'wswedish':('Svenska ordboksord för /usr/share/dict',
 wrap('Det här är en lista med 120 000 svenska ord och namn som kan användas för valfritt ändamål.')),
'aprx':('APRS-digipeater och iGate',
 wrap('Aprx är en digipeater och iGate särskilt för APRS. Det stöder flera KISS-TNC:er på seriella portar och kan lyssna på alla AX.25-nätverksgränssnitt i kärnan.')+P+
 wrap('Ytterligare funktioner omfattar en inbyggd ”erlang-monitor” för att analysera radiokanalernas aktivitetsnivå.')+P+
 wrap('Programvaran kräver en giltig och unik amatörradios anropssignal för att fungera fullt ut och är därför främst användbar för licensierade radioamatörer.')),
'aspell-et':('Estnisk ordbok för Aspell',
 wrap('Den här ordboken tillhandahåller estniska ordlistor för stavningskontrollen Aspell, som för närvarande stöds av GNOME-program.')+P+
 wrap('Ordlistorna bygger på arbete av Institutet för estniska språket och förbättrades senare av Jaak Pruulmann, som också skapade affixfilen.')),
}
