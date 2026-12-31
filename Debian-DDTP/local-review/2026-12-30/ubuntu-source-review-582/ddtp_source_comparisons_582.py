"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libtext-levenshtein-damerau-perl':('Beräkna redigeringsavstånd med Damerau–Levenshtein-algoritmen',
 wrap('Modulen Text::Levenshtein::Damerau returnerar det verkliga Damerau–Levenshtein-avståndet mellan strängar med intilliggande omkastningar. Det är användbart för ungefärlig matchning, mätning av DNA-variation och bedrägeridetektering.')+P+
 wrap('Som standard används Text::Levenshtein::Damerau::PP i ren Perl. Modulen kan använda Text::Levenshtein::Damerau::XS för stora hastighetsvinster. Den fungerar korrekt med utf8 om bakänden stöder det.')),
'libtie-toobject-perl':('Modul för att knyta en variabel till ett befintligt objekt',
 wrap('perldoc/tie tillåter att en variabel knyts till ett godtyckligt objekt, men klassen i fråga måste stödja detta i sin implementation av TIEHASH, TIEARRAY eller liknande.')+P+
 wrap('Klassen Tie::ToObject tillhandahåller en konstruktor för tie som helt enkelt returnerar objektet den fick som första argument. På så sätt undviks sidoeffekterna av att anropa $object->TIEHASH.')+P+
 wrap('Detta används i Data::Visitor för att knyta en variabel till ett redan befintligt objekt. Det är också användbart vid kloning när du vill klona det interna tillståndsobjektet i stället för att gå genom variabelns tie-gränssnitt.')),
'libtools-cli-clojure':('Tolk för kommandoradsargument i Clojure',
 wrap('tools.cli är en tolk för kommandoradsargument i Clojure. Det stöder för närvarande:')+P+
 bullets(['Flera växlar per alternativ.','Alternativbeskrivningar.','Standardvärden för alternativ.','Booleska flaggor.'],'*')),
'libtools-logging-clojure':('Loggningsmakron för Clojure',
 wrap('Loggningsmakron för Clojure som delegerar till en viss implementation av loggning. Vid körning väljs en implementation i ordningen slf4j, Apache commons-logging, log4j och slutligen java.util.logging.')+P+
 wrap('Detta var tidigare clojure.contrib.logging innan bidragsprojekten delades upp i moduler.')),
'libtrapperkeeper-clojure':('Ramverk för att konfigurera, sätta samman och köra Clojure-tjänster',
 wrap('Trapperkeeper är ett Clojure-ramverk för att hysa långkörande program och tjänster. Det fungerar som ett slags ”sammanhållande lager” för Ring-program och andra modulära delar av Clojure-kod.')),
'libtrapperkeeper-metrics-clojure':('Mättjänst för Trapperkeeper',
 wrap('trapperkeeper-metrics är ett bibliotek som ska göra det enklare att följa mätvärden i andra Trapperkeeper-program. Det innehåller:')+P+
 bullets(['En TK-tjänst som hanterar livscykeln för ditt register över mätvärden',
 'Konfigurationsstyrd kontroll av mätvärden och rapportering',
 'Övriga hjälpfunktioner för arbete med mätvärden'],'*')),
'libtrapperkeeper-scheduler-clojure':('Trapperkeeper-tjänst för schemaläggning av bakgrundsuppgifter',
 wrap('Trapperkeeper-scheduler är en Trapperkeeper-tjänst som tillhandahåller ett enkelt API för att schemalägga bakgrundsuppgifter som kan vara återkommande. Andra Trapperkeeper-tjänster kan ange ett beroende av schemaläggningstjänsten och sedan använda dess funktioner för att schemalägga och avbryta bakgrundsjobb.')),
'libtrapperkeeper-status-clojure':('Statusövervakning för Trapperkeeper-tjänster',
 wrap('Trapperkeeper Status Service är en Trapperkeeper-tjänst som tillhandahåller en webbingång för att hämta statusinformation för ett Trapperkeeper-baserat program.')+P+
 wrap('Andra Trapperkeeper-tjänster kan registrera en återanropsfunktion för status hos statustjänsten och returnera valfri statusinformation som är relevant för den tjänst som använder den. Statustjänsten gör informationen tillgänglig via HTTP i ett enhetligt, samlat format. Det gör det möjligt för användare att automatisera övervakning och andra uppgifter kring systemet.')),
'libversioneer-clojure':('Versionsinspektion för projekt skapade med Leiningen',
 wrap('versioneer-clojure låter program komma åt sitt eget versionsnummer. Det kan hämta versionen från systemegenskaperna (som sätts av Leiningen), en egenskapsfil (i jar-filer byggda med Leiningen) eller ett angivet standardvärde.')),
'libzita-alsa-pcmi0t64':('C++-omslag kring ALSA-API:et',
 wrap('Zita-alsa-pcmi är efterföljaren till biblioteket clalsadrv. Det ger enkel åtkomst till ALSA PCM-enheter och sköter de många funktioner som krävs för att öppna, initiera och använda en hw:-enhet i mmap-läge samt tillhandahålla ljuddata i flyttalsformat.')+P+
 wrap('Det här paketet innehåller det delade biblioteket för libzita-alsa-pcmi.')),
'miscfiles':('Ordlistor och andra intressanta filer',
 wrap('Dessa filer är inte avgörande för systemadministration eller drift men har blivit vanliga på olika system genom åren. De kommer från olika källor och får vidaredistribueras fritt (se upphovsrättsfilen för mer information).')+P+
 wrap('Filerna omfattar sådant av allmänt intresse, exempelvis engelska ”connectives”, Webster’s Second International English wordlist, traditionell sten och blomma för varje månad, prioritetsordning för operatorer i språket C, beskrivning av teckenuppsättningen ISO Latin-1, tvåbokstavskoder för språk från ISO 639, internationella landskoder för telefoni, geografiska koordinater för många större städer, vanliga förkortningar i elektronisk kommunikation, GNU-sändlistor, lands- och valuta­förkortningar samt rfc-index.')+P+
 wrap('Det finns också information specifik för USA, exempelvis trebokstavskoder för några större flygplatser, nordamerikanska riktnummer (+1), postnummer för amerikanska delstater och kanadensiska provinser, USA:s konstitution och de tretton koloniernas självständighetsförklaring.')),
'mupen64plus-ui-console':('Konsolgränssnitt för mupen64plus',
 wrap('Minimalt konsolanvändargränssnitt för mupen64plus. Funktioner:')+'\n'+
 bullets(['Utbytbara emuleringsinsticksprogram för ljud, kärna, inmatning, rsp och video',
 'Val av emuleringskärna','Grafisk skärmvisning (OSD) för statusutdata',
 'Inställning av konfigurationsvariabel per session eller i konfigurationsfil',
 'Stöd för fuskdatabas','Inläsning av ROM-avbilder'],'*')+P+
 wrap('Det tillhandahåller ingen grafisk konfiguration eller funktion för att packa upp filer.')),
}
