"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'maven-repo-helper':('Hjälpverktyg för att inkludera Maven-metadata i Debian-paket',
 wrap('Det här paketet gör det möjligt för Debian-paket som inte använder Maven i byggprocessen att tillhandahålla och installera Maven-POM-filer och bibliotek i förrådet /usr/share/maven-repo.')+P+
 wrap('Paket som byggs med Maven (med maven-debian-helper) får nytta av detta eftersom många av deras beroenden redan är paketerade i Debian men saknar nödvändiga metadata (Maven POM) som Maven behöver när det använder beroendena.')+P+
 wrap('En handledning finns på /usr/share/doc/maven-repo-helper/tutorial.html')),
'mimedefang':('E-postfilterprogram för sendmail',
 wrap('MIMEDefang är ett e-postfilterprogram som bearbetar alla meddelanden som skickas via Sendmail. Det delar upp MIME-meddelanden med flera delar i deras komponenter och kan ta bort eller ändra delarna innan det sätter ihop meddelandet igen och skickar det vidare.')),
'pipewire-libcamera':('Övergångspaket för libspa-0.2-libcamera',
 wrap('PipeWire är en server och ett API i användarrymden för att hantera multimedierörledningar.')+P+
 wrap('Det här är ett övergångspaket för libspa-0.2-libcamera. Det kan tas bort utan risk.')),
'python3-gavo':('Publiceringssvit för datacenter i det virtuella observatoriet',
 wrap('Data Center Helper Suite (DaCHS) är en samling Python-moduler (med några undantag) som hjälper dig att konfigurera och driva ett datacenter som följer VO. Delar av koden är också användbara för klientprogram.')+P+
 wrap('För närvarande stöder DaCHS de flesta DAL-protokollen (SIAP, SCS, TAP), formulärbaserade gränssnitt, ett publiceringsregister, ADQL och några andra mindre framträdande VO-standarder samt datahantering för olika slags indata.')),
'python3-gavo-stc':('IVOA-bibliotek för rymd-, tids- och koordinatinformation (STC)',
 wrap('Det här biblioteket hanterar rumslig och tidsmässig information inom det virtuella observatoriet (VO) enligt STC-rekommendationen från IVOA (International Virtual Observatory Alliance).')+P+
 wrap('VO har två implementationer för STC-metadata, en i XML som kallas STC-X och en linjär strängimplementation som kallas STC-S. Biblioteket stöder generering och tolkning av STC-S-uttryck och STC-X-dokument. Det innehåller också olika hjälpfunktioner för omvandling mellan jordbundna koordinatsystem, hantering av himmelskoordinater, tolkning och omvandling av tid samt definition och omvandling av enheter i STC.')),
'python3-gavo-votable':('Bibliotek för att läsa och skriva VOTable',
 wrap('Formatet VOTable definieras av International Virtual Observatory Alliance (IVOA) för att underlätta datautbyte inom astronomin. Biblioteket implementerar större delen av specifikationen och erbjuder enkla och avancerade strömmande gränssnitt. En enkel klient för att fråga TAP-servrar ingår också.')),
'python3-genshi':('Python-mallmotor baserad på XML för Python 3.x',
 wrap('Genshi är ett Python-bibliotek som tillhandahåller en integrerad uppsättning komponenter för att tolka, generera och bearbeta HTML- eller XML-innehåll på ett enhetligt sätt. Huvudfunktionen är ett mallspråk som är starkt inspirerat av Kid.')),
'python3-ifcopenshell':('Bibliotek för arbete med Industry Foundation Classes-data (IFC)',
 wrap('Fullständigt stöd för tolkning finns för IFC2x3 TC1, IFC4 Add2 TC1, IFC4x1, IFC4x2 och IFC4x3 Add2. Omfattande geometriskt stöd är implementerat för versionerna IFC2x3 TC1 och IFC4 Add2 TC1. Det går att utöka stödet till godtyckliga IFC-scheman vid kompilering med C++ och vid körning med Python.')+P+
 wrap('Python-bindningar för biblioteket ifcopenshell.')),
'python3-multiprocess':('Förbättrad flerprocess- och flertrådskörning i Python',
 wrap('Multiprocess är en förgrening av multiprocessing och utvecklas som en del av pathos. Det använder dill för att serialisera objekt.')+P+
 wrap('Multiprocessing är ett paket för Python som stöder att skapa processer med API:et för standardbibliotekets threading-modul. multiprocessing distribueras i Pythons standardbibliotek.')+P+
 wrap('Funktioner:')+'\n'+bullets([
 'Objekt kan överföras mellan processer med rör eller köer med flera producenter och konsumenter.',
 'Objekt kan delas mellan processer med en serverprocess eller, för enkla data, delat minne.',
 'Motsvarigheter till alla synkroniseringsprimitiver i threading finns tillgängliga.',
 'Klassen Pool gör det enkelt att skicka uppgifter till en grupp arbetsprocesser.'],'*')+P+
 wrap('Multiprocess ingår i pathos, ett Python-ramverk för heterogen beräkning. multiprocess utvecklas aktivt, så synpunkter, felrapporter, kommentarer och förslag uppskattas.')),
'python3-pamela':('PAM-gränssnitt med ctypes',
 wrap('Ännu ett Python-omslag för PAM')+P+
 wrap('Det verkar finnas gott om Python-omslag för PAM som sedan har övergivits. Det här förrådet förenar två separata initiativ:')+P+
 '  - [gnosek/python-pam](https://github.com/gnosek/python-pam)\n'+
 '    - lägger till omslag för några fler anrop, exempelvis öppning av sessioner\n'+
 '    - ger PamError vid fel i stället för att returnera False, med informativa\n      felmeddelanden\n'+
 '  - [simplepam](https://github.com/leonnnn/python3-simplepam)\n'+
 '    - lägger till stöd för Python 3\n'+
 '    - återställer autentiseringsuppgifter efter autentisering, tydligen för\n      Kerberos-användare'),
'python3-rich-rst':('Visuell reStructuredText-renderare för rich',
 wrap('Ett tillägg till biblioteket rich som låter dig återge dokument i reStructuredText (eller RST) med ett rikt, interaktivt utseende direkt i terminalen. Paketets huvudfunktion är att förbättra visningen av RST-dokument genom att omvandla innehållet till ett visuellt tilltalande format, liknande vad rich Markdown gör för Markdown-filer.')+P+
 wrap('Huvudfunktioner:')+'\n'+bullets([
 'Rendering av RST-element: Paketet stöder rendering av 75 reStructuredText-element, däribland rubriker, listor, kodblock, länkar och tabeller. Det ger ett användarvänligt gränssnitt för att läsa RST-dokument i terminalen.',
 'Kommandoradsgränssnitt (CLI): Det går att visa .rst-filer direkt i terminalen med CLI.'])),
'python3-sh':('Python 3-gränssnitt för underprocesser',
 wrap('sh (tidigare pbs) är en fullfjädrad ersättare för subprocess som låter dig anropa valfritt program som om det vore en funktion:')+P+
 '  from sh import ifconfig\n  print(ifconfig("eth0"))'+P+
 wrap('sh är ingen samling systemkommandon som implementerats i Python.')),
}
