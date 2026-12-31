"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'pagekite':('Gör servrar på localhost offentligt åtkomliga',
 wrap('PageKite är ett system för att köra offentligt åtkomliga servrar, vanligen webbservrar, på datorer utan direkt anslutning till internet, exempelvis mobila enheter eller datorer bakom restriktiva brandväggar. PageKite hanterar NAT, brandväggar och IP-adressbegränsningar genom att kombinera tunnlar och omvända proxyservrar.')+P+
 wrap('Protokoll med inbyggt stöd är HTTP och HTTPS. Protokoll med delvis stöd är IRC och Finger.')+P+
 wrap('Alla andra TCP-baserade tjänster, inklusive SSH och VNC, kan också göras åtkomliga för klienter som stöder HTTP-proxyservrar.')),
'phototonic':('Bildvisare och bildorganiserare',
 wrap('Phototonic är en bildvisare och bildorganiserare för Linux, skriven i C++ och Qt5.')+P+
 wrap('Funktioner:')+'\n'+bullets([
 'Litet och smidigt med ett tydligt användargränssnitt','Beroende av ingen skrivbordsmiljö',
 'Stöder flera anpassade miniatyrbildslayouter','Läser in miniatyrbilder och bläddrar bland bilder rekursivt i ett katalogträd',
 'Dynamisk inläsning av miniatyrbilder möjliggör snabb bläddring i mycket stora kataloger',
 'Filtrera miniatyrbilder efter namn','Bildnavigering och filhantering','Bildspel',
 'Omvandlingar som rotation, vändning, beskärning, spegling och skalning',
 'Justera ljusstyrka, mättnad, nyans och kontrast',
 'Behåll omvandlingar, zoom och färger när du bläddrar mellan flera bilder',
 'Omfattande alternativ för automatisk och manuell zoom',
 'Bildformat: BMP, GIF, ICO, JPEG, MNG, PBM, PGM, PNG, PPM, TGA, XBM, XPM och SVG; SVGZ och TIFF med insticksprogram',
 'Stöd för GIF-animationer','Anpassning av kortkommandon och musbeteende',
 'Läs in bildfiler eller kataloger från kommandoraden','Öppna bilder med externa program'])),
'php-codecoverage':('Insamling, bearbetning och rendering för kodtäckning',
 wrap('Bibliotek som tillhandahåller funktioner för att samla in, bearbeta och rendera information om kodtäckning i PHP.')+P+
 wrap('Det här paketet ingår i PHPUnit, en svit för enhetstester i PHP, utformad efter testramverket xUnit som skapades av Kent Beck och Erich Gamma.')),
'php-phar-io-manifest':('Läs information från phar.io-manifest i ett PHP-arkiv (Phar)',
 wrap('Det här biblioteket gör det möjligt att tolka information från en Phar-manifestfil.')),
'php-phar-io-version':('Hantera versionsinformation och versionsvillkor',
 wrap('Det här biblioteket gör det möjligt att tolka versionsvillkor och kontrollera att enskilda versioner uppfyller dem. Det hanterar både caret- och tildeoperatorerna.')),
'python3-catkin-pkg':('Makron för byggsystem på låg nivå för Robot OS – Python 3-modul',
 wrap('Det här paketet ingår i Robot OS (ROS). Det är ett bibliotek för att hämta information om catkin-paket. Catkin innehåller CMake-makron som är användbara för att utveckla ROS-relaterade system. ROS tillhandahåller bibliotek och verktyg som hjälper utvecklare att skapa robotprogram.')+P+
 wrap('Det här paketet är en Python 3-modul som behövs för att använda Catkin.')),
'python3-irodsclient':('Klient-API för iRODS',
 wrap('iRODS är ett distribuerat system för datahantering med öppen källkod. Det här är ett klient-API implementerat i Python 3.')),
'python3-pyfaidx':('Effektiv slumpmässig åtkomst till FASTA-undersekvenser för Python 3',
 wrap('Samtools tillhandahåller en funktion ”faidx” (FAsta InDeX) som skapar en liten platt indexfil ”.fai” som ger snabb slumpmässig åtkomst till valfri undersekvens i den indexerade FASTA-filen samtidigt som mycket lite av filen läses in i minnet. Den här modulen implementerar klasser i ren Python för indexering, hämtning och ändring på plats av FASTA-filer med ett index kompatibelt med samtools. Modulen pyfaidx är API-kompatibel med pygr-modulen seqdb. Ett kommandoradsskript ”faidx” installeras tillsammans med pyfaidx och underlättar komplex bearbetning av FASTA-filer utan programmeringskunskaper.')+P+
 wrap('Det här paketet tillhandahåller Python 3-modulerna för åtkomst till FASTA-filer.')),
'python3-pymeeus':('Python-implementation av Jean Meeus astronomiska rutiner',
 wrap('PyMeeus är en Python-implementation av de astronomiska algoritmer som beskrivs i den klassiska boken ”Astronomical Algorithms, 2nd Edition, Willmann-Bell Inc. (1998)” av Jean Meeus.')+P+
 wrap('Det finns andra utmärkta astronomibibliotek. Om du söker hög precision och hastighet kan du exempelvis titta på libnova. För en samling Python-moduler riktade till yrkesastronomer kan du titta på Astropy. PyMeeus fördelar är dess enkelhet, att det är lätt att använda, läsa och installera (det har mycket få beroenden) samt riklig dokumentation.')),
'python3-tinyhtml5':('Liten HTML5-tolk',
 wrap('tinyhtml5 är en HTML5-tolk som omvandlar ett eventuellt felaktigt HTML-dokument till ett ElementTree-träd.')+P+
 wrap('tinyhtml5 är en förenklad och moderniserad version av html5lib med följande huvudsakliga skillnader:')+'\n'+bullets([
 'Det är enbart en HTML-tolk som ger ett träd motsvarande en angiven HTML-sträng eller fil.',
 'Det publika API:et är bara funktionen tinyhtml5.parse(), som utöver HTML-strängar och fildeskriptorer accepterar filnamnssträngar och pathlib.Path.',
 'Det enda utdataformat som stöds är ElementTree.',
 'Trädgenomgångar, adaptrar och filter stöds inte.',
 'Tester ingår.',
 'Kodens interna delar har städats upp, förenklats och moderniserats.'])+'\n'+
 wrap('Dessa skillnader gör tinyhtml5 lättare att underhålla än det ursprungliga html5lib.')),
'python3.14-gdbm':('Stöd för GNU dbm-databaser i Python (v3.14)',
 wrap('Modul för GNU dbm-databaser i Python. Installera den om du vill skapa eller läsa GNU dbm-databasfiler med Python.')),
'ruby-html-pipeline':('Filter och hjälpfunktioner för GitHubs HTML-bearbetning',
 wrap('Hjälpfunktioner för att bearbeta innehåll genom en kedja av filter. Den här modulen innehåller ett litet ramverk för att definiera DOM-baserade innehållsfilter och tillämpa dem på innehåll som användaren tillhandahåller.')),
}
