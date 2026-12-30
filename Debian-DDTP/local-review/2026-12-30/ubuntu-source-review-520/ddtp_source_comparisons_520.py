"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'whipper':('Extraheringsverktyg för CD-DA',
 wrap('Whipper extraherar ljud från ljud-CD (CD-DA). Det prioriterar noggrannhet framför hastighet, kan verifiera extraheringar mot databasen AccurateRip, utföra olika tester och läsa in metadata för utdatafilerna.')+P+wrap('Whipper bygger ursprungligen på projektet morituri.')),
'xiterm+thai':('X-terminalprogram med stöd för thailändska',
 wrap('xiterm+thai är en terminalemulator för X med stöd för thailändska. Det har inbyggt stöd för thailändsk tangentbordsinmatning. Du kan också använda X11:s XKB-tillägg för att mata in thailändska tecken.')+P+wrap('Ett thailändskt typsnitt enligt TIS-620, exempelvis ett från xfonts-thai-nectec, behövs för att visa thailändska tecken.')),
'blanket':('Lyssna på avkopplande ljud',
 wrap('Förbättra koncentrationen och öka produktiviteten genom att lyssna på olika ljud. Det hjälper dig också att somna i en bullrig miljö.')+P+wrap('Blanket är ett program i GNOME Circle.')),
'dejagnu':('Ramverk för att köra testsviter på programvaruverktyg',
 wrap('DejaGnu är ett ramverk för att testa andra program. Syftet är att tillhandahålla ett gemensamt gränssnitt för alla tester.')+P+wrap('DejaGnu tillhandahåller ett abstraktionslager som gör det möjligt att skriva tester som kan flyttas till valfri värd eller mål där ett program ska testas. Alla tester har samma utdataformat.')+P+wrap('DejaGnu är skrivet i expect, som i sin tur använder Tcl, Tool Command Language.')),
'digimend-dkms':('Samling ritplattedrivrutiner från DIGImend-projektet',
 wrap('Det här är en samling drivrutiner för ritplattor för Linux-kärnan som produceras och underhålls av DIGImend-projektet.')+P+wrap('Se http://digimend.github.io/drivers/digimend/tablets/ för en lista över modeller som stöds.')),
'eric':('Fullfjädrad Python-utvecklingsmiljö (IDE)',
 wrap('eric är en fullfjädrad utvecklingsmiljö (IDE) för Python, skriven i PyQt med redigeringskomponenten QScintilla. Några höjdpunkter')+'\n'+bullets([
 'Valfritt antal redigerare med konfigurerbar syntaxmarkering, kodvikning, automatisk indragning och klammermarkering.',
 'Integrerad projekthantering för att organisera dina projekt. Projektbläddraren visar alla källfiler, formulär och översättningar på var sin flik. Källkodsbläddraren har inbyggd funktion för att bläddra bland klasser.',
 'Integrerade och fullfjädrade felsökare för Python och Ruby.',
 'Interaktiva skal för Python och Ruby.',
 'Ett utforskarfönster för att gå igenom katalogstrukturen med inbyggd klassbläddrare för Python-filer.',
 'Variabelfönster som visar lokala och globala variabler i aktuellt omfång under felsökning.',
 'Ett integrerat gränssnitt till Python-modulen unittest.',
 'En integrerad hjälpvisare för HTML-hjälpfiler. Alternativt kan du välja Qt-Assistant för att visa hjälpfiler.',
 'Visning av användargränssnittet på olika språk.',
 'Möjlighet att starta Qt-Designer och Qt-Linguist inifrån eric5.',
 'Möjlighet att kompilera Qt-Designer-formulär, skapa Qt-Linguist-filer och publicera dem inifrån utvecklingsmiljön.'
 ],'*')),
'gfs2-utils':('Global File System 2, filsystemsverktyg',
 wrap('Global File System låter ett kluster av datorer samtidigt komma åt delad lagringsmaskinvara som SAN, iSCSI och nätverksblockenheter. GFS kan användas för att bygga tjänster med hög tillgänglighet utan att en filserver blir en enskild felpunkt.')+P+wrap('Det här paketet innehåller verktyg för att skapa och hantera globala filsystem. GFS självt består av en uppsättning kärnmoduler.')),
'htmldoc-common':('Arkitekturoberoende gemensamma filer för htmldoc',
 wrap('HTMLDOC är ett program för att skriva dokumentation i HTML och skapa indexerade HTML-, PostScript- eller PDF-filer med innehållsförteckningar. Det stöder det mesta av HTML 3.2 och delar av HTML 4.0 samt bilder i formaten GIF, JPEG och PNG.')+P+wrap('Det här paketet innehåller de htmldoc-filer som är gemensamma för alla arkitekturer.')),
}
