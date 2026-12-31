"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libswtcalendar-java':('Grafisk datumväljare (GUI) för Java med SWT',
 wrap('SWTCalendar är en portning av Kai Toedters JCalendar till Eclipses SWT. Det är en grafisk datumväljare (GUI) för Java som använder SWT som verktygslåda för grafiska gränssnitt. SWTCalendar utformades som en flexibel komponent så att utvecklare kan bädda in en datumväljare i sitt program eller skapa en egen fristående datumväljardialog.')),
'libterm-shellui-perl':('Perl-modul för en fullfjädrad skälliknande kommandoradsmiljö',
 wrap('Term::ShellUI använder historik- och autokompletteringsfunktionerna i Term::ReadLine för att ge användaren ett avancerat kommandoradsgränssnitt. Det försöker göra alla funktioner som man förväntar sig i ett helt interaktivt skal enkla att implementera. Du deklarerar helt enkelt din uppsättning kommandon och låter ShellUI sköta det tunga arbetet.')),
'libtest-nowarnings-perl':('Modul för att kontrollera att tester inte ger några varningar',
 wrap('I allmänhet bör dina tester inte ge några varningar. Den här modulen fångar och lagrar alla varningar. Den lägger automatiskt till ett extra test som körs när skriptet avslutas för att kontrollera att inga varningar förekom. Om det fanns varningar ger testet ”not ok” och diagnostik om var, när och vilken varning det var, inklusive en stackspårning av vad som pågick när den inträffade.')+P+
 wrap('Om några av dina tester ska ge varningar bör du fånga och kontrollera dem med Test::Warn. Då ser Test::NoWarnings dem inte och klagar därför inte.')+P+
 wrap('Testet körs av ett END-block i Test::NoWarnings. Det körs inte när förgrenade barnprocesser avslutas.')),
'lua-posix':('POSIX-bibliotek för Lua',
 wrap('Det här paketet innehåller POSIX-biblioteket för Lua, som omfattar vissa POSIX-funktioner som fork, chmod, wait, sleep och kill.')),
'molequeue':('Skrivbordsintegration av resurser för högpresterande databehandling',
 wrap('MoleQueue är ett skrivbordsprogram för att abstrahera, hantera och samordna körningen av uppgifter både lokalt och på fjärrresurser för beräkning. Användare kan ställa in lokala köer och fjärrköer som beskriver var uppgiften ska köras. Varje kö kan ha program med mallar som underlättar körningen. Indatafiler kan förberedas och utdatafiler hämtas via ett standardgränssnitt. Några höjdpunkter:')+P+bullets([
 'Intuitivt gränssnitt utformat för att vara användbart för hela gemenskapen',
 'Stöd för lokal körning och fjärrschemaläggare (SGE, PBS, SLURM)',
 'Program i systembrickan som hanterar en kö av köer och jobbens livscykel',
 'Enkel, lättviktig kommunikation baserad på JSON-RPC 2.0 över lokala socklar'],'*')),
'neverputt-data':('Datafiler för Neverputt',
 wrap('Neverputt är ett flerspelarspel i minigolf för 1 till 4 spelare som turas om vid samma dator. Banan med 18 hål använder alla de element som utmanar Neverball-spelare, inklusive rörliga plattformar och hinder, teleportörer, ramper och branta kanter. Ett enkelt puttgränssnitt och ett poängsystem för golf har lagts till.')+P+
 wrap('Det här paketet innehåller datafilerna som behövs för att spela Neverputt.')),
'nickle':('Språk för bordsräknare',
 wrap('Nickle är ett språk med kraftfulla programmerings- och skriptfunktioner. Nickle stöder en mängd datatyper, särskilt heltal med godtycklig precision, rationella tal och reella tal med begränsad precision. Indataspråket liknar till viss del C. En del saker i C som är svåra att översätta har utformats annorlunda, vissa designval har gjorts annorlunda och ett mycket litet antal funktioner saknas helt enkelt.')),
'node-fn.name':('Hämta namnet på en angiven funktion',
 wrap('Hämtar namn från funktioner.')+P+
 wrap('Användbart som byggberoende för andra paket. Vanligen för att testa andra Node-paket.')),
'node-ip-address':('Bibliotek för tolkning av IPv4- och IPv6-adresser i Node och webbläsaren',
 wrap('ip-address är ett bibliotek för att validera och bearbeta IPv4- och IPv6-adresser i JavaScript.')+P+
 bullets([
 'Tolkning av alla IPv6-notationer',
 'Tolkning av IPv6-adresser och portar från URL:er med Address6.fromURL(url)',
 'Giltighetskontroll',
 'Avkodning av Teredo-information i en adress',
 'Kontroll av om en adress är ett giltigt undernät till en annan',
 'Kontroll av vilka särskilda egenskaper en adress har (multicast-prefix, prefix för unik lokal adress osv.)',
 'Antal undernät av en viss storlek i en angiven adress',
 'Visningsmetoder:',
 'Hexadecimalt, binärt och decimalt',
 'Kanonisk form',
 'Korrekt form',
 'IPv4-kompatibel (t.ex. ::ffff:192.168.0.1)',
 'Fungerar i Node och webbläsaren (med browserify)',
 'Cirka 1 600 testfall'],'*')),
'openpace':('Kryptografiskt bibliotek för EAC version 2 (verktyg)',
 wrap('OpenPACE implementerar Extended Access Control (EAC) version 2 enligt specifikationen BSI TR-03110. OpenPACE stöder följande protokoll:')+P+
 bullets(['Password Authenticated Connection Establishment (PACE)','Terminal Authentication (TA)','Chip Authentication (CA)'],'*')+P+
 wrap('OpenPACE stöder också kortverifierbara certifikat (CV-certifikat) och signeringsförfrågningar samt lättanvända omslag för att använda de etablerade säkra kanalerna.')+P+
 wrap('OpenPACE stöder alla varianter av PACE (DH/ECDH, GM/IM), TA (RSASSA-PKCS1-v1_5/RSASSA-PSS/ECDSA), CA (DH/ECDH) och alla standardiserade domänparametrar (GFP/ECP).')),
'pan':('Nyhetsläsare baserad på GTK3 som liknar Forte Agent',
 wrap('Pan är en nyhetsläsare löst baserad på Agent och Gravity som försöker vara trevlig att använda för såväl nya som avancerade användare. Den har alla typiska funktioner som finns i nyhetsläsare och stöder även läsning av nyheter offline, avancerad filtrering, flera anslutningar och en rad extrafunktioner för vana användare och entusiaster av alt.binaries.')),
}
