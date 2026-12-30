"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
 'php-monolog':('Skicka loggar till olika mål och webbtjänster',
 wrap('Skickar dina loggar till filer, uttag, inkorgar, databaser och olika webbtjänster.')+P+wrap('Det här biblioteket implementerar PSR-3-gränssnittet som kan användas i andra bibliotek och program för att ge maximal samverkansförmåga och säkerställa att en annan kompatibel loggare alltid kan användas senare.')),
 'prometheus-elasticsearch-exporter':('Prometheus-exportör för olika mätvärden om Elasticsearch',
 wrap('Exportören hämtar olika uppgifter från ett Elasticsearch-kluster vid varje insamlingstillfälle.')),
 'python3-bytecode':('Python-modul för att generera, ändra och optimera Python-bytekod',
 wrap('Modulen bytecode kan användas för att skriva Python-bytekod direkt och sedan konvertera den till ett körbart Python-kodobjekt. Den tillhandahåller också en implementation helt i Python av den peephole-optimerare som infördes i CPython 3.6.')+P+wrap('Modulen är anpassad för att vara kompatibel med python3-pydevd, men det bör vara omärkligt för andra användare.')),
 'ssl-cert-check':('Hantering av utgående X.509-certifikat i förebyggande syfte',
 wrap('ssl-cert-check är ett litet skalskript som kontrollerar när digitala certifikat löper ut. Det kan också kontrollera lokala certifikatfiler och servrar som är åtkomliga via nätverket.')),
 'aspell-uk':('Ukrainsk ordlista för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som krävs för att lägga till stöd för ukrainska i stavningskontrollen GNU Aspell.')),
 'bookletimposer':('Verktyg för utskjutning av PDF',
 wrap('pdfimposer är en Python-modul för grundläggande utskjutning av PDF-dokument, särskilt utformad för häften.')+P+wrap('BookletImposer är ett kommandorads- och GTK+-gränssnitt till pdfimposer.')+P+wrap('Paketet bookletimposer innehåller båda.')),
 'cxl':('Tilldelning av minne för CXL-enheter',
 wrap('Det här verktyget tillhandahåller kommandon för att räkna upp och tilldela CXL-enheter. CXL är ett protokoll som ger åtkomst till minne över PCI-bussen (PCIe ≥ 5) med full cachekoherens. Åtkomsten kan ske i båda riktningarna med latenstider närmare dem för DDR, vanligtvis mindre än dubbelt så långa, än dem som normalt förknippas med PCI-ansluten lagring.')+P+wrap('Det kan exempelvis användas för att installera många terabyte minne i en dator, dynamiskt dela en minnespool mellan datorer i ett rack, låta ett smart nätverkskort (NIC) självständigt använda värddatorns minne eller låta en GPU komma åt både värddatorns och sitt eget minne samtidigt med värddatorn.')),
 'ethstatus':('Konsolbaserad övervakare av Ethernet-statistik',
 wrap('Ethstatus är ett konsolbaserat övervakningsverktyg som visar statistiska data om Ethernet-gränssnittets trafikmängd. Det liknar iptraf men är avsett att köras som en permanent konsoluppgift för att övervaka nätverksbelastningen.')),
}
