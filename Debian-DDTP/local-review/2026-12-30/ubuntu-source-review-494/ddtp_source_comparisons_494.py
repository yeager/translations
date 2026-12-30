"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'goldencheetah':('Uppsättning analysverktyg för cykelprestanda',
 wrap('GoldenCheetah är ett programpaket som:')+'\n'+bullets([
 'Tillhandahåller en rik uppsättning analysverktyg, bland annat en graf över kritisk effekt, beräkning av BikeScore, histogramanalys, sökning efter bästa intervall och ett diagram över pedalkraft mot pedalhastighet.',
 'Hämtar färddata direkt från enheter som stöds.',
 'Importerar färddata som hämtats med andra program, däribland TrainingPeaks WKO+ och tillverkarnas program för enheterna Ergomo, Garmin, Polar, PowerTap och SRM.'],'*')),
 'ibus-unikey':('Vietnamesisk inmatningsmotor för IBus med Unikey',
 wrap('IBus är en Intelligent Input Bus. Det är ett nytt ramverk för inmatning i Linux. Det tillhandahåller ett fullfjädrat och användarvänligt gränssnitt för inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt utveckla inmatningsmetoder.')+P+wrap('Ibus-Unikey är en vietnamesisk inmatningsmetod för IBus. Det använder Unikey-motorn för att bearbeta tangenttryckningshändelser.')),
 'imwheel':('Lägg till stöd för icke-standardiserade musknappar i Linux',
 wrap('Många möss har sido- eller ”tumknappar” som används i begränsad omfattning i Linux, liksom ett hjul som många äldre program inte använder.')+P+wrap('IMWheel stöder dessa icke-standardiserade knappar och/eller hjulåtgärder genom att låta användaren koppla deras indata till specifika tangentkombinationer beroende på vilket program som används.')),
 'itstool':('Verktyg för att översätta XML-dokument med PO-filer',
 wrap('ITS Tool låter dig översätta dina XML-dokument med PO-filer och använder regler från W3C:s Internationalization Tag Set (ITS) för att avgöra vad som ska översättas och hur det ska delas upp i meddelanden i PO-filer.')+P+wrap('ITS Tool är utformat för att göra XML-dokument översättningsbara via PO-filer genom att tillämpa standardregler för ITS samt tilläggsregler som är specifika för ITS Tool. ITS ger också författare ett branschstandardiserat sätt att åsidosätta översättningsinformation i sina dokument, exempelvis om ett visst element ska översättas.')),
 'j4-dmenu-desktop':('Snabbare ersättning för i3-dmenu-desktop',
 wrap('j4-dmenu-desktop är en ersättning för i3-dmenu-desktop. Syftet är att hitta .desktop-filer och erbjuda en meny för att starta program med dmenu.')+P+wrap('Det är mycket snabbare än standardmetoden i i3-dmenu-desktop för att hämta en lista över program som tolkats från .desktop-filer.')),
 'libalsaplayer0':('Insticksbibliotek för alsaplayer',
 wrap('Det här paketet innehåller gränssnittsbiblioteket för alsaplayers insticksmoduler.')),
 'libid3tag0-dev':('Bibliotek för läsning av ID3-taggar från MAD-projektet (utveckling)',
 wrap('Bibliotek för hantering av ID3-taggar med fullständigt stöd för att läsa taggarna ID3v1, ID3v1.1, ID3v2.2, ID3v2.3 och ID3v2.4 samt för att skriva taggarna ID3v1, ID3v1.1 och ID3v2.4.')+P+wrap('Det här är paketet du behöver för att utveckla eller kompilera program som använder id3tag.')),
 'libio-dirent-perl':('Perl-modul för åtkomst till dirent-strukturer som returneras av readdir',
 wrap('Returnerar en lista med hashreferenser. Varje hashreferens innehåller katalogpostens namn, dess inod i det filsystem där den finns och dess typ (om den är tillgänglig).')+P+wrap('Den här modulen kan användas av backuppc för att påskynda säkerhetskopieringar.')),
}
