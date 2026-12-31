"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libjbibtex-java':('Bibliotek för tolkning och formatering',
 wrap('Bibliotek i Java för att tolka och formatera BibTeX och LaTeX.')),
'libmime-lite-html-perl':('Omvandla HTML-sida till MIME-e-post',
 wrap('Mime::Lite::Html tillhandahåller ett gränssnitt för att skicka meddelanden med stöd för HTML-format och bygger dem åt dig. Det är användbart för att omvandla HTML-sidor till MIME-e-post på följande sätt:')+P+bullets([
 'Hämta sidan med LWP vid behov','Tolka sidan för att hitta inkluderade bilder och objekt (gif, jpg, flash)','Bifoga dem till e-postmeddelandet med rätt rubriker','Inkludera externa CSS- och JavaScript-filer','Ersätt relativa URL:er med absoluta','Bygg MIME-meddelandet med alla delar som hittats'],'*')),
'libpappl1t64':('C-baserat ramverk och bibliotek för att utveckla CUPS Printer Applications',
 wrap('PAPPL är ett enkelt C-baserat ramverk och bibliotek för att utveckla CUPS Printer Applications, som är den rekommenderade ersättningen för skrivardrivrutiner. Det utvecklades särskilt för att stödja LPrint och en framtida Gutenprint Printer Application, men är tillräckligt allmänt för att stödja alla slags skrivare eller drivrutiner som kan användas på skrivbord, servrar och i inbyggda miljöer.')),
'librnd4t64':('Ringdove, biblioteksramverk för 2D-CAD',
 wrap('librnd är ett modulärt biblioteksramverk för 2D-CAD-program. Det tillhandahåller följande inbyggda funktioner:')+'\n'+bullets([
 'Hierarkiska konfigurationsfiler','Flexibelt meny- och snabbtangentssystem','HID-API för CLI- och GUI-gränssnitt','Stöd för rendering av flera lager','Infrastruktur för interaktiva ritverktyg','Infrastruktur för åtgärder','Polygonklippning','Turingkomplett användarskriptning'])+P+
 wrap('Stöds via insticksprogram:')+'\n'+bullets(['CLI- och batchgränssnitt','Gtk4-gränssnitt med GL-hårdvaruaccelererad rendering','Lesstif/Motif-gränssnitt'])),
'libsymbol-global-name-perl':('Modul för att hitta namn och typ för en global variabel',
 wrap('Symbol::Global::Name söker i symboltabellen efter ett element via en referens.')+P+
 wrap('Metoden find() tar en referens och eventuellt ett paketnamn. Den returnerar namnet på den refererade variabeln om den finns i paketet eller underpaketet och är en global variabel.')),
'libtk-pod-perl':('Tk Pod-läsarkomponent med hypertextstöd',
 wrap('Tk::Pod är en enkel Pod-läsare med hypertextstöd i en Toplevel-komponent.')),
'mariadb-plugin-mroonga':('Lagringsmotorn Mroonga för MariaDB-servern',
 wrap('Mroonga (tidigare kallad Groonga Storage Engine) är en lagringsmotor som tillhandahåller snabb fulltextsökning med stöd för CJK genom kolumnlagring.')+'\n'+
 wrap('Det här paketet innehåller insticksprogrammet Mroonga för MariaDB-servern.')),
'mate-sensors-applet-nvidia':('Visa avläsningar från hårdvarusensorer i MATE-panelen (NVIDIA-sensorer)',
 wrap('MATE Sensors Applet är ett panelprogram för MATE som visar avläsningar från hårdvarusensorer, däribland temperaturer, fläkthastigheter och spänningar.')+P+
 wrap('Det här paketet innehåller ett insticksprogram för NVIDIA-grafikkort.')),
'node-cssstyle':('Implementation av objektmodellen CSSStyleDeclaration',
 wrap('CSSStyleDeclaration fungerar ungefär som klassen CSSStyleDeclaration i Nikita Vasilyevs CSSOM.')),
'osslsigncode':('Signaturverktyg för Authenticode',
 wrap('osslsigncode är ett Authenticode-signeringsverktyg för PE-binärfiler (Windows-program, DLL-filer, drivrutiner och så vidare), CAB-arkiv och MSI-installationspaket. Det stöder också tidsstämpling med Authenticode och RFC-3161.')),
'python3-dpath':('Filsystemsliknande sökvägar och sökning för ordböcker',
 wrap('Ett Python-bibliotek för att komma åt och söka i ordböcker via /snedstrecksseparerade/sökvägar, även kallat xpath.')+P+
 wrap('Dpath låter dig använda globbning i en ordbok som om den vore ett filsystem. Du kan ange globbmönster (även kallat bash eglob-syntax, genom viss avancerad användning av fnmatch.fnmatch) för att komma åt ordbokselement och det finns även viss funktionalitet för att filtrera resultaten.')),
'python3-overrides':('Python-dekorator för att verifiera att förväntade överskuggningar består',
 wrap('Tillhandahåller dekoratorn @override som verifierar att en metod som ska åsidosätta en ärvd metod faktiskt gör det. Python saknar en standardmekanism för att garantera att (1) en metod som tidigare åsidosatte en ärvd metod fortsätter att göra det och (2) en metod som tidigare inte åsidosatte en ärvd metod inte gör det nu. Det här paketet gör det möjligt att hantera detta automatiskt.')),
}
