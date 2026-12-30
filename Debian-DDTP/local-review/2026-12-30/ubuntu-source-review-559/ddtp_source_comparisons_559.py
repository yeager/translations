"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-sqlglot':('SQL-tolk, dialektöversättare och optimerare för Python',
 wrap('SQLGlot är en SQL-tolk, dialektöversättare och optimerare för Python utan beroenden. Det kan användas för att formatera SQL eller översätta mellan olika dialekter som DuckDB, Presto, Spark och BigQuery. Målet är att läsa en mängd olika SQL-indata och skapa syntaktiskt korrekt SQL i måldialekterna.')),
'qml-module-lomiri-notifications':('Lomiri Notifications – QML-modul för Qt5',
 wrap('Lomiris Qt5-implementation av en aviseringsserver för Free Desktop tillhandahåller också vissa ytterligare funktioner som behövs på alternativa plattformar, exempelvis mobila.')+P+
 wrap('Eftersom skalet är implementerat i QML är funktionaliteten implementerad som ett QML-insticksprogram. Aviseringsstatus tillhandahålls som en QAbstractListModel, vilket förenklar integreringen. Skalets definition avgör API:ets exakta form och Lomiri Notifications implementerar det.')+P+
 wrap('Lomiri Notifications tillhandahåller och kommer inte att tillhandahålla något C/C++-API för att skicka eller ta emot aviseringar. Det fungerar enbart med QML.')),
'ruby-fuzzyurl':('Tolerant tolkning, konstruktion och jokerteckenmatchning av URL:er',
 wrap('Fuzzyurl tillhandahåller två relaterade funktioner, tolerant tolkning av URL:er eller URL-liknande strängar till deras beståndsdelar (protokoll, användarnamn, lösenord, värdnamn, port, sökväg, fråga och fragment) samt ungefärlig matchning av URL:er och URL-mönster.')),
'ruby-mini-exiftool':('Omslag kring Exiftools kommandoradsgränssnitt',
 wrap('Det här biblioteket är ett omslag kring kommandoradsprogrammet Exiftool, skrivet av Phil Harvey. Det ger Ruby tillgång till Exiftools fulla möjligheter för att läsa och skriva EXIF-, IPTC- och XMP-data.')),
'ruby-sanitize':('HTML-rensare baserad på tillåtelselistor',
 wrap('Sanitize är en HTML-rensare som bygger på tillåtelselistor. Med en lista över godtagbara element och attribut tar Sanitize bort all otillåten HTML från en sträng.')+P+
 wrap('Med en enkel konfigurationssyntax kan du tillåta vissa element, vissa attribut i dessa element och till och med vissa URL-protokoll i attribut som innehåller URL:er. Alla HTML-element eller attribut som du inte uttryckligen tillåter tas bort.')+P+
 wrap('Eftersom Sanitize bygger på Nokogiri, en fullfjädrad HTML-tolk, i stället för en samling sköra reguljära uttryck, kan det utan problem hantera felaktig eller avsiktligt felaktigt utformad HTML och returnera säkra utdata.')),
'simulide':('Enkel kretssimulator i realtid',
 wrap('Simulide är en kretssimulator i realtid avsedd för hobbyanvändares och studenters experiment med enkla elektroniska kretsar för allmänna ändamål samt simulering av mikrokontroller av typerna PIC, AVR och Arduino.')),
'soapysdr0.8-module-rtlsdr':('RTL-SDR-stöd för SoapySDR',
 wrap('Soapy RTL-SDR-projektet tillhandahåller en modul för hårdvarustöd i SoapySDR. Alla program som använder SoapySDR för att kommunicera med mjukvarudefinierad radioutrustning kan med denna modul använda billiga DVB-T/DAB+-USB-mottagare baserade på kretsen Realtek RTL2832U.')),
'sudo-rs':('Rust-baserade implementationer av sudo och su',
 wrap('sudo-rs är ett säkerhetsinriktat program som är utformat för att tillhandahålla funktionerna i sudo och su med fokus på minnessäkerhet. Det främsta målet är att erbjuda ett säkert och tillförlitligt alternativ till traditionella sudo med färre sårbarheter kopplade till minneshantering.')+P+
 wrap('Det syftar till att direkt ersätta sudo i de flesta vanliga användningsfall, men det finns skillnader i funktionalitet och utformning. Användare bör känna till skillnaderna och läsa projektets dokumentation för närmare detaljer.')),
'vmtouch':('Portabel diagnostik och styrning av filsystemscachen',
 wrap('vmtouch är ett verktyg för att undersöka och styra filsystemscachen i Unix och Unix-liknande system. Det kan upptäcka vilka filer operativsystemet cachelagrar, be det cachelagra eller avhysa vissa filer eller delar av filer, låsa filer i minnet så att operativsystemet inte avhyser dem och mycket mer.')),
'chocolate-doom':('Doom-motorer med nära kompatibilitet med originalversionen av Doom',
 wrap('Chocolate Doom har som mål att noggrant återge den ursprungliga DOS-versionen av Doom och andra spel baserade på Doom-motorn i en form som kan köras på moderna datorer. Till skillnad från de flesta moderna Doom-motorer är Chocolate Doom inte härledd från källkodsporteringen Boom och ärver därför inte dess funktioner eller fel.')+P+
 wrap('Det här paketet innehåller:')+'\n'+bullets([
 'Chocolate Doom, en portering av Id Softwares ”Doom” (1993)',
 'Chocolate Heretic, en portering av Raven Softwares ”Heretic” (1994)',
 'Chocolate Hexen, en portering av Raven Softwares ”Hexen” (1995)',
 'Chocolate Strife, en återskapning av Rogue Entertainments ”Strife” (1996)'],'*')+P+
 wrap('Spelen är utformade för att bete sig så likt de ursprungliga DOS-versionerna som möjligt.')+P+
 wrap('Chocolate Doom stöder alla varianter av Doom, inklusive The Ultimate Doom, Doom 2 och Final Doom samt Chex(R) Quest, HacX, Freedoom: Phase 1 och Phase 2 samt FreeDM.')+P+
 wrap('Alla Chocolate-spelmotorer kräver speldata för att kunna användas. För Chocolate Doom finns fria speldata i paketet freedoom. Kommersiella speldata för alla fyra motorer kan paketeras med ”game-data-packager”.')),
'dmtx-utils':('Verktyg för att läsa och skriva tvådimensionella Data Matrix-streckkoder',
 wrap('Kommandoradsverktyg för att läsa och skriva tvådimensionella Data Matrix-streckkoder, symboler som lagrar ett tätt datamönster med inbyggd felkorrigering.')),
'easyssh':('Komplett, effektiv och lättanvänd SSH-hanterare',
 wrap('Det här paketet tillhandahåller ett grafiskt program (GUI) som kan hjälpa till att skapa och redigera SSH-anslutningar, hantera grupper och anpassa terminalen. Programmet stöder också flera instanser av samma anslutning.')),
}
