"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'fonts-atarismall':('Mycket litet typsnitt, 4 x 8',
 wrap('Det heter atari small eftersom det utformades för en terminalemulator skriven för en Atari 800. Den hade en bildskärm som var 320 bildpunkter bred, men man ville ha en terminal med 80 kolumner, därav detta typsnitt. Den här versionen har städats upp en del jämfört med originalet. Den har bara en bildpunkts nedhäng för att ge så många bildpunkter som möjligt åt huvuddelen av varje tecken.')),
'fonts-smc-gayathri':('Gayathri, typsnitt för malayalam',
 wrap('Det här paketet tillhandahåller typsnittet Gayathri för malayalamskrift, som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.')),
'gaupol':('Undertextredigerare för textbaserade undertextfiler',
 wrap('Textbaserade undertexter används ofta med DivX-video. Gaupol stöder flera undertextformat och erbjuder funktioner för textkorrigeringar och tidsjusteringar. Gaupols användargränssnitt är utformat med hänsyn till batchbearbetning av flera dokument och smidig översättning.')+P+
 wrap('Format som stöds:')+'\n'+bullets(['Advanced Sub Station Alpha (.ssa)','MicroDVD (.sub)','MPL2 (.txt)','SubRip (.srt)','Sub Station Alpha (.ssa)','SubViewer2 (.sub)','TMPlayer (.txt)'],'*')+P+
 wrap('VobSubs (bildbaserade undertexter som används på DVD-skivor) stöds INTE.')),
'gforth-lib':('Arkitekturberoende filer för GNU Forth Language Environment',
 wrap('Det här är den GNU-liknande implementationen av en programmeringsmiljö för Forth.')+P+
 wrap('Forth är mest känt som ett stackbaserat och helt utbyggbart språk. Varje Forth-miljö tillhandahåller en eller flera ordböcker med fördefinierade ord, och programmering i Forth består i att definiera och köra nya ord som är kombinationer av tidigare definierade ord. Det har sagts att man för alltid ändrar sitt sätt att tänka på programskrivning när man lär sig Forth.')+P+
 wrap('Det här paketet tillhandahåller de arkitekturberoende förkompilerade biblioteken.')),
'gprename':('Komplett massnamnbytare för Linux',
 wrap('GPRename är ett komplett verktyg för att byta namn på filer och kataloger i omgångar. Det kan enkelt ersätta, ta bort, infoga, radera och löpnumrera filer och kataloger med ett grafiskt gränssnitt (GUI).')),
'hunspell-be':('Vitrysk ordlista enligt akademisk ortografi för hunspell',
 wrap('Det här paketet innehåller en vitrysk ordlista för stavningskontrollen hunspell som för närvarande stöds av LibreOffice och Mozilla.')+P+
 wrap('Ordlistan följer den nyare akademiska ortografin.')),
'imapproxy':('Proxy för IMAP-protokollet',
 wrap('IMAP Proxy förmedlar IMAP-transaktioner mellan en IMAP-klient och en IMAP-server. Tanken är att klienten aldrig ska märka att den inte talar med den riktiga IMAP-servern, medan IMAP Proxy cachelagrar serveranslutningar.')+P+
 wrap('IMAP Proxy skrevs som kompensation för webbpostklienter som inte kan upprätthålla beständiga anslutningar till en IMAP-server. De flesta webbpostklienter behöver logga in på en IMAP-server för nästan varje enskild transaktion. Detta beteende kan orsaka allvarliga prestandaproblem på IMAP-servern. IMAP Proxy försöker hantera problemet genom att hålla serveranslutningar öppna en kort stund efter att en webbpostklient loggat ut. När webbpostklienten ansluter igen avgör IMAP Proxy om det finns en cachelagrad anslutning och återanvänder den om möjligt.')),
'libccrtp2t64':('Klassramverk i Common C++ för RTP-paket',
 wrap('GNU ccRTP är en RTP-stack med hög prestanda baserad på GNU Common C++. RTP är internetstandardprotokollet för transport av realtidsdata, inklusive ljud och video. Det kan användas för både medietjänster på begäran och interaktiva tjänster som internettelefoni.')+P+
 wrap('Det här paketet innehåller de delade körningsbiblioteken för GNU ccRTP.')),
