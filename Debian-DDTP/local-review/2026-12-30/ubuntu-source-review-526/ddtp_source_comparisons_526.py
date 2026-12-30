"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
import textwrap
P='\n .\n'
REVIEW={
'libmoosex-types-common-perl':('Modul med vanliga typbegränsningar för Moose',
 wrap('MooseX::Types::Common är en Perl-modul som innehåller en uppsättning vanliga typbegränsningar som inte ingår i Moose som standard. Den har i synnerhet typbegränsningar för strängar och tal.')),
'libmysql-ocaml-dev':('OCaml-bindningar för MySQL (utvecklingspaket)',
 wrap('Det här OCaml-biblioteket ger ett gränssnitt till MySQL:s C-bibliotek. Det kan användas för att komma åt och ändra MySQL-databaser från OCaml-program.')+P+
 wrap('Det här paketet innehåller allt som behövs för att utveckla program med OCaml MySQL.')),
'libpam-ssh':('Autentisering med SSH-nycklar',
 wrap('Den här modulen för pluggbar autentisering (PAM) tillhandahåller gemensam inloggning med nycklar för secure shell (SSH):')+'\n'+
 textwrap.fill('vid autentisering anger användaren en SSH-lösenfras och autentiseras om lösenfrasen lyckas dekryptera användarens privata SSH-nycklar;',79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False)+'\n'+
 textwrap.fill('under sessionsfasen startas en ssh-agent-process och de dekrypterade nycklarna läggs till, så att användaren kan ansluta med SSH till andra värdar som godtar nyckelautentisering utan att ange fler lösenord under hela sessionen.',79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False)+P+
 wrap('Nyare versioner av OpenSSH har medfört `Important`-samexistensproblem mellan libpam-ssh och sshd, samtidigt som libpam-ssh inte längre stöds av uppströmsprojektet. Av dessa skäl uppmanar paketets underhållare starkt till att överväga alternativ.')),
'libpdf-reuse-perl':('Återanvänd och massproducera PDF-dokument',
 wrap('PDF::Reuse kan användas när du vill massproducera liknande men inte identiska PDF-dokument och återanvända mallar, JavaScript och vissa andra komponenter. Det är funktionellt för att vara snabbt och ge dina program kapacitet att vid behov producera många sidor per sekund och mycket stora PDF-dokument.')+P+
 wrap('Modulen skapar PDF-1.4-filer. Vissa funktioner i PDF-1.5, som ”object streams” och ”cross reference streams”, stöds men bara på experimentell nivå. Mer testning behövs. Om du får problem med ett nytt dokument från Acrobat 6 eller 7, försök först spara eller återskapa det som ett PDF-1.4-dokument innan du använder det tillsammans med modulen.')),
'libsession-token-perl':('Säker, effektiv och enkel generering av slumpmässiga sessionstoken',
 wrap('Session::Token tillhandahåller ett säkert, effektivt och enkelt gränssnitt för att skapa sessionstoken, koder för lösenordsåterställning, tillfälliga lösenord, slumpmässiga identifierare och annat du kan tänka dig.')+P+
 wrap('Modulen är en av de rekommenderade lösenordsgeneratorerna i jämförelsen som utfördes av Neil Bowers (http://neilb.org/reviews/passwords.html) och beskrivs som ”mycket snabb och tar generering av slumptal på stort allvar”.')),
'libxstr-ocaml-dev':('OCaml-bibliotek för vanliga strängoperationer',
 wrap('xstr är ett OCaml-bibliotek för strängoperationer.')+P+
 wrap('Det här paketet implementerar vanliga strängoperationer för sökning, ersättning, uppdelning och matchning. Det är oberoende av biblioteket Str och kan ersätta Str i många fall. Till skillnad från Str är xstr trådsäkert. xstr implementerar inte reguljära uttryck i allmänhet utan en viktig delmängd. Vissa operationer i xstr är lika snabba som i Str. Om strängen är liten är xstr ofta snabbare än Str. Om strängen är stor är xstr upp till hälften så snabbt som Str.')),
'magicrescue':('Återställ filer genom att söka efter magiska byte',
 wrap('Magic Rescue söker igenom en blockenhet efter filtyper som det vet hur man återställer och anropar ett externt program för att extrahera dem. Det söker efter ”magiska byte” (filmönster) i filinnehållet och kan därför användas både för att återställa raderade filer och för att återställa en skadad enhet eller partition. Så länge fildata finns kvar kommer det att hitta dem.')+P+
 wrap("Magic Rescue använder filer som kallas 'recipes'. De innehåller strängar och kommandon för att identifiera och extrahera data från enheter eller forensiska avbildningar. Du kan skriva egna sådana filer. För närvarande finns följande: avi, canon-cr2, elf, flac, gpl, gzip, jpeg-exif, jpeg-jfif, mbox, mbox-mozilla-inbox, mbox-mozilla-sent, mp3-id3v1, mp3-id3v2, msoffice, nikon-raw, perl, png, ppm, sqlite och zip.")+P+
 wrap('Det här paketet tillhandahåller kommandona magicrescue, dupemap och magicsort. magicrescue är ett verktyg för filextrahering och är användbart vid forensiska undersökningar.')),
'mycli':('CLI för MySQL/MariaDB med automatisk komplettering och syntaxmarkering',
 wrap('mycli är ett kommandoradsgränssnitt för MySQL/MariaDB med automatisk komplettering och syntaxmarkering. Det kan också formatera tabelldata för läsbar utskrift.')),
}
