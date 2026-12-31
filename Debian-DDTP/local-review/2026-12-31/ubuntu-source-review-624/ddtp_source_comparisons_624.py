"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libfilter-signatures-perl':('Kompatibilitetslager för underrutinssignaturer',
 wrap('Filter::signatures implementerar ett bakåtkompatibilitetslager för formella Perl-underrutinssignaturer som infördes i Perls kärna med Perl 5.20.')),
'libfrontier-rpc-perl':('Perl-modul för RPC-anrop med XML-förfrågningar',
 wrap('Frontier::RPC implementerar UserLand Softwares XML-RPC (Remote Procedure Calls using Extensible Markup Language). Frontier::RPC innehåller både en klientmodul för att göra förfrågningar till en server och en demonmodul för att implementera servrar. Frontier::RPC använder meddelanden i RPC2-format.')),
'libhtml-formatexternal-perl':('Formatering av HTML till text med externa program',
 wrap('HTML::FormatExternal är en samling formateringsmoduler som omvandlar HTML till oformaterad text med externa program som elinks, html2text, links, lynx och w3m.')+P+
 wrap('Programmeringsgränssnittet är kompatibelt med HTML::FormatText och HTML::FormatText::WithLinks, så du kan ganska enkelt byta hur du vill att formateringen ska utföras.')),
'libio-tiecombine-perl':('Perl-modul för att samla utdata via valfri typ av bunden variabel',
 wrap('IO::TieCombine är en modul som kan samla utdata i separata men kombinerbara namngivna ”platser” (utdatabuffertar). Den tillhandahåller metoder som binder skalärer, referenser, filhandtag eller återanropsfunktioner till specifika platser. Det gör det till exempel möjligt att samla både text som skrivs till ett filhandtag och text som läggs till en skalär på samma ställe, utan att funktionen som skriver eller lägger till känner till sambandet eller platsens namn.')),
'libjameica-datasource-java':('Objektrelationell mappare för Jameica – Java-bibliotek',
 wrap('Bibliotek för objektrelationell mappning för bankprogrammet Jameica.')),
'libjs-mootools':('Kompakt JavaScript-ramverk',
 wrap('MooTools är ett kompakt, modulärt och objektorienterat JavaScript-ramverk utformat för JavaScript-utvecklare på medelnivå till avancerad nivå. Det låter dig skriva kraftfull, flexibel och webbläsaroberoende kod med sitt eleganta, väldokumenterade och enhetliga API.')),
'liblinux-lvm-perl':('Perl-modul för åtkomst till LVM-statusinformation',
 wrap('Linux::LVM tolkar utdata från vgdisplay, pvdisplay och lvdisplay och gör dem tillgängliga som en Perl-hash.')),
'libmckoisqldb-java':('Mckoi SQL-databas (MckoiSQLDB)',
 wrap('Ett fullständigt SQL-databassystem med JDBC-drivrutin som kan bäddas in i ett Java-program eller köras som en fristående server med klienter som ansluter via TCP/IP.')),
'libpam-ssh-agent-auth':('PAM-autentisering via vidarebefordrad ssh-agent',
 wrap('pam_ssh_agent_auth är en PAM-modul som tillåter PAM-autentisering via din nyckelring i en vidarebefordrad ssh-agent.')+P+
 wrap('Modulen kan användas för att tillhandahålla autentisering för allt som körs lokalt och stöder PAM. Den skrevs särskilt för att möjliggöra autentisering för sudo utan lösenordsinmatning och har också visat sig användbar för su som ett alternativ till wheel.')),
'librnd4-pixmap':('Importera och exportera punktbilder',
 wrap('Stöd på låg nivå för insticksmoduler för export till png/jpeg/gif och import av punktbildsobjekt på låg nivå med libgd.')),
'libsfark0':('Bibliotek för dekomprimering av sfArk-ljudfonter',
 wrap('sfArk är ett förlustfritt ljudkomprimeringsformat optimerat för SoundFont-filer. Det här biblioteket kan dekomprimera sådana filer till .sf SoundFont-filer.')+P+
 wrap('Endast sfArk V2+-filer stöds av det här biblioteket.')),
'libsignon-glib2':('GLib-bibliotek för hantering av SSO-inloggningsuppgifter',
 wrap('Det här är i praktiken en GLib-bindning för D-Bus-API:et som tillhandahålls av signond. Det ingår i accounts-sso-projektet.')),
}