'libcgi-formbuilder-perl':('Skapa och bearbeta tillståndsbevarande CGI-formulär enkelt',
 wrap('CGI::FormBuilder är en Perl-modul för att skapa, bearbeta och validera CGI-formulär. Det är en mycket snabb och robust modul med ett överväldigande antal funktioner.')+P+
 wrap('Höjdpunkter:')+P+
 '  * Gör som jag menar (DWIM)\n'+
 wrap('FormBuilder försöker göra det du menar. Ange de fält du bryr dig om så sköter det all tråkig generering och bearbetning av HTML och JavaScript åt dig. Det ger dig också tillbaka de korrekta värden du vill ha och kan till och med automatiskt ge fälten lättlästa namn.')+P+
 '  * Abstraktion av inmatningsfält\n'+
 wrap('Definiera bara dina fält och deras alternativ så avgör FormBuilder den bästa HTML-representationen. Det skapar sedan lämpliga inmatningsfält (text, val, radioknappar med mera) och ändrar även JavaScript-åtgärderna på lämpligt sätt.')+P+
 '  * Enkel hantering av standardvärden\n'+
 wrap('Ange bara en hash med värden som ska användas som standard för fälten. Den genomsöks utan hänsyn till skiftläge och visas i formuläret. Om användaren anger något via CGI som ersätter ett standardvärde får du dessutom rätt värde när du hämtar data med metoden field().')+P+
 '  * Korrekt bevarande av val\n'+
 wrap('Att bevara val är besvärligt (PITA). FormBuilder hanterar korrekt även flera valda värden i en flervalslista, helt integrerat med hanteringen av standardvärden.')+P+
 '  * Robust fältvalidering\n'+
 wrap('Formulärvalidering är besvärligt, och här är FormBuilder till stor hjälp. Det har mängder av inbyggda mönster och genererar till och med stora mängder JavaScript-kod för validering. Det går också att ange egna reguljära uttryck, och FormBuilder kontrollerar även flervalslistor korrekt.')+P+
 '  * Stöd för flera inlämningslägen\n'+
 wrap('FormBuilder låter dig tillförlitligt avgöra om personen klickade på knappen ”Update” eller ”Delete” i formuläret, vilket normalt är besvärligt.')+P+
 '  * Stöd för mallmotorer\n'+
 wrap('FormBuilder kan inbyggt styra flera stora mallmotorer:')+'\n'+
 bullets(['HTML::Template','CGI::FastTemplate','Text::Template','Template Toolkit'],'*')+'\n'+
 wrap('FormBuilder kan hjälpa till att bygga ett komplett formulärprogram med en mall på färre än 20 rader Perl.')+P+
 '  * Internationaliserade, anpassningsbara meddelanden\n'+
 wrap('FormBuilder låter dig anpassa varje enskilt meddelande som skrivs ut för en given lokal.')+P+
 '  * Enkelt gränssnitt\n'+
 wrap('Författaren har specialiserat sig på utformning av användargränssnitt.')+P+
 '  * Omfattande dokumentation'),
'libcommons-beanutils-java':('Apache Commons BeanUtils, verktyg för Java-bönor',
 wrap('Komponenten BeanUtils innehåller en uppsättning Java-klasser med statiska hjälpfunktioner som är användbara för att dynamiskt hantera Java-klasser som följer JavaBeans-specifikationens namnmönster för bönornas egenskaper.')),
'libini4j-java':('Java-API för Windows filformat .ini (bibliotek)',
 wrap('ini4j är ett enkelt Java-API för att hantera konfigurationsfiler i Windows .ini-format. Biblioteket innehåller dessutom en implementation av Java Preferences API baserad på .ini-filen.')),
'libipt2':('Bibliotek för avkodning av Intel Processor Trace',
 wrap('Intels referensimplementation för avkodning av Intel PT.')+P+
 wrap('Se https://software.intel.com/en-us/intel-platform-analysis-library för exempelkod som använder biblioteket.')),
}
