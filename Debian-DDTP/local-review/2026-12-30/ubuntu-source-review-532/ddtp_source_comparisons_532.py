"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'libnet-cidr-set-perl':('Perl-modulen Net::CIDR::Set för att hantera mängder av IP-adresser',
 wrap('Net::CIDR::Set representerar mängder av IP-adresser och gör det möjligt att utföra vanliga mängdoperationer på dem, som union, snitt och medlemskapstest.')+P+
 wrap('Trots namnet kan det arbeta med mängder som består av godtyckliga intervall av IP-adresser, inte bara CIDR-block. Det fungerar med IPv4- och IPv6-adresser.')),
'libppix-regexp-perl':('Modul för att tolka reguljära uttryck',
 wrap('PPIx::Regexp är en Perl-modul som tolkar reguljära uttryck på ungefär samma sätt som PPI (se libppi-perl) tolkar Perl-dokument. Den här klassen utgör roten till tolkningsträdet, som liknar PPI::Document. Precis som PPI producerar modulen utdata som kan omvandlas fram och tillbaka utan förlust.')),
'libreoffice-lightproof-pt-br':('Grammatikkontroll för brasiliansk portugisiska i LibreOffice',
 wrap('Lightproof är en generator för grammatikkontrolltillägg i Python. Genereringen resulterar i ett enda språkpaket för Lightproof eller en leverantörsspecifik grammatikkontroll.')+P+
 wrap('Det här paketet innehåller ett Lightproof-tillägg för LibreOffice för brasiliansk portugisiska.')),
'libsearch-elasticsearch-perl':('Perl-klient för Elasticsearch',
 wrap('Search::Elasticsearch är den officiella Perl-klienten för Elasticsearch, med stöd från elasticsearch.com <http://www.elasticsearch.com>.')+P+
 wrap('Elasticsearch är en flexibel och kraftfull distribuerad sök- och analysmotor med öppen källkod i realtid för molnet. Du kan läsa mer om den på elastic.co <http://www.elastic.co>.')),
'libteam-utils':('Bibliotek för styrning av team-nätverksenheter, användarverktyg',
 wrap('Libteam tillhandahåller en mekanism för att sammanföra flera nätverkskort (NIC, portar) på OSI-lager 2 (datalänklagret) till ett enda virtuellt nätverkskort. Processen kallas bland annat ”channel bonding”, ”Ethernet bonding”, ”channel teaming” och ”link aggregation”. Detta är redan implementerat i Linux-kärnan av bonding-drivrutinen, men till skillnad från den har libteam i användarrymden följande ytterligare funktioner:')+'\n'+
 bullets(['Lastbalansering för LACP-stöd','NS/NA-länkövervakning (IPV6)','Portprioriteringar och beständighet (förbättring av alternativet ”primary”)','Separat konfiguration av länkövervakning per port'])+P+
 wrap('Libteam kräver Linux-kärna 3.3 eller senare.')+P+
 wrap('Det här paketet tillhandahåller motsvarigheten i användarrymden till drivrutinen för team-nätverksenheter.')),
'libtemplate-plugin-json-escape-perl':('Modul för att bädda in JSON-strängar i Template Toolkit',
 wrap('Insticksmodulen Template::Plugin::JSON::Escape låter dig bädda in JSON-strängar i HTML. I utdata skyddas specialtecken som < och & med kontrollsekvenser av typen \\uxxxx för att förhindra XSS-angrepp.')+P+
 wrap('Den tillhandahåller också en avkodningsfunktion för att behålla kompatibiliteten med Template::Plugin::JSON.')),
'libtesseract-dev':('Utvecklingsfiler för kommandoradsverktyget tesseract för OCR',
 wrap('Tesseract är en motor med öppen källkod för optisk teckenigenkänning (OCR). Det kan användas direkt eller, för utvecklare, via ett API för att extrahera tryckt text från bilder. Det stöder många olika språk. Det här paketet innehåller utvecklingsfilerna, det statiska biblioteket och headerfilerna.')),
'libuniversal-isa-perl':('Säkrare version av UNIVERSAL::isa',
 wrap('UNIVERSAL är basklassen för alla (ALL) klasser i objektorienterad Perl. UNIVERSAL::isa (isa står för ”is a”) är en metod som kan avgöra om ett objekt är välsignat i ett paket eller ärver från det.')+P+
 wrap('Den här modulen överlagrar UNIVERSAL::isa med en version som ser till att isa, när den anropas som en funktion på objekt som åsidosätter isa, anropar rätt metod på dessa objekt.')+P+
 wrap('I alla andra fall anropas den riktiga UNIVERSAL::isa direkt.')),
}
