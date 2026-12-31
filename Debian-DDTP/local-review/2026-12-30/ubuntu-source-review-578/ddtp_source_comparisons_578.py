"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'cups-tea4cups':('Allroundverktyg för avancerade CUPS-administratörer',
 wrap('Tea4CUPS är ett omslag kring en CUPS-bakände som kan fånga upp utskriftsdata innan de skickas till en skrivare och bearbeta, duplicera eller skicka dem vidare på flera sätt.')+P+
 wrap('Tea4CUPS är den schweiziska armékniven för avancerade CUPS-administratörer och kan enkelt ersätta eller utöka de flesta befintliga specialiserade CUPS-bakändar (pdf, email, ftp med flera).')+P+
 wrap('Vi uppmuntrar dig att använda detta program i stället för att skriva egna CUPS-bakändar. Med Tea4CUPS kan du koppla in egna skript, filter, verktyg eller kommandon där du vill och ge dem konsekvent åtkomst till alla utskriftsjobbets egenskaper.')+P+
 wrap('Tea4CUPS gör all information om det aktuella utskriftsjobbet, särskilt jobbets data och attribut, tillgänglig för dina kommandon via miljövariabler.')+P+
 wrap('Möjligheterna är många:')+P+bullets([
 'Dina egna kommandon kan vid behov välja att kasta det aktuella utskriftsjobbet i stället för att skriva ut det.',
 'Skicka samma jobb till flera skrivare samtidigt, vilket inte är möjligt med CUPS.',
 'Automatisera PDF-arkivering av alla utskriftsjobb.',
 'Förbjud dubbla utskriftsjobb (ett enkelt exempel visas i exempelkonfigurationsfilen).',
 'Skapa enkelt en lösning för utskriftsredovisning.'])),
'dgit':('Samverkan mellan git och Debianarkivet',
 wrap('dgit med tillhörande infrastruktur gör det möjligt att behandla Debianarkivet som ett git-förråd.')+P+
 wrap('dgit push skapar uppladdningar från git-incheckningar.')+P+
 wrap('dgit clone och dgit fetch skapar git-incheckningar från uppladdningar.')),
'e2fsck-static':('Statiskt länkt filsystemskontroll för ext2/ext3/ext4',
 wrap('Det här kan vara till hjälp om filsystemet blir så skadat att de delade biblioteken som används av den dynamiskt länkade kontrollen slutar fungera.')+P+
 wrap('Den här binärfilen tar dock betydligt mer plats än sin dynamiska motsvarighet i e2fsprogs.')+P+
 wrap('Du kan också vilja installera ett statiskt länkat skal för att kunna köra programmet om exempelvis ditt C-bibliotek blir skadat.')),
'elpa-ace-window':('Välj ett fönster att växla till',
 wrap('Huvudfunktionen ace-window är avsedd att ersätta other-window. Om bara två fönster är öppna anropas faktiskt other-window. Om det finns fler markeras det första tecknet i varje fönster. Genom att trycka på tecknet växlar du till det fönstret.')),
'elpa-yaml':('YAML-tolk och -kodare för Elisp',
 wrap('Yaml.el är en YAML-tolk och -kodare skriven i Emacs Lisp utan externa beroenden. Det tillhandahåller ett gränssnitt som liknar Emacs verktyg för JSON-tolkning.')),
'fusioninventory-agent-task-deploy':('Stöd för programvarudistribution i FusionInventory',
 wrap('Med den här modulen kan FusionInventory ta emot begäranden om programvarudistribution från en GLPI-server med insticksprogrammet FusionInventory. Modulen använder ett SSL-certifikat för att autentisera servern.')+P+
 wrap('Om P2P-alternativet aktiveras söker agenten efter en jämlike i sitt nätverk för att minska bandbreddsanvändningen mot huvudservern.')),
'git-review':('git-kommando för att skicka grenar till Gerrit',
 wrap('git-review är ett verktyg som hjälper till att skicka git-grenar till Gerrit för granskning. Det används mycket för utveckling och underhåll av OpenStack men kan användas för alla projekt som använder Gerrit.')),
'gnustep-make':('Byggsystem för GNUstep',
 wrap('Det här paketet innehåller de make-filer som behövs för att kompilera all GNUstep-programvara samt GNUstep Test Framework som GNUstep-paket använder för att bygga och köra tester.')),
'iportuguese':('Europeisk portugisisk ordlista för ispell',
 wrap('Det här är den portugisiska ordlistan för ispell som för närvarande utvecklas av institutionen för informatik vid universitetet i Minho i Portugal.')),
'jython':('Python sömlöst integrerat med Java',
 wrap('Jython är en implementation av det högnivåbaserade, dynamiska och objektorienterade språket Python som är sömlöst integrerad med Java-plattformen. Föregångaren till Jython, JPython, är certifierad som 100% ren Java.')+P+
 wrap('Jython kompletterar Java och låter dig fritt blanda de två språken. Det passar särskilt bra för inbäddade skript, interaktiva experiment och snabb programutveckling och kan samverka med Java-paket eller körande Java-program.')),
'kobodeluxe-data':('Rymdstridsspel – gemensamma data',
 wrap('Kobo Deluxe är ett rullande 2D-skjutspel i tredjepersonsperspektiv. Det har 50 actionfyllda banor med gradvis ökande svårighetsgrad och olika kombinationer av fiender som kräver olika taktiker för att besegras. Det är mycket roligt i klassisk arkadstil.')+P+
 wrap('Det här paketet innehåller arkitekturoberoende data för kobodeluxe.')),
'libbeckon-clojure':('Hantera POSIX-signaler i Clojure',
 wrap('beckon är ett Clojure-bibliotek som hanterar POSIX-signaler i JVM-program med ett enkelt API.')),
}
