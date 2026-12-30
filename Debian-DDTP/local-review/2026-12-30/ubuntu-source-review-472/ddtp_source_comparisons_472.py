"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'dhelp': ('Nätbaserat hjälpsystem',
  wrap('Läs all dokumentation med en webbläsare. dhelp bygger ett index över all installerad HTML-dokumentation. Du behöver ingen webbserver för att läsa dokumentationen. dhelp erbjuder mycket snabb sökning i HTML-dokumenten.')+
  P+wrap('Du kan komma åt hjälpsystemet med programmet dhelp eller med din webbläsare. Adressen att ange i webbläsaren är http://localhost/doc/HTML/index.html om du har en webbserver installerad, annars file://localhost/usr/share/doc/HTML/index.html.')),
 'evolution-plugins-experimental': ('Experimentella insticksmoduler för Evolution',
  wrap('Evolution är en grupprogramsvit som förenar e-post, kalender, adressbok, uppgiftslista och anteckningsverktyg.')+
  P+wrap('Paketet innehåller insticksmoduler för Evolution. De tillhör de ”experimentella” modulerna, saknar support, har testats mycket lite och kan orsaka problem i resten av Evolution. Använd dem med försiktighet.')+
  P+wrap('Följande insticksmoduler ingår.')+N+bullets(['external-editor','contacts-map'])),
 'lcov': ('Sammanfatta kodtäckningsinformation från GCOV',
  wrap('LCOV är en utökning av GCOV, ett GNU-verktyg som ger information om vilka delar av ett program som faktiskt körs, det vill säga täcks, under ett visst testfall. Utökningen består av Perl-skript som bygger på GCOV:s textutdata och erbjuder följande förbättrade funktioner:')+
  P+bullets(['HTML-baserade utdata där täckningsgrader även visas med stapeldiagram och särskilda färger.',
   'Stöd för stora projekt genom översiktssidor som gör det enkelt att bläddra i täckningsdata på tre detaljnivåer: katalogvy, filvy och källkodsvy.'])),
 'spf-tools-perl': ('SPF-verktyg (spfquery, spfd) baserade på Perl-modulen Mail::SPF',
  wrap('En samling verktyg för Sender Policy Framework (SPF) som bygger på Perl-modulen Mail::SPF, vilken följer RFC fullt ut. Paketet innehåller följande verktyg:')+
  P+bullets(['spfquery: ett kommandoradsverktyg för SPF-kontroller.',
   'spfd: en demon för tjänster som ofta utför SPF-kontroller.'],'*')),
 'ugrep': ('Snabbare grep med interaktivt frågegränssnitt',
  wrap('Universal grep är ett mycket snabbt verktyg för att söka i filsystem, text- och binärfiler, källkod, arkiv, komprimerade filer, dokument med mera.')+
  P+wrap('De viktigaste funktionerna omfattar:')+N+bullets([
   'Skrivet i effektiv C++11 med fokus på hastighet',
   'Mycket snabbt med nya matchningsalgoritmer som överträffar grep, ripgrep, silver searcher, hyperscan med flera',
   'Flertrådad sökning med en snabb låsfri jobbkö som låter trådar ta jobb från varandra',
   'Flertrådad parallell dekomprimering och sökning',
   'Optimerad mönstermatchning (AVX, SSE2, ARM NEON/AArch64)',
   'Optimerad asynkron IO för effektiv samtidig sökning',
   'Grundligt testat med över 1000 testfall',
   'Kompatibelt med GNU/BSD greps vanliga kommandoradsalternativ',
   'Omfattande handledning från nybörjare till avancerade användare',
   'Interaktivt frågegränssnitt för att ange sökmönster',
   'Välj filer att söka i efter filtyp, filändelse och ”magiska byte”',
   'Sök i arkiv (cpio, jar, tar, pax, zip)',
   'Sök i komprimerade filer (zip, gz, Z, bz, bz2, lzma, xz)',
   'Sök i pdf, doc, docx, xls, xlxs med flera med hjälp av filter',
   'Sök i binärfiler och visa hex-dumpar med binära mönsterträffar',
   'Sök i UTF-kodade filer med Unicode-mönsterträffar som standard',
   'Sök i filer kodade med ISO-8859-1 till 16, CP 437, CP 850, MAC, KOI8 med flera',
   'Undanta filer som anges i .gitignore med flera vid sökning',
   'Sök efter mönster över radgränser som matchar flera rader',
   'Sök efter mönster med undantag för negativa mönster (”matcha detta men inte det”)',
   'Fördefinierade reguljära uttryck för källkod, XML, JSON och HTML',
   'Mata ut resultat i CSV, JSON, XML och användardefinierade format',
   'Sortera matchande filer efter namn, storlek och tid',
   'Portabelt och kan kompileras och köras på Linux, Unix, Mac OS X, Windows med flera'])),
 'fdutils': ('Verktyg för disketter i Linux',
  wrap('Paketet innehåller bland annat verktyg för att formatera disketter med extra kapacitet samt för att automatiskt montera och avmontera disketter.')+
  P+wrap('Paketet innehåller följande:')+N+bullets([
   'superformat: formaterar disketter med hög kapacitet (upp till 1992k för disketter med hög densitet eller upp till 3984k för disketter med extra densitet);',
   'fdmount: monterar och avmonterar automatiskt disketter när de sätts in eller tas ut;',
   'xdfcopy: formaterar, läser och skriver OS/2:s XDF-disketter;',
   'MAKEFLOPPIES: skapar diskettenheterna i /dev;',
   'getfdprm: skriver ut aktuell diskgeometri (antal sektorer, spår och huvuden med mera);',
   'setfdprm: ställer in aktuell diskgeometri;',
   'fdrawcmd: skickar råkommandon till diskettmaskinvarans drivrutin;',
   'floppycontrol: konfigurerar diskettmaskinvarans drivrutin;',
   'Allmän dokumentation om diskettmaskinvarans drivrutin.'])+
  P+wrap('Observera att verktygen inte fungerar för USB-diskettenheter eftersom dessa inte ger direkt åtkomst till diskettenhetens styrenhet.')),
 'libconfig-model-dpkg-perl': ('Redigerare för Dpkg-källfiler med validering',
  wrap('Paketet tillhandahåller Config::Model::Dpkg, en insticksmodul för Config::Model och cme. När paketet är installerat kan cme hantera dpkg-källfiler.')+
  P+wrap('Kommandot ”cme edit dpkg” ger exempelvis en grafisk redigerare för de flesta filerna i ett källkodspaket.')+
  P+wrap('Kommandot ”cme check dpkg” ger en kommandorad som kontrollerar paketfiler ungefär som lintian. Kommandot måste köras i källpaketets katalog och kan köras innan paketet byggs.')+
  P+wrap('På motsvarande sätt rättar kommandot ”cme fix dpkg” de flesta varningar som kommandot ovan hittar.')+
  P+wrap('Kommandot ”cme update dpkg” uppdaterar filen debian/copyright från innehållet i källpaketsfilen.')+
  P+wrap('Om det rekommenderade paketet libconfig-model-tkui-perl är installerat kan du köra ”cme edit dpkg” för att redigera paketfilerna med ett grafiskt användargränssnitt (GUI).')+
  P+wrap('Du kan också köra cme med mer begränsad omfattning genom:')+N+bullets([
   'cme edit|check|fix dpkg-control','cme edit|check|fix dpkg-copyright'],'*')+
  P+wrap('För bästa resultat bör du installera den senaste tillgängliga versionen av libmodule-corelist-perl.')),
 'libmoox-late-perl': ('Översätt enkelt Moose-kod till Moo',
  wrap('Moo är ett resurssnålt ramverk för objektorienterad programmering som strävar efter att vara delvis kompatibelt med Moose. Moos ytsyntax skiljer sig dock något från Mooses.')+
  P+wrap('MooX::late ger viss hjälp genom att möjliggöra en ytsyntax som liknar Moose något mer. MooX::late gör det enklare att:')+N+bullets([
   'Portera kod som ursprungligen skrevs för Moose till Moo',
   'Skriva Moo-kod som senare vid behov kan konverteras till att använda hela Mooses funktionsuppsättning'])),
 'acme.sh': ('Rent Unix-skalskript som implementerar ACME-klientprotokollet',
  wrap('Det körbara programmet acme.sh har minimalt med beroenden och ett stort antal funktioner:')+N+bullets([
   'Fullständig implementation av ACME-protokollet','Stöd för ECDSA-certifikat',
   'Stöd för SAN- och jokerteckencertifikat med många DNS-leverantörer',
   'Utfärdar, förnyar och driftsätter automatiskt','Kräver ingen privilegierad användare'],'-')),
}
_s,_l=REVIEW['dhelp']
REVIEW['dhelp']=(_s,paras(
 'Läs all dokumentation med en webbläsare för WWW. dhelp bygger ett index över all installerad HTML-dokumentation. Du behöver ingen webbserver för att läsa dokumentationen. dhelp erbjuder mycket snabb sökning i HTML-dokumenten.',
 'Du kan komma åt hjälpsystemet med programmet dhelp eller med din webbläsare. URL för en webbläsare är http://localhost/doc/HTML/index.html om du har en webbserver installerad, annars file://localhost/usr/share/doc/HTML/index.html.'))
_s,_l=REVIEW['fdutils']
_a,_b=_l.split(P,1)
REVIEW['fdutils']=(_s,_a+P+_b.replace(N+'  - superformat',P+'  - superformat',1))
_s,_l=REVIEW['libmoox-late-perl']
REVIEW['libmoox-late-perl']=(_s,_l.replace(N+'  - Portera',P+'  - Portera',1))
_s,_l=REVIEW['dhelp']
REVIEW['dhelp']=(_s,paras(
 'Läs all dokumentation med en webbläsare för WWW. dhelp bygger ett index över all installerad HTML-dokumentation. Du behöver ingen webbserver för att läsa dokumentationen. dhelp erbjuder mycket snabb sökning i HTML-dokumenten.',
 'Du kan komma åt hjälpsystemet med programmet dhelp eller med din webbläsare. URL för en webbläsare är http://localhost/doc/HTML/index.html om du har en WWW-server installerad, annars file://localhost/usr/share/doc/HTML/index.html.'))
