"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-showinfilemanager':('Öppna systemets filhanterare och välj vid behov filer i den',
 wrap('Syftet är att markera filerna i filhanteraren så att användaren snabbt kan göra något med dem, samtidigt som själva filerna förblir oöppnade.')+P+
 wrap('Fungerar vid anrop från kommandoraden eller inifrån ett Python 3-skript. Det är plattformsoberoende, stöder 19 filhanterare och fungerar i version 1 och 2 av Windows Subsystem for Linux (WSL).')),
'python3-svg.path':('SVG-banobjekt och tolk för Python 3',
 wrap('I SVG (Scalable Vector Graphics) används banor för att rita konturerna av enkla eller sammansatta former. svg.path är en samling objekt som implementerar bankommandona i SVG (Line, Arc, QuadraticBezier, CubicBezier) samt en tolk för SVG-bandefinitioner.')+P+
 wrap('Det här paketet innehåller modulerna för Python 3.')),
'python3-trx-python':('Implementation av filformatet TRX för traktografidata',
 wrap('TRX är ett filformat för traktografi som utformats för att underlätta utbyte av datamängder, samverkan och analyser i framkant. Det fungerar som en gemenskapsdriven ersättning för de otaliga befintliga filformaten.')+P+
 wrap('Det här paketet innehåller Python-implementationen av filformatet trx.')),
'python3-ufl-legacy':('Äldre version av det enhetliga språket för formkompilatorer (Python 3)',
 wrap('UFL (Unified Form Language) är ett enhetligt språk för att definiera variationsformer avsedda för finita element-diskretisering. Närmare bestämt definierar det ett fast gränssnitt för att välja finita elementrum och definiera uttryck för svaga former i en notation som ligger nära matematisk notation. Formkompilatorerna FFC och SyFi använder UFL som slutanvändargränssnitt och producerar UFC-implementationer som utdata.')+P+
 wrap('Det här paketet installerar det äldre biblioteket (2022) för Python 3 som används av de äldre FEniCS-paketen ffc och dolfin. Python-paketet har bytt namn till ufl_legacy i stället för ufl.')),
'quakespasm':('Motor för iD Softwares Quake',
 wrap('QuakeSpasm är en Unix-anpassad Quake-motor baserad på SDL-porteringen av det populära FitzQuake. Den innehåller några nya funktioner och viktiga rättningar och strävar efter portabilitet och korrekthet.')+P+
 wrap('Det här paketet innehåller inga datafiler. För att använda det behöver du installera de kommersiella Quake-datafilerna eller fria alternativ som OpenQuartz.')+P+
 wrap('Motorn används vanligtvis via ett skript som startar den med en viss datamängd, exempelvis den som finns i paketet ”quake”.')),
'rapid-photo-downloader':('Importverktyg för foton från kameror, minneskort och andra enheter',
 wrap('Rapid Photo Downloader kan användas av både yrkesfotografer och amatörer för att hämta foton och videor från flera kameror, minneskort och bärbara lagringsenheter samtidigt. Det erbjuder många flexibla, användardefinierade alternativ för att skapa undermappar, byta namn på foton och videor samt säkerhetskopiera dem.')),
'readsb':('Mode-S/ADSB/TIS-avkodare för RTLSDR, BladeRF, Modes-Beast och GNS5894',
 wrap('Som tidigare förgrening av dump1090-fa använder readsb dess kodbas, men utvecklingen fortsätter som ett fristående projekt med nytt namn. Readsb kan samexistera med dump1090-fa på samma värdsystem och använder eller ändrar inte dess resurser.')+P+
 wrap('Båda programmen kan dock inte dela samma mottagarenhet samtidigt.')),
'ruby-ipaddr':('Klass för att hantera IP-adresser i Ruby',
 wrap('IPAddr tillhandahåller en uppsättning metoder för att hantera en IP-adress. Både IPv4 och IPv6 stöds.')),
'ruby-open4':('Bibliotek för att hantera underprocesser i Ruby',
 wrap('Open4 låter dig öppna en underprocess med handtag för pid, stdin, stdout och stderr och enkelt hantera underprocesser och deras in- och utmatningshandtag.')),
'ruby-rqrcode':('Ruby-bibliotek för att koda QR-koder (tvådimensionella streckkoder)',
 wrap('rQRCode är ett fristående bibliotek skrivet helt i Ruby för att generera QR-koder (tvådimensionella streckkoder). Det enkla gränssnittet låter dig skapa QR-datastrukturer som är klara att visas på valfritt sätt.')),
'ruby-rqrcode-core':('Ruby Gem-bibliotek för att koda QR-koder',
 wrap('rqrcode_core är ett Ruby-bibliotek för att koda QR-koder. Det enkla gränssnittet, utan körningsberoenden, låter dig skapa QR-datastrukturer.')),
'screenkey':('Verktyg för att visa tangenttryckningar i skärminspelningar',
 wrap('Screenkey är ett verktyg för skärminspelningar som visar dina tangenttryckningar. Det är inspirerat av Screenflick för Mac OS och byggde ursprungligen på projektet key-mon.')+P+
 wrap('Det är användbart för att skapa skärminspelningar och också ett kraftfullt pedagogiskt verktyg.')),
}
