"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'nagstamon':('Nagios-statusövervakare för systembrickan eller skrivbordet',
 wrap('Nagstamon är en statusövervakare för Nagios som visas i systembrickan eller på skrivbordet (GNOME, KDE) som ett flytande statusfält för att i realtid informera dig om statusen för nätverket som övervakas av Nagios och vissa av dess derivat. Det går att ansluta till flera servrar för Nagios, Icinga, Opsview, Centreon, Op5Monitor, Checkmk Multisite, Thruk, Zabbix och Zenoss. Händelser kan hanteras genom direkt åtkomst till värdar eller tjänster som har fel.')),
'ndctl':('Verktyg för att hantera nvdimm-delsystemet',
 wrap('Delsystemet nvdimm definierar en enhetsmodell i kärnan och ett gränssnitt för styrmeddelanden för plattformens NVDIMM-resurser, exempelvis dem som definieras av ACPI 6+ NFIT (NVDIMM Firmware Interface Table).')+P+
 wrap('Det här paketet innehåller ett verktyg för att hantera nvdimm-delsystemet (enheter för icke-flyktigt minne) i Linux-kärnan.')),
'pppoeconf':('Konfigurerar PPPoE/ADSL-anslutningar',
 wrap('Lättanvänt verktyg för den första konfigurationen av en DSL-anslutning (PPPoE).')),
'pyspf-milter':('Modernt milter-filter för SPF-kontroll',
 wrap('pyspf-milter är ett fullfjädrat milter-filter för SPF-kontroll. Det innehåller flera metoder för tillåtelselistor och policyalternativ för att stödja ett brett spektrum av systemkrav. Det är implementerat helt i Python och använder modulen python-spf. SPF:s webbplats är http://www.openspf.net/. Det har uppdaterats för att stödja RFC 7208.')),
'python3-dolfinx-real':('Python-gränssnitt för DOLFIN (Python 3)',
 wrap('DOLFIN är FEniCS-projektets gränssnitt för Python och C++ för automatiserad lösning av differentialekvationer. Det tillhandahåller en enhetlig problemlösningsmiljö (PSE) för ordinära och partiella differentialekvationer. Viktiga funktioner är ett enkelt, enhetligt och intuitivt objektorienterat API, automatisk och effektiv utvärdering av variationsformer, automatisk och effektiv sammansättning av linjära system samt stöd för allmänna familjer av finita element.')+P+
 wrap('Det här paketet innehåller Python-gränssnittet för DOLFIN (Python 3).')+P+
 wrap('Det här är nästa generation av libdolfinx-dev (DOLFIN-X). Den äldre versionen av DOLFIN tillhandahålls av python3-dolfin.')),
'python3-ftputil':('FTP-klientbibliotek på hög nivå för Python',
 wrap('Ett FTP-klientbibliotek på hög nivå för programspråket Python. ftputil implementerar ett virtuellt filsystem för åtkomst till FTP-servrar och kan skapa filliknande objekt för fjärrfiler. Biblioteket stöder många funktioner som liknar dem i modulerna os, os.path och shutil. ftputil har hjälpfunktioner för villkorlig upp- och nedladdning och hanterar FTP-klienter och servrar i olika tidszoner.')),
'python3-jplephem':('Använd en JPL-efemerid för att förutsäga planeters positioner',
 wrap('Det här paketet kan läsa in och använda en efemerid från Jet Propulsion Laboratory (JPL) för att förutsäga position och hastighet för en planet eller annan kropp i solsystemet. Det stöder för närvarande binära SPK-filer (filändelsen ”.bsp”), som de som distribueras av Jet Propulsion Laboratory, av följande typer:')+P+
 bullets(['Typ 2: positioner lagras som Chebyshevpolynom, och hastigheten härleds genom att beräkna deras derivata.','Typ 3: både positioner och hastigheter lagras uttryckligen som Chebyshevpolynom.','Typ 9: en serie diskreta positioner och hastigheter med separata tidsstämplar som inte behöver vara jämnt fördelade. För närvarande stöds bara linjär interpolation, det vill säga efemerider av typ 9 med polynomgrad 1 och inga högre grader.'],'*')+P+
 wrap('Även om en efemerid inte är av någon av typerna ovan går det att använda jplephem för att läsa dess textkommentar och lista segmenten i den.')),
