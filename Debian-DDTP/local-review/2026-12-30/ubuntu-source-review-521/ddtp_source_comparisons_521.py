"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'libdatetime-format-xsd-perl':('Formatera DateTime enligt xsd:dateTime',
 wrap('XML Schema definierar en användningsprofil som är en delmängd av ISO8601-profilen. Profilen anger att följande är den enda möjliga representationen för ett dateTime, trots alla andra alternativ som ISO tillhandahåller.')+P+
 '  YYYY-MM-DD"T"HH:MI:SS(Z|[+-]zh:zm)'+P+
 wrap('DateTime::Format::XSD är en underklass till DateTime::Format::ISO8601 och kan därför tolka alla andra ISO-alternativ, men formaterar bara enligt denna exakta specifikation.')),
'libjs-jquery-isonscreen':('Avgör om ett element är synligt i användarens aktuella visningsruta',
 wrap('Det här insticksprogrammet för jQuery-metoden avgör om ett element är synligt i användarens aktuella visningsruta.')),
'liblocale-maketext-fuzzy-perl':('Maketext från redan interpolerade strängar',
 wrap('Locale::Maketext::Fuzzy är en underklass till Locale::Maketext med ytterligare stöd för att lokalisera meddelanden som redan innehåller interpolerade variabler. Detta är särskilt användbart när externa moduler returnerar meddelandena, till exempel för att matcha ”dir: command not found” mot ”[_1]: command not found”.')),
'libparse-yapp-perl':('Perl-modul för att skapa trådsäkra objektorienterade LALR-tolkar',
 wrap('Det här är en samling moduler som låter dig generera och använda trådsäkra (återinträdesbara) yacc-liknande tolkar med objektorienterat Perl-gränssnitt.')+P+wrap('Skriptet yapp är ett gränssnitt till modulen Parse::Yapp och låter dig enkelt skapa en objektorienterad Perl-tolk från en grammatikfil.')),
'libpostgresql-ocaml-dev':('OCaml-bindningar till PostgreSQL:s libpq',
 wrap('Det här OCaml-biblioteket ger ett gränssnitt till PostgreSQL, en effektiv och tillförlitlig relationsdatabas med öppen källkod. Nästan all funktionalitet som är tillgänglig via C-API:et (libpq) återges på ett typsäkert sätt. Biblioteket använder objekt för att representera databasanslutningar och frågeresultat.')+P+wrap('Det här paketet innehåller allt som behövs för att utveckla program med OCaml-bindningarna till Postgres.')),
'libreoffice-numbertext':('Tillägg till LO Calc för att omvandla tal och valutabelopp till ord',
 wrap('NUMBERTEXT och MONEYTEXT är kalkylbladsfunktioner för att omvandla tal och valutabelopp till ord, föreslagna för standarden OpenFormula. MONEYTEXT är funktionsmässigt helt förenlig med ECMA/ISO-standardens funktion BAHTTEXT och stöder fler än 30 språk.')+P+wrap('Det här tillägget tillhandahåller funktionerna för LibreOffice Calc.')+P+wrap('https://extensions.libreoffice.org/extensions/numbertext-1')),
'libstring-format-perl':('Modul för flexibel printf-liknande strängformatering',
 wrap("String::Format är en Perl-modul som låter utvecklare definiera godtyckliga printf-liknande formatsekvenser som ska expanderas, inspirerade av mutts index_format och närliggande direktiv. Modulen är särskilt användbar i konfigurationsfiler och rapportverktyg där frågeresultat behöver formateras på ett visst sätt.")),
'libtext-pdf-perl':('Relativt lågnivåbaserat gränssnitt för att bearbeta PDF-filer',
 wrap('Text::PDF ger en stabil grund för arbete med PDF-filer. Det kan vara lite svårt att använda för nybörjare men är kraftfullt nog för att många andra viktiga Perl-moduler för att skapa PDF-filer ska kunna bygga på det.')),
}
