"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'dpkg-awk':('Gawk-skript för att tolka /var/lib/dpkg/{status,available} och Packages',
 wrap('Det här skriptet kan tolka dpkg:s databasfiler. Det kan använda reguljära uttryck på fälten och hämta bara det du vill ha. Det kan också fås att mata ut vissa fält. Dessutom finns ett alternativ för att sortera utdata.')+P+
 wrap('Kommandot `dpkg-awk "Status: .* installed$"  -- Package Version Status` matar ut alla installerade paket med enbart de angivna fälten.')+ '\n'+wrap('Kommandot `dpkg-awk -f=/var/lib/dpkg/available "Package:^[aA].*" -- Package Version` matar ut alla tillgängliga paket vars namn börjar med bokstaven A eller a.')),
 'elpa-posframe':('Emacs-bibliotek för att visa en ram vid markören',
 wrap('Posframe kan visa en ram vid markören. Denna *posframe* är en underram kopplad till rotfönstrets buffert.')),
 'imapfilter':('Filtrera e-post på ditt IMAP-konto',
 wrap('Imapfilter är ett klientprogram som låter dig filtrera e-post på ditt IMAP-konto. När det används tillsammans med mutt som förkommando låter det dig få din e-post sorterad i IMAP-mappar.')),
 'libanyevent-i3-perl':('Perl-modul för kommunikation med fönsterhanteraren i3',
 wrap('AnyEvent::I3 integrerar i3:s IPC-protokoll i AnyEvent-ramverket. Använd det för att enkelt kommunicera med i3 med händelsebaserad eller blockerande programmering.')),
 'libcamlimages-ocaml-dev':('OCaml-bibliotek för bildbearbetning (utvecklingspaket)',
 wrap('CamlImages är ett bibliotek för bildbearbetning i OCaml som tillhandahåller:')+P+bullets(['Grundläggande funktioner för bildbearbetning samt inläsning och sparande av olika bildfilformat, vilket möjliggör konvertering mellan format.'],'*')+P+bullets(['Ett gränssnitt till Camls grafikbibliotek gör det möjligt att visa bilder på Graphics-modulens skärm och blanda dem med Caml-ritningar.'],'*')+P+bullets(['Ett integrerat gränssnitt till freetype gör att du kan rita text i bilder med valfria truetype-typsnitt.'],'*')+P+wrap('Dessutom kan biblioteket hantera mycket stora bilder som inte, eller bara med svårighet, får plats i primärminnet. Biblioteket skapar då automatiskt växlingsfiler och växlar ut data till dem för att minska minnesanvändningen.')+P+wrap('Det här paketet innehåller utvecklingsdelen av biblioteket camlimages.')),
 'libdevel-stacktrace-ashtml-perl':('Modul för att visa en stackspårning i HTML',
 wrap('Devel::StackTrace::AsHTML är en Perl-modul som lägger till metoden as_html till Devel::StackTrace. Den visar stackspårningen i formaterad HTML med ett kodutdrag som ger sammanhang och visar funktionsparametrar. Om du anropar den på en instans av Devel::StackTrace::WithLexicals kan du se de lexikala variablerna i varje stackram.')),
 'libgetopt-argvfile-perl':('Perl-modul för att läsa skriptalternativ och parametrar från filer',
 wrap('Den här modulen ersätter hänvisningar till alternativfiler i @ARGV med innehållet i de angivna filerna. Det gör att alternativ kan läsas från filer i stället för, eller utöver, den vanliga inläsningen från kommandoraden.')+P+wrap('Du kan också bearbeta valfri array i stället för @ARGV, som används som standard och främst nämns i den här manualen.')+P+wrap('Det ersatta @ARGV kan sedan bearbetas av den vanliga alternativhanteringen, exempelvis av en Getopt::xxx-modul. Getopt::ArgvFile hanterar inga alternativ självt utan förbereder bara arrayen @ARGV.')),
}
