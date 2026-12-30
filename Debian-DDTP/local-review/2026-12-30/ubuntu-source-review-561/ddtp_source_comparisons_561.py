"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libdbicx-sugar-perl':('Syntaktiskt socker för DBIx::Class',
 wrap('DBICx::Sugar tillhandahåller lite syntaktiskt socker för dina DBIx::Class-program.')+P+
 wrap('DBIx::Class är en mappare från SQL till objektorienterade objekt med ett objekt-API inspirerat av Class::DBI och ett resultset-API som möjliggör abstrakt inkapsling av databasoperationer.')),
'libglc0':('QuesoGLC-implementation av OpenGL Character Renderer (GLC)',
 wrap('OpenGL Character Renderer (GLC) är en tillståndsmaskin som tillhandahåller teckenrendering för OpenGL-program via ett programmeringsgränssnitt (API).')+P+
 wrap('Det här paketet innehåller biblioteket QuesoGLC OpenGL Character Renderer.')),
'libhtml-truncate-perl':('Perl-modul för att korta av HTML efter procent eller antal tecken',
 wrap('När man arbetar med text vill man ofta korta av strängar så att de passar i ett visst sammanhang. En meny kanske bara är 100px bred och du vill undvika radbrytning, så du kortar av texten vid ungefär 15–30 tecken beroende på önskemål och teckensnittets storlek. Detta är enkelt med oformaterad text och substr, men med HTML är det svårare eftersom blanktecknens betydelse varierar och öppna taggar som inte stängs korrekt förstör dokumentets välformade struktur och kan fördärva hela layouten.')+P+
 wrap('HTML::Truncate försöker ta hänsyn till dessa två problem genom att fylla ut avkortningen med hänsyn till blanktecken och entiteter och stänga alla taggar som fortfarande är öppna där texten kortas av.')),
'libmodule-bundled-files-perl':('Perl-modul för åtkomst till filer som medföljer din modul',
 wrap('Module::Bundled::Files tillhandahåller en enkel metod för att komma åt filer som behöver följa med en modul.')),
'libnginx-mod-http-js':('JavaScript-modul för HTTP i Nginx',
 wrap('Den här modulen utökar Nginx med konfigurationsdirektiv som gör det möjligt att köra en delmängd av språket ECMAScript 5.1 (och senare utökningar). Den har integrering med')+'\n'+
 bullets(['filter för svarskroppar','innehållshanterare för platser','variabler för http, server och location'])),
'libproc-pid-file-perl':('Perl-modul för att hantera process-id-filer',
 wrap('Proc::PID::File är användbar för dem som skriver demoner och andra processer som behöver veta om andra instanser redan körs. Modulen gör detta med pid-filer av Unix-typ.')),
'libsnakeyaml-engine-java':('Tolk och utmatningsverktyg för kärnan i YAML 1.2 för Java',
 wrap('YAML är ett serialiseringsformat för data som utformats för att vara lättläst för människor och fungera med skriptspråk.')+P+
 wrap('SnakeYAML Engine är en YAML 1.2-processor för Javas virtuella maskin version 8 och senare.')),
'libstruct-dumb-perl':('Modul för att skapa enkla, lätta postliknande strukturer',
 wrap('Struct::Dumb skapar postliknande strukturtyper, liknande nyckelordet struct i C, C++ eller C#, eller Record i Pascal. När modulen anropas skapas en konstruktionsfunktion som returnerar nya objektreferenser med de angivna fältvärdena. Referenserna svarar alla på lvalue-metoder som läser eller ändrar de lagrade värdena.')+P+
 wrap('Avsikten är uttryckligen att detta inte ska vara en objektklass. Den kan inte ärvas. Du kan inte lägga till metoder, roller, mixins, metaklasser, egenskaper, horn eller vad som nu är på modet den här veckan.')+P+
 wrap('Å andra sidan är den mycket liten, skapar resurssnåla strukturer som bygger på arrayer och använder inget utanför kärnan. Den är helt enkelt tänkt som ett något trevligare sätt att lagra datastrukturer där man annars kunde frestas att missbruka en hash, med tillhörande risk för stavfel i nyckelnamnen. Konstruktören ger ett fel om antalet argument är fel, liksom försök att hänvisa till fält som inte finns.')),
'libtext-password-pronounceable-perl':('Perl-modul för att skapa uttalbara lösenord',
 wrap('Text::Password::Pronounceable skapar uttalbara lösenord baserade på D Edwards engelska digrafer. Den kan snabbt och enkelt skapa lösenord med en längd inom ett angivet intervall och är därför användbar i många tillämpningar som kräver säkra och minnesvärda lösenord.')),
'lprint':('Etikettskrivare',
 wrap('LPrint tillhandahåller utskrift för en rad vanliga etikett- och kvittoskrivare anslutna via nätverk eller USB. Funktionerna omfattar:')+P+
 bullets([
 'En enda körbar fil hanterar utskriftsköer, status och serverfunktioner',
 'Stöd för flera skrivare',
 'Varje skrivare tillhandahåller en IPP Everywhere™-utskriftstjänst och är kompatibel med den drivrutinsfria utskriften i klienter för iOS, macOS och Linux',
 'Varje skrivare kan stödja alternativ som etikettlägen, avrivningsförskjutning, mediespårning, förskjutning av mediets överkant, utskriftsmörkhet, upplösning, rullval och hastighet',
 'Varje skrivare kan skriva ut filer i formaten ”raw”, Apple/PWG Raster och/eller PNG',
 'Varje skrivare återhämtar sig automatiskt från problem med slut på medier, strömavbrott och frånkopplade eller trasiga kablar'],'*')),
'magnus':('Mycket enkel skärmförstorare',
 wrap('Magnus är ett enkelt förstoringsglas för skärmen. Det integreras smidigt med X11-skrivbord som MATE eller Xfce (och troligen även andra som inte nämns här).')+P+
 wrap('Synskadade användare kan ha nytta av verktyget för att förstora vissa skärmområden och därmed göra typsnitt, ikoner och andra data lättare att läsa och se.')),
'neverball-common':('Datafiler för Neverball och Neverputt',
 wrap('Motorn i spelet Neverball, där spelaren lutar golvet, används också av dess avknoppning, ett minigolfspel som kallas Neverputt.')+P+
 wrap('Det här paketet innehåller de datafiler som delas av Neverball och Neverputt.')),
}
