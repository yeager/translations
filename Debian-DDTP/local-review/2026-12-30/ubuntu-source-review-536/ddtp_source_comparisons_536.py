"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'libdatetime-format-natural-perl':('Perl-modul för att tolka läsbara datum- och tidssträngar',
 wrap('DateTime::Format::Natural tolkar en sträng med ett läsbart datum eller klockslag och skapar en maskinläsbar representation genom att tillämpa naturlig tolkningslogik. Den förstår också tidsintervall.')+P+
 wrap('Modulen är för närvarande begränsad till engelska.')),
'libdbix-class-schema-loader-perl':('Modul för att automatisera definitionen av ett DBIx::Class::Schema',
 wrap('DBIx::Class::Schema::Loader är ett tillägg till DBIx::Class som automatiserar definitionen av ett DBIx::Class::Schema genom att undersöka tabellscheman och ställa in kolumner och primärnycklar på lämpligt sätt. Det stöder MySQL, PostgreSQL, SQLite och DB2.')+P+
 wrap('Enkla tabelldefinitioner är ganska okomplicerade, men skapandet av relationer är delvis heuristiskt, särskilt när det gäller att välja relationstyper och namn samt sammanfogningstyper. Relationerna som modulen genererar blir troligen aldrig lika väldefinierade som de som skapas för hand.')),
'libfreehep-graphicsio-tests-java':('FreeHEP GraphicsIO-testbibliotek',
 wrap('Vektorgrafikpaketet i FreeHEP Java Library gör att alla Java-program kan exportera till en mängd vektorgrafikformat och bitmappsformat. Bland vektorformaten finns Encapsulated PostScript (EPS), Portable Document Format (PDF), Enhanced Meta Format (EMF), Scalable Vector Graphics (SVG) och Flash (SWF), medan bildformaten omfattar GIF, PNG, JPG och PPM.')+P+
 wrap('Det här paketet innehåller en serie tester som används i GraphicsIO eller dess insticksmoduler.')),
'libmdb3t64':('Kärnbibliotek för åtkomst till JET-/MS Access-filer (MDB)',
 wrap('Kärnbibliotek för programmatisk åtkomst till JET-/MS Access-databasfiler (MDB).')+P+
 wrap('Gör det exempelvis möjligt att använda MDB-filer med PHP.')),
'libmdbsql3t64':('SQL-bibliotek för mdbtools',
 wrap('Bibliotek som bygger på libmdb för att tillhandahålla en SQL-motor för läsning av JET-/MS Access-databasfiler (MDB).')+P+
 wrap('Se verktyget mdb-sql i paketet mdbtools.')),
'libpdf-reuse-barcode-perl':('Modul för att skapa streckkoder i PDF-dokument med PDF::Reuse',
 wrap('PDF::Reuse::Barcode är en undermodul till PDF::Reuse. Den skapar streckkodsbilder som kan användas i PDF-dokument. Den använder GD::Barcode och dess undermoduler, exempelvis GD::Barcode::Code39, COOP2of5 och EAN13, för att beräkna streckkodsmönstret. För Code128 använder den Barcode::Code128.')+P+
 wrap('Normalt visas streckkoderna mot en vit bakgrund och med tecknen under strecken. Du kan rotera bilden, göra den mindre eller större, förlänga strecken och ändra bakgrunden. Glöm då inte att testa att streckkodsläsaren fortfarande kan läsa den.')+P+
 wrap('Om du inte ändrar bildens storlek är strecken ungefär 24 bildpunkter höga, skyddsstrecken några bildpunkter längre och rutan eller bakgrunden 38 bildpunkter hög och ungefär 20 bildpunkter bredare än streckkoderna. Texten under strecken är 10 bildpunkter hög.')),
'libprrte-dev':('Utvecklingsfiler för PRRTE-biblioteket',
 wrap('Det här är biblioteket PMIx Reference Run Time Environment. PMIX är biblioteket Process Management Interface (Exascale), en komponent i OpenMPI. ')+'\n'+
 wrap('Det här paketet innehåller utvecklingsfilerna, headerfilerna och det statiska biblioteket.')),
'mptcpd':('Demon för Multipath TCP',
 wrap('Multipath TCP-demonen mptcpd är en demon för Linux-baserade operativsystem som utför sökvägshantering för Multipath TCP i användarrymden.')+P+
 wrap('Den kommunicerar med Linux-kärnan via en generell Netlink-anslutning för att följa information per anslutning, exempelvis tillgängliga fjärradresser och nätverksgränssnitt, begära nya MPTCP-underflöden och hantera begäranden om underflöden.')+P+
 wrap("Som standard läser demonen in insticksmodulen 'addr_adv' från paketet 'mptcpd-plugins', som lägger till MPTCP-ändpunkter med flaggan 'subflow' (”klientläge”) för kärnans standardsökvägshanterare. Observera att NetworkManager gör detta som standard. Flera demoner bör undvikas vid samtidig konfiguration av MPTCP-ändpunkterna. Demonen rekommenderas vanligen när NetworkManager inte finns tillgängligt eller när avancerad sökvägshantering per anslutning behövs med sökvägshanteraren i användarrymden och en särskilt utformad insticksmodul som använder C-API:et.")),
}
