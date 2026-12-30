"""Locally compared editor, toolkit and desktop descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets
REVIEW={
 'elpa-php-mode':('PHP-läge för GNU Emacs',
  wrap('Det här projektet uppdaterar PHP Mode för GNU Emacs med funktioner som gör det enklare att använda med PHP 5.4 och senare. Web Mode bör användas framför PHP Mode för PHP-skript som innehåller HTML och andra märkspråk. Stöd finns för:')+
  '\n'+bullets([
   'Markering av nyckelord, alla officiella magiska och fördefinierade PHP-konstanter, PHPDoc-taggar och annoteringar samt användardefinierade listor över vanliga konstanter.',
   'Imenu-listor för traits, gränssnitt, namnrymder och anonyma funktioner.',
   'Syntaxmarkering, inklusive färgläggning av namnrymder.',
   "Kedjade metodanrop som justerar anrop över flera rader med operatorn '->' som ankare.",
   'Snyggare formatering av arrayer och nästlade funktionsanrop.',
   'Löpande syntaxkontroll via Flycheck eller Flymake.',
   'Sökning i PHP-dokumentationen med tangenten vid markören.',
   'Körning av PHP-regioner. Utdata visas i bufferten *PHP*.',
   'Flera kodstilar. Utöver standardstilen stöds Drupal, WordPress, Symfony2 och PEAR/PSR-2.',
   'Amaka. PHP Mode aktiveras när byggskript redigeras.',
   'Större delen av PSR-5: PHPDoc (utkast).'],'*')),
 'x2goclient':('X2Go-klientprogram (Qt5)',
  wrap('X2Go är en serverbaserad datormiljö med')+'\n'+bullets([
   'återupptagning av sessioner','stöd för låg bandbredd','stöd för sessionsförmedling',
   'stöd för montering av masslagring på klienten','stöd för utskrift på klienten',
   'ljudstöd','autentisering med smartkort och USB-minne'])+
  '\n .\n'+wrap('X2Go Client är en grafisk klient (Qt5) för X2Go-systemet. Med den kan du ansluta till pågående sessioner och starta nya sessioner.')),
 'openshot-qt':('Skapa och redigera videor och filmer',
  wrap('OpenShot Video Editor är en fri videoredigerare med öppen källkod för icke-linjär redigering. Den kan skapa och redigera videor och filmer i många vanliga video-, ljud- och bildformat. Skapa videor för YouTube, Flickr, Vimeo, Metacafe, iPod, Xbox och många andra vanliga format!')+
  '\n .\n'+wrap('Funktioner omfattar:')+'\n'+bullets([
   'Flera spår (lager)','Komposition, bildöverlägg och vattenstämplar',
   'Stöd för bildsekvenser (rotoskopi)','Nyckelbildsanimering',
   'Video- och ljudeffekter (kromanyckling)','Övergångar (luminans och masker)',
   '3D-animering (titlar och fysiksimuleringar)','Kromanyckling (grön och blå skärm)',
   'Omkodning (konvertera videokodningar)','Uppladdning av videor (stöd för YouTube och Vimeo)'],'*')),
 'nocache':('Undvik eller minimera filsystemscachning för ett program',
  paras('`nocache` försöker minimera ett programs påverkan på Linux filsystemscache.',
        'Användningsfall är säkerhetskopieringsprocesser som inte bör påverka cachens nuvarande tillstånd.',
        'Paketet tillhandahåller också följande verktyg:')+'\n'+bullets([
   '`cachedel`: töm sidcachen för en fil',
   '`cachestats`: skriv ut antalet cachade respektive icke cachade sidor för en fil'],'*')),
 'wabt':('Binärverktyg för WebAssembly',
  wrap('WABT (uttalas ”wabbit”) är en uppsättning verktyg för WebAssembly, däribland:')+'\n .\n'+bullets([
   'wat2wasm: översätt WebAssemblys textformat till binärformatet',
   'wasm2wat: gör det omvända och översätt binärformatet till textformatet (även kallat .wat)',
   'wasm-objdump: skriv ut information om en wasm-binär, liknande objdump.',
   'wasm-interp: avkoda och kör en binär WebAssembly-fil med en stackbaserad tolk',
   'wat-desugar: tolka .wat-text i de former som specifikationens tolk stöder (s-uttryck, platt syntax eller en blandning) och skriv ut kanoniskt platt format',
   'wasm2c: konvertera en binär WebAssembly-fil till C-källkod och en huvudfil'],'*')+
  '\n .\n'+wrap('Verktygen är avsedda att användas i, eller för utveckling av, verktygskedjor och andra system som vill bearbeta WebAssembly-filer. Till skillnad från WebAssemblys specifikationstolk, som är skriven för att vara så enkel, deklarativ och specifikationsnära som möjligt, är de skrivna i C/C++ och utformade för enkel integrering i andra system. Till skillnad från Binaryen syftar verktygen inte till att erbjuda en optimeringsplattform eller ett högnivåkompilatormål. Målet är fullständig trohet mot och överensstämmelse med specifikationen, exempelvis 1:1-rundresor utan ändringar av instruktioner.')),
 'ejabberd':('Utökningsbar realtidsplattform (XMPP-server, MQTT-mäklare och SIP-tjänst)',
  wrap('ejabberd är en Jabber/XMPP-, MQTT- och SIP-server skriven i Erlang med följande funktioner:')+'\n'+bullets([
   'Distribuerad drift med lastbalansering i ett kluster',
   'Feltolerant replikering och lagring av databasen på flera noder, så att noder kan läggas till eller ersättas under drift',
   'Virtuell värdtjänst (flera virtuella domäner kan betjänas av en enda ejabberd-instans)',
   'Följsamhet till XMPP','Följsamhet till MQTT 5','SIP-tjänst','Webbaserad administration',
   'Stöd för SSL/TLS','Konferenser via Multi-User Chat',
   'Jabber-användarkatalog baserad på användarnas vCard-poster',
   'Tjänsteidentifiering','Gemensam kontaktlista'],'*')),
}