'python3-libnbd':('Klientbibliotek för Network Block Device, Python 3-bindningar',
 wrap('NBD, Network Block Device, är ett protokoll för åtkomst till blockenheter (hårddiskar och liknande) över ett nätverk.')+P+
 wrap('Det här är NBD-klientbiblioteket i användarrymden, ett enkelt bibliotek för att skriva NBD-klienter.')+P+
 wrap('Det här paketet innehåller Python 3-bindningar och nbdsh, ett interaktivt skal.')),
'python3-mailman-hyperkitty':('Mailman3-insticksmodul för att arkivera e-post med HyperKitty',
 wrap('Mailman3 låter valfri programvara arkivera e-post som skickas till dess sändlistor, förutsatt att det finns en insticksmodul som kan läsas in av Mailman3 och kommunicera med programvaran på rätt sätt. Den här modulen innehåller en arkiveringsmodul för Mailman3 som skickar e-post till HyperKitty, Mailman3:s officiella webbarkiv.')),
'python3-yamlordereddictloader':('Inläsare och utmatningsmodul för PyYAML som bevarar nyckelordningen',
 wrap('Den här modulen tillhandahåller en inläsare och en utmatningsmodul för PyYAML som bevarar ordningen på poster när en fil läses in genom att lägga dem i OrderedDict-objekt, och hanterar OrderedDict-objekt när data skrivs till en fil.')+P+
 wrap('Inläsaren bygger på en diskussion på Stack Overflow (tack till Eric Naeseth):')+'\n'+
 '  http://stackoverflow.com/questions/5121931/in-python-how-can-you-load-yaml-mappings-as-ordereddicts#answer-5121963'+P+
 wrap('Det här paketet installerar biblioteket för Python 3 och är redan föråldrat (DEPRECATED). Projektet Phynix/yamlloader tillhandahåller en förbättrad version av biblioteket med enhetstester och prestandaförbättringar genom åtkomst till C-implementationen av PyYAML, och utvecklas mer aktivt. Använd det!')+P+
 wrap('Det här paketet är ett beroende för python-airr.')),
'qcontrol':('Maskinvarustyrning för QNAP Turbo Station-enheter',
 wrap('Gör det möjligt att skicka kommandon till mikrokontrollern i enheter som stöds, exempelvis för att ändra lysdioder eller låta en summer ljuda.')+P+
 wrap('Beroende på enheten kan det också övervaka exempelvis knapptryckningar eller temperatur, med händelser som utlöser åtgärder definierade i konfigurationsfilen. Enheterna som stöds för närvarande är QNAP TS-109, QNAP TS-11x, QNAP TS-12x, QNAP TS-209, QNAP HS-210, QNAP TS-21x, QNAP TS-22x, QNAP TS-409, QNAP TS-409U, QNAP TS-41x, QNAP TS-42x samt Synology Diskstation och Rackstation.')),
'regionset':('Visa och ändra regionkoden för DVD-enheter',
 wrap('Regionset är ett litet verktyg som visar och ställer in region-/zonsinställningen för en DVD-enhet, så att den kan dekryptera DVD-skivor som säljs i det geografiska området. Maskinvaruleverantörer begränsar ofta antalet sådana ändringar, men inställningen måste göras minst en gång på en helt ny enhet.')),
}

# Preserve the source paragraph boundaries.
short, long = REVIEW['python3-mailman-hyperkitty']
long = long.replace(' Den här modulen', '\n .\n Den här modulen')
# Reflow each paragraph independently after splitting at the sentence boundary.
long = wrap(long.split('\n .\n')[0].strip()) + P + wrap(long.split('\n .\n')[1].strip())
REVIEW['python3-mailman-hyperkitty'] = short, long
short, long = REVIEW['qcontrol']
long = long.replace(' Enheterna som stöds', '\n .\n Enheterna som stöds')
parts = long.split('\n .\n')
REVIEW['qcontrol'] = short, P.join(wrap(p.strip()) for p in parts)
