from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'pgtop':('Prestandaövervakare för PostgreSQL i stil med top',
 wrap('pg_top är top för PostgreSQL.')+P+bullets(['Övervaka PostgreSQL-processer.','Visa SQL-satsen som en process kör just nu.','Visa frågeplanen för en SELECT-sats som körs just nu.','Visa lås som en process håller.','Visa I/O-statistik per process.','Visa replikeringsstatistik för nedströmsnoder.'],'*')),
'prometheus-ipmi-exporter':('Prometheus-exportör för IPMI-enheter',
 wrap('Prometheus-exportör för sensormätvärden från enheter med Intelligent Platform Management Interface (IPMI). Stöder lokala IPMI-enheter (till exempel /dev/ipmi0) eller fjärrenheter via Remote Management Control Protocol (RMCP). Med RMCP kan en enda exportör övervaka ett stort antal IPMI-enheter genom att skicka ett målvärdnamn som parameter.')+P+wrap('Exportören förlitar sig huvudsakligen på verktyg från FreeIPMI-sviten för själva IPMI-implementationen, men har också en experimentell inbyggd IPMI-klient i Go.')),
'python3-defcon':('UFO-baserade objekt för typsnittsredigerare',
 wrap('Defcon är en uppsättning UFO-baserade objekt optimerade för typsnittsredigerare. Objekten är byggda för att vara resurssnåla, snabba och flexibla. De är mycket enkla och är avsedda att tillhandahålla grundläggande funktioner. Du kan då koncentrera dig på programmets beteende i stället för att bevaka objekt eller underhålla cachelagrade data. Defcon implementerar UFO3 enligt beskrivningen av typsnittsformatet UFO.')),
'python3-dnaio':('Python 3-bibliotek för snabb tolkning av FASTQ- och FASTA-filer',
 wrap('dnaio är ett Python 3-bibliotek för snabb tolkning av FASTQ- och även FASTA-filer. Koden ingick tidigare i verktyget cutadapt och har förbättrats sedan den bröts ut.')),
'python3-nose2':('Nyare och smidigare testbibliotek för Python 3',
 wrap('Nose2 är ett testbibliotek som är avsett att vara kompatibelt med unittest och tillhandahålla ytterligare funktioner, som tidtagning av tester och bättre testning av undantag. Det tillhandahåller också fixturmetoder på paket-, modul-, klass- eller testfallsnivå beroende på utvecklarens behov.')+P+wrap('På en mer avancerad nivå tillhandahåller nose2 också många inbyggda insticksmoduler för särskilda behov, däribland testtäckning, profilering och doctest.')+P+wrap('Nose2 bygger på testsviten Nose, som inte längre utvecklas. Det tillhandahåller ett bättre API för insticksmoduler och stöder Python 2 och Python 3 från samma kodbas.')+P+wrap('Det här paketet tillhandahåller Python 3-versionen av nose2.')),
'python3-pymdownx':('Tilläggspaket för Python Markdown',
 wrap('PyMdown Extensions är en samling tillägg för Python Markdown. De skrevs ursprungligen för att göra det trevligare att skriva dokumentation. De täcker många olika lösningar, och även om inte alla behöver varje tillägg finns det vanligtvis åtminstone ett användbart tillägg för alla.')),
'python3-pytest-xdist':('xdist-insticksmodul för pytest (Python 3)',
 wrap('Insticksmodulen pytest-xdist utökar pytest med några särskilda lägen för testkörning:')+P+bullets([
 'Looponfail: Kör testerna upprepade gånger i en underprocess. Efter varje körning väntar pytest tills en fil i projektet ändras och kör sedan om de tester som tidigare misslyckades. Detta upprepas tills alla tester lyckas, varefter en fullständig körning görs igen.',
 'Load-balancing: Om du har flera processorer eller värdar kan du använda dem för en gemensam testkörning. Det gör att du kan påskynda utvecklingen eller använda specialresurser på fjärrdatorer.',
 'Multi-Platform coverage: Du kan ange olika Python-tolkar eller plattformar och köra tester parallellt på dem alla.'],'*')+P+wrap('Innan tester körs på fjärrdatorer synkroniserar pytest effektivt programmets källkod till fjärrplatsen. Alla testresultat rapporteras tillbaka och visas i din lokala testsession. Du kan ange olika Python-versioner och tolkar.')+P+wrap('Det här paketet innehåller pytest-xdist för Python 3.')),
'python3.14-examples':('Exempel för språket Python (v3.14)',
 wrap('Exempel, demonstrationer och verktyg för Python (v3.14). Det här är filer som ingår i Pythons ursprungliga distribution (v3.14).')),
'quickemu':('Skapa och kör optimerade virtuella maskiner snabbt',
 wrap('Quickemu är ett omslag kring QEMU som försöker ”göra rätt” automatiskt i stället för att visa uttömmande konfigurationsalternativ.')+P+wrap('Skapa och kör snabbt optimerade virtuella skrivbordsmaskiner för Windows, macOS och Linux med bara två kommandon. Du väljer vilket operativsystem du vill köra och Quickemu räknar ut hur det bäst görs åt dig. Till exempel:')+P+'   quickget ubuntu-mate 22.04\n   quickemu --vm ubuntu-mate-22.04.conf'+P+wrap('Projektets ursprungliga mål var att snabbt kunna testa Linux-distributioner där konfigurationerna för virtuella maskiner kan lagras var som helst, till exempel på extern USB-lagring eller i din hemkatalog, och inga förhöjda rättigheter krävs för att köra maskinerna. Quickemu har nu också omfattande stöd för macOS och Windows.')),
'r-cran-prettycode':('Skriv ut GNU R-kod snyggt i terminalen',
 wrap('Ersätter standardmetoden för utskrift av funktioner med en som markerar syntaxen med ANSI-färger om terminalen stöder det.')),
'rssguard':('Enkel, lätt och lättanvänd RSS/ATOM-flödessamlare',
 wrap('RSS Guard är en enkel, lätt och lättanvänd flödessamlare för RSS/ATOM, utvecklad med Qt-ramverket. Den stöder synkronisering av flöden på nätet med dessa tjänster:')+'\n'+bullets([
 '[Tiny Tiny RSS](https://tt-rss.org),','[Inoreader](https://www.inoreader.com),','[Nextcloud News](https://apps.nextcloud.com/apps/news),','[Gmail API](https://developers.google.com/gmail/api).'],'-')),
'ruby-iso8601':('Ruby-tolk för ISO 8601-datum, tider och varaktigheter',
 wrap('ISO8601 är en enkel implementation i Ruby av standarden ISO 8601 (Data elements and interchange formats - Information interchange - Representation of dates and times).')+P+wrap('https://en.wikipedia.org/wiki/ISO_8601')),
}
