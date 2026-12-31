"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libradcli-dev':('Utvecklingsfiler för det utökade RADIUS-klientbiblioteket',
 wrap('Det utökade RADIUS-klientbiblioteket innehåller en implementation av RADIUS-protokollet för fjärrautentisering och redovisning.')+P+
 wrap('Det här paketet innehåller utvecklingsbibliotek och huvudfiler.')),
'mednaffe':('Grafiskt gränssnitt för multisystemsemulatorn Mednafen',
 wrap('Mednaffe är ett grafiskt gränssnitt för multisystemsemulatorn Mednafen. Det gör det möjligt att konfigurera alla Mednafens alternativ och tillhandahåller enkla funktioner för spelhantering.')),
'nagios-snmp-plugins':('SNMP-insticksprogram för Nagios',
 wrap('En uppsättning Nagios-insticksprogram för att kontrollera värdar och enheter med SNMP-protokollet.')+P+
 wrap('Den allmänna idén med skripten är att kontrollera så mycket som möjligt med SNMP (hur installerar man NRPE på Cisco eller AS/400?) exempelvis diskar, minne, belastning, gränssnitt och körande processer.')+P+
 wrap('Den andra idén är att välja diskar, gränssnitt och processer med reguljära uttryck.')),
'node-jsdom':('JavaScript-implementation av W3C:s DOM',
 wrap('node-jsdom är en CommonJS-implementation av DOM som är avsedd att vara plattformsoberoende och så liten och lätt som möjligt samtidigt som den helt följer W3C:s DOM-specifikationer.')),
'node-psl':('Domännamnstolk för Node.js baserad på Public Suffix List',
 wrap('psl är en JavaScript-tolk för domännamn baserad på Public Suffix List (https://publicsuffix.org/). Den här implementationen testas mot testdata som finns hos Mozilla och tillhandahålls av Comodo.')+P+
 wrap('Public Suffix List är ett leverantörsöverskridande initiativ för att tillhandahålla en korrekt lista över domännamnssuffix. Ett ”publikt suffix” är ett suffix under vilket internetanvändare direkt kan registrera namn. Några exempel är ”.com”, ”.co.uk” och ”pvt.k12.wy.us”. Public Suffix List är en lista över alla kända publika suffix.')+P+
 wrap('Det här paketet tillhandahåller node.js-modulen.')),
'node-webidl-conversions':('Typkonverteringar enligt Web IDL för JavaScript, Node.js-bibliotek',
 wrap('Webidl-conversions implementerar i JavaScript algoritmerna för att konvertera ett givet JavaScript-värde enligt en given Web IDL-typ.')+P+
 wrap('Web IDL är ett format för gränssnittsbeskrivningsspråk (IDL) som beskriver programgränssnitt (API:er) avsedda att implementeras i webbläsare.')+P+
 wrap('Det här paketet tillhandahåller webidl-conversions för Node.js, en händelsebaserad JavaScript-motor på serversidan.')),
'node-winston':('Loggningsbibliotek för det mesta (för Node.js)',
 wrap('Winston är avsett att vara ett enkelt och universellt loggningsbibliotek med stöd för flera transporter. En transport är i princip en lagringsplats för dina loggar. Varje Winston-logger kan ha flera transporter konfigurerade på olika nivåer. Exempelvis kan man vilja lagra felloggar på en beständig fjärrplats, som en databas, men skicka alla loggar till konsolen eller en lokal fil.')+P+
 wrap('Winston strävar efter att frikoppla delar av loggningsprocessen för att göra den mer flexibel och utbyggbar. Särskild vikt läggs vid flexibilitet i loggformat och nivåer samt vid att frikoppla dessa API:er från implementeringen av transportloggningen, alltså hur loggar lagras eller indexeras, till det API som utvecklaren får tillgång till.')),
'oggvideotools':('Verktygslåda för att bearbeta och skapa Ogg-videofiler',
 wrap('Innehåller följande kommandoradsverktyg:')+P+
 bullets(['oggCat – sammanfogar två Ogg-videofiler','oggCut – extraherar delar av en Ogg-fil','oggDump','oggJoin – multiplexar Ogg-strömmar','oggLength','oggTranscode – ändrar storlek på Ogg-filer på flera sätt','oggScroll','oggSilence','oggSlideshow – skapar bildspel från bilder','oggSplit – demultiplexar ogv-filer','oggThumb – skapar miniatyrbilder från en Ogg-videofil'],'*')),
'pdl':('Perl Data Language, Perl-tillägg för numeriska beräkningar',
 wrap('PDL ger vanlig Perl möjlighet att lagra stora N-dimensionella datamatriser kompakt (COMPACTLY) och bearbeta dem snabbt (SPEEDILY), vilket är centralt för vetenskapliga beräkningar. Tanken är att göra Perl till ett fritt, arrayorienterat numeriskt språk i samma mening som kommersiella paket som IDL och MatLab. Enkla Perl-uttryck kan bearbeta hela numeriska matriser på en gång. Med PDL kan exempelvis Perl-variabeln $a innehålla en flyttalsbild på 1024x1024 som bara kräver 4Mb minne, och uttryck som $a=sqrt($a)+2 kan bearbeta hela bilden på några sekunder.')+P+
 wrap('Ett enkelt interaktivt skal (perldl) tillhandahålls för kommandoradsbruk tillsammans med en modul (PDL) för Perl-skript.')),
'php-deepcopy':('Skapa djupa kopior (kloner) av objekt',
 wrap('DeepCopy hjälper dig att skapa djupa kopior (kloner) av objekt. Det är utformat för att hantera cykler i associationsgrafen.')),
'python3-biom-format':('Formatet Biological Observation Matrix (BIOM) för Python 3',
 wrap('Filformatet BIOM (uttalas vanligen ”biome”) är utformat som ett allmänt format för att representera korstabeller över biologiska prover och observationer. BIOM är en erkänd standard för Earth Microbiome Project och ett kandidatprojekt för Genomics Standards Consortium.')+P+
 wrap('BIOM-formatet är avsett för allmän användning inom breda områden av jämförande omik. Vid undersökningar av markörgener är den främsta användningen exempelvis att representera OTU-tabeller. Observationerna är då OTU:er och matrisen innehåller antal som motsvarar hur många gånger varje OTU observeras i varje prov. För metagenomdata används formatet för att representera metagenomtabeller. Observationerna kan då motsvara SEED-delsystem och matrisen innehåller antal som motsvarar hur många gånger varje delsystem observeras i varje metagenom. För genomdata kan formatet på motsvarande sätt användas för att representera en uppsättning genom. Observationerna kan även här motsvara SEED-delsystem och antalen motsvarar hur många gånger varje delsystem observeras i varje genom.')+P+
 wrap('Det här paketet tillhandahåller BIOM-formatbiblioteket för Python 3.')),
'python3-connection-pool':('Trådsäker anslutningspool för Python 3',
 wrap('Det här paketet tillhandahåller en trådsäker anslutningspool för Python 3. Det är uppsättningar av databasanslutningar som finns tillgängliga för förväntade upprepade förfrågningar till samma databas.')),
}
