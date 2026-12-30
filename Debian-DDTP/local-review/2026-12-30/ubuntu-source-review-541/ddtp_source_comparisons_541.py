"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'ruby-rbpdf-font':('Ruby-bibliotek för PDF-generering (typsnittsdefinitioner)',
 wrap('Det här paketet tillhandahåller en mallinsticksmodul som gör det möjligt att inkludera RBPDF-mallfiler med ERB-stöd, vilket exempelvis kan användas för att skapa PDF-filer i webbprogram.')+P+
 wrap('Det här paketet tillhandahåller typsnittsdefinitionerna för ruby-rbpdf.')),
'runsc':('gVisors körmiljö för containersandlådor',
 wrap('gVisor är en programkärna skriven i Go som implementerar en betydande del av Linux systemgränssnitt. Den innehåller en körmiljö för Open Container Initiative (OCI) som kallas runsc och ger en isoleringsgräns mellan programmet och värdkärnan.')+P+
 wrap('Det här paketet tillhandahåller körmiljön runsc, som kan integreras med Docker och Kubernetes.')),
'seyon':('Funktionsrikt kommunikationsprogram för X11',
 wrap('Seyon är ett komplett paket för modemkommunikation för X Window System. Några av dess funktioner är:')+'\n'+
 bullets(['Uppringningskatalog','Terminalemulering (DEC VT02, Tektronix 4014 och ANSI)','Skriptspråk','Zmodem'])),
'sigrok-cli':('Kommandoradsgränssnitt för sigrok',
 wrap('sigrok-cli är programvara för datainsamling och protokollavkodning via kommandoraden.')+P+
 wrap('Det stöder insamling av mätvärden från logikanalysatorer, oscilloskop, multimetrar och annan maskinvara samt körning av protokollavkodare på mätvärdena, antingen direkt från maskinvaran eller inlästa från filer.')),
'slrn':('Trådad nyhetsläsare i textläge',
 wrap('Slrn är en trådad nyhetsläsare med färgstöd som utformats för att läsa nyheter snabbt över långsamma förbindelser.')+P+
 wrap('Slrn kan läsa Usenet-nyheter via NNTP eller direkt från en lokal nyhetskö.')+P+
 wrap('Slrn kan anpassas ingående via sin rc-fil och innehåller även ett inbyggt makrospråk. Det finns också stöd för spärrlistor och artikelpoängsättning.')),
'soapysdr0.8-module-airspy':('Stöd för Airspy-enheter i SoapySDR',
 wrap('Projektet Soapy Airspy tillhandahåller en modul för maskinvarustöd i SoapySDR. Med den kan alla program som använder SoapySDR för att kommunicera med programvarudefinierad radiomaskinvara använda Airspy-mottagare.')),
'svxlink-gpio':('GPIO-styrskript för amatörradioservern SvxLink',
 wrap('Det här paketet innehåller styrskripten för GPIO, allmänna in- och utgångar, för SvxLink-sviten. SvxLink ger åtkomst till en amatörradiosändtagare via protokollet EchoLink®.')+P+
 wrap('EchoLink® låter licensierade radioamatörer kommunicera över internet, inklusive fjärråtkomst till stationsutrustning. Genom att ansluta till en server som är kopplad till en repeater kan en operatör anropa ett lokalt radionät via internet när operatören befinner sig utanför området. EchoLink® är ett registrerat varumärke som tillhör Synergenics, LLC.')),
'warzone2100-data':('Datafiler för warzone2100',
 wrap('Det här paketet innehåller data, dokumentation och översättningar för spelet warzone2100.')+P+
 wrap('Det innehåller data för kampanjen och flerspelarläget, flera modifikationer (däribland en mer avancerad AI, olika terrängtexturer, nya kartor och scavengers) samt dokumentation för spelet.')),
}
