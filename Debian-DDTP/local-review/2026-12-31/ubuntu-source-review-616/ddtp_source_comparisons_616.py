"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'wukrainian':('Ukrainska ord för /usr/share/dict',
 wrap('Det här paketet tillhandahåller filen /usr/share/dict/ukrainian som innehåller en lista med ukrainska ord. Listan kan användas av stavningskontroller och av program som look(1).')),
'xaos':('Interaktiv fraktorförstoring i realtid',
 wrap('XaoS låter dig zooma och panorera i en fraktal i realtid. Det kan visa de animerade fraktalerna grafiskt eller till och med i rent textläge.')+P+
 wrap('Det visar Mandelbrotmängden eller många andra fraktaler och låter dig zooma mjukt in i fraktalen. Flera färgläggningslägen finns för både punkterna inom och utanför den valda mängden. Det går också att växla mellan fraktaltyperna Mandelbrot och Julia.')+P+
 wrap('Andra funktioner är autopilotläge, palettbyte, bildsparande, fraktalinvertering, filter och en inbyggd fraktalhandledning.')),
'xkeycaps':('Grafisk redigering av X11-tangentmappningar (för xmodmap)',
 wrap('xkeycaps är ett grafiskt gränssnitt till xmodmap(1). Det öppnar ett fönster som ser ut som ett tangentbord. När du för muspekaren över en tangent visas vilka KeySyms och modifierarbitar tangenten genererar. Ett klick på en tangent simulerar KeyPress/KeyRelease-händelser i det fönster du väljer. Det går att ändra de KeySyms och modifierare som en tangent genererar via ett musbaserat gränssnitt. Programmet kan också skriva en indatafil för xmodmap så att ändringarna kan återskapas i framtida sessioner.')),
'2048':('Pusselspel med förflyttning och addition för textläge',
 wrap('2048 är ett matematiskt pusselspel där du flyttar brickor på en spelplan med 4x4 rutor i någon av de fyra riktningarna. Brickor med samma värde som vidrör varandra slås sedan ihop till brickor med summan av deras värden. Du börjar med ett par brickor med värdet 2 och nya brickor dyker slumpmässigt upp efter varje förflyttning. Målet är att nå en bricka med värdet 2048 innan spelplanen är full.')),
'aspell-ta':('Tamilsk (ta) ordlista för GNU Aspell',
 wrap('Det här paketet innehåller de filer som krävs för att lägga till stöd för tamil (ta) i stavningskontrollen GNU Aspell.')),
'biff':('Verktyg för e-postaviseringar',
 wrap('biff är ett litet program som skriver ut ett meddelande i terminalen när ny e-post kommer. Det är egentligen comsat-demonen som skriver ut meddelandet. biff aktiverar eller avaktiverar bara behörighetsflaggan u+x för terminalen, som comsat använder för att avgöra om det ska skriva till terminalen.')+P+
 wrap('biff är främst av historiskt intresse eftersom det finns mycket bättre alternativ (som xlbiff och gbuffy) som är nätverksmedvetna och inte kräver någon demon. Även om det inte finns några kända säkerhetsproblem betraktas det ofta som riskabelt att köra ytterligare tjänster.')+P+
 wrap('Som standard är biff-tjänsten avstängd. För att använda e-postaviseringar med biff måste du aktivera tjänsten genom att köra ”update-inetd --enable biff” efter att paketet installerats. Du kan också behöva ändra konfigurationen för e-posttransportagenten för att aktivera comsat-aviseringar.')),
'claws-mail-feeds-reader':('Insticksmodul för flöden (RSS/Atom/RDF) till Claws Mail',
 wrap('Insticksmodulen RSSyl ger e-postprogrammet Claws Mail stöd för att läsa flöden.')+P+
 wrap('Flödesformat som stöds:')+'\n'+bullets(['RSS 1.0 (Resource Description Framework)','RSS 2.0','Atom (RFC 4287)'],'*')+P+
 wrap('Den har också anpassningsfunktioner för varje flöde och gör Claws Mail till en kraftfull, lättviktig flödesläsare.')),
'dh-apparmor':('Debhelper-rutiner för AppArmor',
 wrap('dh-apparmor tillhandahåller de debhelper-verktyg som används för att installera och migrera AppArmor-profiler. Det används normalt från paketens underhållsskript vid installation och borttagning.')),
'drm-info':('Litet verktyg för att skriva ut information om DRM-enheter',
 wrap('drm-info skriver ut information om tillgängliga DRM-enheter, såsom enheter, plan, kodare, CRTC:er och anslutningar samt deras DRM-egenskaper.')),
'elpa-language-id':('Bibliotek för identifierare för programmeringsspråk',
 wrap('language-id är ett litet, specialiserat bibliotek som hjälper andra Emacs-paket att identifiera programmeringsspråk och märkspråk som används i Emacs-buffertar. Det centrala är att det innehåller en växande tabell med språkdefinitioner som inte behöver dupliceras i andra paket.')+P+
 wrap('För närvarande finns bara en publik funktion, `language-id-buffer\'. Den undersöker huvudläget och andra variabler och returnerar språkets GitHub Linguist-identifierare. Stöd för andra typer av identifierare kan läggas till om det finns efterfrågan.')+P+
 wrap('Det här biblioteket använder ingen statistisk textmatchning för att gissa språket.')),
'emboss-lib':('EMBOSS-bibliotek',
 wrap('Det här paketet innehåller kärnbiblioteken i European Molecular Biology Open Software Suite, EMBOSS.')+P+
 wrap('AJAX omfattar vanliga datastrukturer, inklusive strängar, sekvenser, filhandtag, köer, hashstrukturer, heapar, listor, ordböcker, träd och dynamiska arrayer. Det omfattar också vanliga algoritmer för bland annat jämförelser, mönstermatchning och sortering samt iteratorer. AJAX tillhandahåller även en uppsättning grafikfunktioner på hög nivå anpassade för sekvensanalysprogram.')+P+
 wrap('Biblioteket NUCLEUS tillhandahåller funktioner på högre nivå för molekylär sekvensanalys, inklusive sekvensjämförelser, translation, kodonanvändning och annotering.')+P+
 wrap('Det innehåller också eplplot, ett EMBOSS-bibliotek som förgrenats från plplot.')+P+
 wrap('I Debian ska dessa bibliotek betraktas som privata.')),
'esys-particle':('Programvara för partikelbaserad numerisk modellering (MPI-version)',
 wrap('ESyS-Particle är programvara med öppen källkod för partikelbaserad numerisk modellering. Programvaran implementerar den diskreta elementmetoden (DEM), en allmänt använd teknik för att modellera processer som omfattar stora deformationer, granulära flöden och/eller fragmentering. ESyS-Particle är avsett att köras på parallella superdatorer, kluster eller flerkärniga datorer med ett Linux-baserat operativsystem. Simuleringsmotorn i C++ implementerar rumslig domänuppdelning via Message Passing Interface (MPI). Ett Python-omslag till API:et ger flexibilitet vid utformning av numeriska modeller, angivning av modelleringsparametrar och kontaktlogik samt analys av simuleringsdata. ESyS-Particle har bland annat använts för att simulera jordbävningsinitiering, sönderdelning i skjuvceller, siloflöde, bergartsfragmentering och utveckling av förkastningszoners krossmaterial.')),
}
