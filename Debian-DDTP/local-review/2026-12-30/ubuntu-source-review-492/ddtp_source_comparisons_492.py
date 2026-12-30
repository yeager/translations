"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'tox':('Automatisering av testaktiviteter baserad på virtualenv',
 wrap('Tox är ett allmänt kommandoverktyg för hantering av virtuella miljöer och tester som du kan använda för att:')+P+bullets(['Kontrollera att ditt paket installeras korrekt med olika Python-versioner och tolkar.','Köra dina tester i var och en av miljöerna och konfigurera det testverktyg du föredrar.','Fungera som gränssnitt till servrar för kontinuerlig integration, vilket kraftigt minskar standardkoden och förenar CI med skalbaserad testning.'],'*')),
 'dialect':('Översättningsprogram för GNOME',
 wrap('Dialect är ett översättningsprogram för GNOME.')+P+wrap('Funktioner:')+'\n'+bullets(['Översättning med någon av flera offentliga leverantörer eller API:er:'],'*')+'\n'+
 '    - Bing\n    - DeepL\n    - Google Translate\n    - LibreTranslate API\n    - Lingva Translate API\n    - Yandex\n'+
 bullets(['Översättningshistorik','Automatisk språkidentifiering','Uppläsning av text','Knappar för urklipp'],'*')),
 'libconfig-ini-perl':('Perl-modul för att läsa och skriva .ini-filer',
 wrap('Config::INI::Reader och Config::INI::Writer är ännu en konfigurationsmodul som implementerar ett något annorlunda sätt att hantera det otvivelaktigt lättlästa ”.ini”-filformatet. Standardbeteendet liknar i stort sett det hos Config::Tiny, som den bygger på.')+P+wrap('Den främsta skillnaden är att Config::INI är utformat för att kunna underklassas så att sidoeffekter och självomkonfigurering kan ske medan indata läses.')),
 'libfile-rsync-perl':('Perl-modul med gränssnitt till rsync',
 wrap('File::Rsync tillhandahåller ett praktiskt omslag för programmet rsync. Alternativ kan anges i form av en hash och är desamma som de långa alternativen i rsync med de inledande dubbla bindestrecken borttagna. Alla alternativ som anges när objektet skapas lagras som standardvärden för alla framtida exec-anrop på objektet.')),
 'libtext-sprintfn-perl':('Direkt ersättning för sprintf() med stöd för namngivna parametrar',
 wrap('Text::sprintfn tillhandahåller sprintfn() och printfn(), som liknar sprintf() och printf() med undantaget att de stöder namngivna parametrar från en hash.')),
 'libuniversal-can-perl':('Säkrare version av UNIVERSAL::can',
 wrap('Klassen UNIVERSAL tillhandahåller några standardmetoder som alla objekt kan använda. Objektorientering låter programmerare åsidosätta dessa metoder i underklasser för att ge ett mer specifikt och lämpligt beteende.')+P+wrap('Vissa författare anropar metoder i klassen UNIVERSAL på möjliga mottagare som funktioner och kringgår därmed alla eventuella åsidosättningar. Det är fel och bör undvikas. Tyvärr följer inte alla denna varning och deras felaktiga kod kan slå sönder fungerande kod.')+P+wrap('Den här modulen ersätter UNIVERSAL::can() med en metod som kontrollerar om det första argumentet är en giltig mottagare, antingen ett objekt (en välsignad referent) eller namnet på en klass. Om det är det och mottagarens klass har en egen can()-metod anropas den som metod. I övrigt fungerar allt som väntat.')+P+wrap('Om någon försöker anropa UNIVERSAL::can() som en funktion utfärdar den här modulen en lexikal varning om detta (se perllexwarn). Du kan stänga av den med no warnings; eller no warnings \'UNIVERSAL::isa\'; men gör inte det. Rätta koden i stället.')),
 'python3-ipy':('Python 3-modul för hantering av IPv4- och IPv6-adresser och nätverk',
 wrap('IPy är en Python 3-modul för hantering av IPv4- och IPv6-adresser och nätverk på ett sätt som liknar Perls Net::IP och dess släktingar. Klassen IP gör det enkelt att tolka och hantera de flesta notationer som används för IPv4- och IPv6-adresser och nätverk.')),
 'apt-mirror':('Verktyg för spegling av APT-källor',
 wrap('Ett litet och effektivt verktyg som låter dig spegla en del av eller hela Debian GNU/Linux-distributionen eller andra apt-källor.')+P+wrap('Viktiga funktioner:')+'\n'+bullets(['Använder en konfiguration som liknar apts <sources.list>.','Följer fullt ut poolformatet.','Stöder flertrådad hämtning.','Stöder flera arkitekturer samtidigt.','Kan automatiskt ta bort onödiga filer.','Fungerar väl med en överbelastad internetanslutning.','Skapar aldrig en inkonsekvent spegel, inte ens under speglingen.','Fungerar på alla POSIX-kompatibla system med Perl och wget.'],'*')),
}
