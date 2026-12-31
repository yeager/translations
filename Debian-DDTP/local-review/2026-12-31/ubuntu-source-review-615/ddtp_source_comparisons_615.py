"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-pyqt6.qtquick3d':('Python-bindningar för modulen Qt 6 Quick 3D',
 wrap('Qt Quick 3D tillhandahåller ett högnivå-API för att skapa 3D-innehåll och 3D-användargränssnitt baserade på Qt Quick.')+P+wrap('Det här paketet innehåller QtQuick3D-modulen i PyQt6.')),
'python3-pyqt6.qtsensors':('Python-bindningar för modulen Qt 6 Sensors',
 wrap('Qt Sensors API ger åtkomst till sensorutrustning via QML- och C++-gränssnitt.')+P+wrap('Det här paketet innehåller QtSensors-modulen i PyQt6.')),
'r-cran-plotly':('Skapa interaktiv webbgrafik via ”plotly.js” i GNU R',
 wrap('Översätt enkelt ggplot2-diagram till en interaktiv webbaserad version och/eller skapa egna webbaserade visualiseringar direkt från R. När de har laddats upp till ett plotly-konto kan plotly-diagrammen (och underliggande data) visas och ändras i en webbläsare.')),
'rbldnsd':('Liten namnserverdemon för DNSBL',
 wrap('rbldnsd är en liten auktoritativ DNS-namnserver som enbart är avsedd att tillhandahålla DNS-baserade spärrlistor (DNSBL). Den kan hantera både IP-baserade och namnbaserade spärrlistor.')),
'rickslab-gpu-utils':('Justering och övervakning av AMD GPU-prestanda',
 wrap('En uppsättning verktyg för att övervaka AMD GPU-prestanda och ändra kontrollinställningar.')+P+wrap('Se användarhandboken för att justera parametern featuremask för starthanteraren grub.')),
'ruby-em-websocket':('Asynkron WebSocket-server för Ruby baserad på EventMachine',
 wrap('Det här är en asynkron WebSocket-server baserad på Ruby och EventMachine som stöder alla WebSocket-protokoll.')+P+wrap('Biblioteket är ett beroende för Jekyll, en enkel statisk webbplatsgenerator med bloggfunktioner.')),
'ruby-rainbow':('Utökning av Rubys String-klass för färgad text i ANSI-terminaler',
 wrap('Rainbow utökar Rubys strängklass så att text kan färgläggas i ANSI-terminaler. Det lägger till metoder till klassen String som gör det möjligt att använda förgrunds- och bakgrundsfärger, fetstil, kursiv stil, understrykning, blinkning, invertering, döljning och återställning av text i ANSI-terminaler.')),
'sendxmpp':('XMPP-verktyg (Jabber) för kommandoraden',
 wrap('sendxmpp är ett Perl-skript för att skicka XMPP-meddelanden (Jabber) i textform, ungefär som mail(1) och sendmail(1) gör för e-post.')+P+wrap('sendxmpp är användbart för att övervaka fjärrservrar (det kan skicka varningar via XMPP-meddelanden) och bevaka incheckningsmeddelanden från versionshanteringssystem (VCS). Utvecklarna är då alla anslutna till ett XMPP-chattrum dit meddelandena skickas.')+P+wrap('XMPP är ett öppet, icke-proprietärt protokoll för snabbmeddelanden. Se www.jabber.org för mer information.')),
'stepic':('Steganografi i bilder för Python 3',
 wrap('En Python 3-modul och ett kommandoradsverktyg för att dölja godtyckliga data i bilder genom att ändra färgerna något. Ändringarna är i allmänhet omärkliga för människor men kan upptäckas av maskiner. Fungerar med RGB-, RGBA- och CMYK-bilder.')),
'tokei':('Visa statistik om din kod',
 wrap('Tokei visar antalet filer, det sammanlagda antalet rader, kodrader, kommentarer och tomma rader i filerna, grupperade efter språk. Över 150 språk och olika filändelser stöds.')+P+wrap('Flera utdataformat stöds: CBOR, JSON, YAML.')+P+wrap('Flerradskommentarer och nästlade kommentarer hanteras korrekt, liksom kommentarer i strängar (de räknas inte).')),
}
science={
'biology':'biologi','chemistry':'kemi','dataacquisition':'datainsamling',
'dataacquisition-dev':'utveckling inom datainsamling','distributedcomputing':'distribuerad databehandling',
'economics':'ekonomi','electrophysiology':'elektrofysiologi','electronics':'elektronik',
'engineering':'teknik','engineering-dev':'utveckling av tekniska tillämpningar',
'financial':'finansiell teknik','geography':'geografi','geometry':'geometri',
'highenergy-physics':'högenergifysik','highenergy-physics-dev':'utveckling av tillämpningar inom högenergifysik',
'linguistics':'lingvistik','machine-learning':'maskininlärning','mathematics':'matematik',
'mathematics-dev':'utveckling av matematiska tillämpningar','meteorology':'meteorologi och klimat',
'meteorology-dev':'utveckling av meteorologiska tillämpningar och klimattillämpningar',
'nanoscale-physics':'fysik på nanometerskalan','nanoscale-physics-dev':'utveckling inom nanofysik',
'neuroscience-cognitive':'kognitiv neurovetenskap','neuroscience-datasets':'neurovetenskapliga datamängder',
'neuroscience-modeling':'modellering av neurala system','physics':'fysik',
'physics-dev':'utveckling av fysiktillämpningar','psychophysics':'psykofysik',
'robotics':'robotik','robotics-dev':'utveckling inom robotik','simulation':'simulering',
'social':'samhällsvetenskap'}
common={'imageanalysis':'bildanalys','imageanalysis-dev':'utveckling av bildanalystillämpningar',
'numericalcomputation':'numerisk beräkning','presentation':'presentation',
'statistics':'statistik','tools':'olika verktyg som är användbara inom vetenskap',
'typesetting':'typsättning','viewing':'visning','viewing-dev':'utveckling av visningstillämpningar'}
def science_list(mapping):
 return bullets(['science-'+k+' – paket för '+v for k,v in mapping.items()],'*')
REVIEW['science-config']=('Konfigurationspaket för Debian Science',
 wrap('Det här paketet tillhandahåller den grundläggande infrastrukturen för alla science-*-paket och behövs av dem.')+P+
 wrap('Det här är de vetenskapsrelaterade metapaketen i Debian Science-projektet:')+P+science_list(science)+P+
 wrap('Det här är metapaket för gemensamma verktyg inom alla vetenskaper:')+P+science_list(common)+P+
 wrap('Observera att alla dessa paket är så kallade metapaket. Det innebär att de inte är körbara program utan endast länkar till andra paket. På så sätt får du enkelt det mesta av den fria vetenskapliga programvara som finns tillgänglig i Debian.'))
