"""Locally compared Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'hardening-runtime': ('Konfigurationsfiler för härdning vid körning',
  wrap('Paketet innehåller konfigurationsfiler som ska förbättra härdningen av en standardinstallation av Debian vid körning. Det använder inställningar som rekommenderas av Linux kärnprojekt för självskydd.')+
  P+wrap('Det stöder:')+N+bullets(['Linux-kommandoraden vid användning av grub','sysctl'],'*')+
  P+wrap('Vissa alternativ påverkar prestanda eller användbarhet. Användare uppmanas att anpassa konfigurationsfilerna enligt README.Debian till det egna systemet.')),
 'libex-monkeypatched-perl': ('Experimentellt API för säker monkey-patchning',
  wrap('Termen ”monkey-patchning” beskriver hur man lägger till metoder i en klass vars implementation man inte styr över. Om det görs utan försiktighet är det farligt. Problemet uppstår när:')+N+bullets([
   'Du lägger till en metod i en klass',
   'En nyare version av den patchade klassen lägger till en annan metod med samma namn',
   'Klassen använder den nya metoden i någon annan del av sin egen implementation'],'*')+
  P+wrap('ex::monkeypatched låter dig göra den här typen av monkey-patchning säkert. Innan en metod läggs till i målklassen kontrollerar det om klassen redan har en metod med samma namn. Om det hittar en sådan metod kastar det ett undantag vid kompileringen av koden som lägger till metoden.')+
  P+wrap('Se <http://aaroncrane.co.uk/talks/monkey_patching_subclassing/> för mer information.')),
 'python3-proton-vpn-local-agent': ('Lokal Proton VPN-agent för anslutningshantering',
  wrap('Local-agent-rs är ett ProtonVPN-projekt som tillhandahåller ett Rust-bibliotek för kommunikation med ProtonVPN:s LocalAgent. Syftet är att främja effektivitet och säkerhet vid integrering av ProtonVPN-funktioner i olika klienter.')+
  P+wrap('Det ansvarar för:')+N+
  '  - Kommunikation med ProtonVPN:'+N+
  '    - Hanterar anslutningen mellan ProtonVPN-klienten och ProtonVPN-servrar.'+N+
  '    - Hanterar autentisering, nyckel- och certifikatutbyte samt andra'+N+
  '      åtgärder som krävs för att upprätta en säker anslutning.'+N+
  '  - Python-bindningar:'+N+
  '    - Innehåller Python-bindningar för Rust-biblioteket så att Rust-kod kan'+N+
  '      användas i Python-program.'+N+
  '    - Integrerar LocalAgent-funktioner i ProtonVPN-klienter skrivna i'+N+
  '      Python.'),
 'mugshot': ('Resurssnålt program för användarkonfiguration',
  wrap('Mugshot är ett resurssnålt verktyg för användarkonfiguration som gör det enkelt att uppdatera personuppgifter. Det omfattar:')+N+bullets([
   'Linux-profilbild: ~/.face','Användaruppgifter lagrade i /etc/passwd (används av finger)',
   'Pidgin-kompisikon','Användaruppgifter i LibreOffice'],'*')),
 'php-db': ('Abstraktionslager för databaser',
  wrap('DB är ett abstraktionslager för databaser som tillhandahåller:')+N+bullets([
   'Ett fråge-API i objektorienterad stil',
   'Portabilitetsfunktioner som gör att program skrivna för ett DBMS fungerar med andra DBMS',
   'Ett DSN-format (data source name) för att ange databasservrar',
   'Emulering av prepare/execute (bind) för databaser som saknar inbyggt stöd',
   'Ett resultatobjekt för varje frågesvar','Portabla felkoder','Emulering av sekvenser',
   'Sekventiell och icke-sekventiell hämtning av rader samt bulkhämtning',
   'Formatering av hämtade rader som associativa arrayer, ordnade arrayer eller objekt',
   'Stöd för radbegränsning','Stöd för transaktioner','Gränssnitt för tabellinformation',
   'API-dokumentation i DocBook och phpDocumentor'],'*')+
  P+wrap('DB bygger på PHP:s befintliga databastillägg.')+
  P+wrap('Drivrutiner för följande tillägg klarar hela testsviten och är utbytbara när alla portabilitetsalternativ i DB är aktiverade:')+
  P+wrap('fbsql, ibase, informix, msql, mssql, mysql, mysqli, oci8, odbc, pgsql, sqlite och sybase.')+
  P+wrap('Det finns också en drivrutin för dbase-tillägget, men den kan inte användas utbytbart eftersom dbase saknar många vanliga DBMS-funktioner.')+
  P+wrap('DB är kompatibelt med PHP 5 och PHP 8.')),
 'python3-ntlm-auth': ('Python-bibliotek för NTLM på låg nivå',
  wrap('Biblioteket hanterar detaljerna på låg nivå för NTLM-autentisering vid autentisering mot en tjänst som använder NTLM. Det skapar och tolkar de 3 olika meddelandetyperna i rätt ordning och producerar ett base64-kodat värde som kan bifogas HTTP-huvudet.')+
  P+wrap('Målet är att ge fullständigt NTLM-stöd, inklusive signering och försegling av meddelanden samt stöd för MIC för meddelandeintegritet och möjlighet att anpassa och begränsa meddelandena som skickas.')),
 'libcgi-compile-perl': ('Modul för att kompilera .cgi-skript till kodreferenser',
  wrap('CGI::Compile är ett verktyg för att kompilera CGI-skript till en kodreferens som kan köras många gånger i sitt eget namnrymd, förutsatt att skriptet är redo för en beständig miljö.')+
  P+wrap('NOTE: Läs för bästa resultat in CGI::Compile före alla moduler som dina CGI-skript använder.')+
  P+wrap('Tillsammans med CGI::Emulate::PSGI kan ditt CGI-skript omvandlas till ett beständigt PSGI-program.')),
 'libdebian-source-perl': ('Samling Perl-moduler för hantering av Debian-källkodspaket',
  wrap('Den här samlingen Perl-moduler utvecklades ursprungligen som stöd för dh-make-perl, men kan även vara användbar för andra verktyg som behöver hantera (uppackade) Debian-källkodspaket. Följande moduler ingår för närvarande:')+
  P+bullets(['Debian::Control','Debian::Control::Stanza','Debian::Control::Stanza::Binary',
   'Debian::Control::Stanza::CommaSeparated','Debian::Control::Stanza::Source',
   'Debian::Dependencies','Debian::Dependency','Debian::DpkgLists','Debian::Rules',
   'Debian::WNPP::Bug','Debian::WNPP::Query'],'*')),
 'libgd-graph-perl': ('Modul för diagramritning i Perl 5',
  wrap('GD::Graph är en Perl 5-modul för att skapa diagram med modulen GD. Följande klasser för diagram med axlar definieras:')+N+bullets([
   'GD::Graph::lines: skapa ett linjediagram',
   'GD::Graph::bars: skapa ett stapeldiagram',
   'GD::Graph::points: skapa ett diagram som visar data som punkter',
   'GD::Graph::linespoints: kombinera linjer och punkter',
   'GD::Graph::area: skapa ett diagram som visar data som ytor under en linje',
   'GD::Graph::mixed: skapa ett blandat diagram med valfri kombination av ovanstående. Det är för närvarande ganska begränsat. Vissa alternativ för de enskilda diagramtyperna fungerar inte särskilt bra tillsammans. Flera stapeldiagram i ett blandat diagram visas inte särskilt snyggt.',
   'GD::Graph::pie: skapa ett cirkeldiagram'],'*')),
 'python3-cssutils': ('Tolk och byggare för CSS i Python 3',
  wrap('Python 3-paket för att tolka och bygga CSS (Cascading Style Sheets). Endast DOM, inga renderingsfunktioner! Det bygger på och implementerar delvis följande specifikationer:')+
  P+bullets(['CSS 2.1 och CSS 2.1 Errata','CSS3 Module: Syntax','DOM Level 2 Style CSS',
   'DOM Level 2 Style Stylesheets','CSSOM','MediaQueries','Namespaces','Selectors'],'*')),
}
