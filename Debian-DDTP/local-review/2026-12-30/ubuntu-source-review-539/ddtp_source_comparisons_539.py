"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'libhtml-stripscripts-perl':('Modul för att ta bort skript från HTML',
 wrap('HTML::StripScripts är en Perl-modul som neutraliserar skriptkonstruktioner i HTML och lämnar kvar så mycket som möjligt av uppmärkningen som inte är skript. Det gör att webbprogram kan visa HTML från en opålitlig källa utan att införa sårbarheter för skript över flera webbplatser (XSS).')+P+
 wrap('Processen bygger på tillåtelselistor för taggar, attribut och attributvärden. Metoden ger bäst skydd mot förklädda skriptkonstruktioner som döljs i skadliga HTML-dokument.')+P+
 wrap('Förutom att ta bort skriptkonstruktioner ser modulen till att varje starttagg har en matchande sluttagg och att taggarna är korrekt nästlade.')+P+
 wrap('Du kommer troligen att använda HTML::StripScripts::Parser i stället för att använda den här modulen direkt (se libhtml-stripscripts-parser-perl).')),
'libhtml-treebuilder-libxml-perl':('Gränssnitt för libxml kompatibelt med HTML::TreeBuilder och XPath',
 wrap('HTML::TreeBuilder::XPath är ett libxml-baserat gränssnitt kompatibelt med HTML::TreeBuilder, som kan vara långsamt för stora dokument.')+P+
 wrap('HTML::TreeBuilder::LibXML är en direkt ersättare för HTML::TreeBuilder::XPath.')+P+
 wrap('Den här modulen implementerar inte alla API:er för HTML::TreeBuilder och HTML::Element, men tillräckligt många metoder är definierade för att moduler som Web::Scraper ska fungera.')),
'libmp3-info-perl':('Modul för att ändra och hämta information från MP3-ljudfiler',
 wrap('AVRÅDANDE (DEPRECATION NOTICE): Överväg att använda Audio::Scan i stället (av samma författare, paketerat som libaudio-scan-perl, se https://rt.cpan.org/Public/Bug/Display.html?id=45143)')+P+
 wrap('Modulen MP3::Info tillhandahåller funktioner för att ändra informationstaggar i MP3-filer och hämta teknisk information från dem.')+P+
 wrap('Det här paketet hette tidigare MPEG::MP3Info och har fortfarande ett omslag för program som använder det gamla namnet.')),
'libppix-quotelike-perl':('Modul för att tolka Perl-strängliteraler och liknande konstruktioner',
 wrap('Modulen PPIx::QuoteLike tolkar Perl-strängliteraler och konstruktioner som liknar strängliteraler. Dess främsta syfte är att hitta interpolerade variabler för Perl::Critic-policyer och liknande kod.')),
'libsidutils0':('Hjälpfunktioner för SID-spelare',
 wrap('Det här biblioteket innehåller olika saker som ansetts användbara för alla SID-spelare (emuleringar av C64:s SID-krets (MOS 6581) och CPU (6510)), och som annars verkar återuppfinnas av varje spelare. Det används av flera ”spelarprogram”, exempelvis sidplay.')+P+
 wrap('Stöd finns hittills för:')+P+bullets(['Läsare för INI-filer.','Skapande av MD5-nycklar.','Tolkare för databaser med låtlängder.','Tolkare för SID-filterfiler.'],'*')+P+
 wrap('På väg:')+P+bullets(['Tolkare för spellistor (läsning och sparande).','STIL-tolkare.'],'*')),
'libsvgsalamander-java':('SVG-motor för Java',
 wrap('SVG Salamander är en SVG-motor för Java som utformats för att vara liten och snabb och låta programmerare använda den med ett minimum av besvär.')+P+
 wrap('Den är särskilt inriktad på att göra det enkelt att integrera SVG i Java-spel och göra det mycket lättare för konstnärer att utforma 2D-spelinnehåll, från innehållsrika interaktiva menyer till diagram och komplexa animationer.')),
'libterm-size-perl':('Perl-tillägg för att hämta terminalens storlek',
 wrap('Term::Size är en Perl-modul som ger ett enkelt sätt att hämta terminalens storlek, antingen i tecken eller bildpunkter. En filhanterare kan valfritt anges för att hämta bredden och höjden på den tillhörande terminalen.')),
'mpdscribble':('Last.fm-rapporteringsklient för mpd',
 wrap('Klient för Music Player Daemon som samlar information om spelade spår och skickar den till det sociala musiknätverket Last.fm (tidigare Audioscrobbler). Om servrarna för rapportering inte kan nås köas rapporterna och lagras i en diskcache.')+P+
 wrap('Klienten kan också konfigureras för andra scrobblingtjänster som Libre.fm.')+P+
 wrap('Det här paketet innehåller demonen som kan installeras systemomfattande om så önskas.')),
}
