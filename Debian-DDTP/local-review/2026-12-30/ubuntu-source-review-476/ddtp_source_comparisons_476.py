"""Contextual source comparisons using exact paragraph hints."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'libcdio-cdda-dev': ('Bibliotek för läsning och styrning av digitala ljud-CD-skivor (utvecklingsfiler)',
  wrap('Det här paketet innehåller utvecklingsfiler (huvudfiler och statiskt bibliotek) för biblioteket libcdio-cdda.')+
  P+wrap('Det här biblioteket är avsett för att läsa och styra digitala ljud-CD-skivor. Det spelar inte upp skivorna utan läser dem enbart digitalt. Eftersom det använder libcdio som bakände stöder det samma slags CDROM-enheter och skivavbilder som libcdio.')),
 'rhino': ('JavaScript-motor skriven i Java',
  wrap('Rhino är en implementation av språket JavaScript som är helt skriven i Java. Den bäddas vanligtvis in i Java-program för att ge slutanvändare stöd för skript.')),
 'wcatalan': ('Katalanska ordboksord för /usr/share/dict',
  wrap('Paketet tillhandahåller filen /usr/share/dict/catala som innehåller en alfabetisk lista över katalanska ord.')+
  P+wrap('Den sammanställdes av Joan Moratinos med data från olika källor.')),
 'python3-mlt': ('Multimediaramverket MLT (Python-bindningar)',
  wrap('MLT är ett multimediaramverk med öppen källkod som har utformats och utvecklats för TV-sändningar. Det erbjuder verktyg för programföretag, videoredigerare, mediespelare, omkodare, webbsändare och många andra typer av program. Funktionerna tillhandahålls genom körklara verktyg, komponenter för att skapa XML och ett utbyggbart API baserat på insticksmoduler.')+
  P+wrap('Det här paketet innehåller Python-bindningarna för mlt-paketet.')),
 'pamu2fcfg': ('Kommandoradsverktyg för PAM-modulen U2F',
  wrap('Universal 2nd Factor (U2F) är en autentiseringsmekanism som stärker andra autentiseringsmetoder. Med denna PAM-modul kan en U2F-enhet krävas för autentisering.')+
  P+wrap('Paketet innehåller kommandoradsverktyget pamu2fcfg som genererar den information som libpam-u2f behöver för att utföra U2F-autentisering.')),
 'plasma-sdk': ('Utvecklingsmiljö för Plasma-komponenter',
  wrap('En liten utvecklingsmiljö för Plasma-komponenter som Widgets, Runners och Dataengines.')+
  P+wrap('Det här paketet ingår i KDE Plasma.')),
 'featherpad-l10n': ('Översättningsfiler för featherpad',
  wrap('FeatherPad är en resurssnål redigerare för ren text, skriven i Qt. Den fungerar oberoende av skrivbordsmiljö och har alla funktioner man kan förvänta sig av en modern redigerare.')+
  P+wrap('Det här paketet innehåller de översättningsfiler som featherpad behöver.')),
 'libhdf4-dev': ('Utvecklingsfiler för Hierarchical Data Format',
  wrap('HDF är ett filformat för flera objekt för lagring och överföring av grafiska och numeriska data, främst använt inom vetenskapliga beräkningar. HDF stöder flera olika datamodeller, däribland flerdimensionella fält, rasterbilder och tabeller. Var och en definierar en specifik sammansatt datatyp och tillhandahåller ett API för att läsa, skriva och organisera data och metadata. Nya datamodeller kan läggas till av HDF-utvecklarna eller användarna.')+
  P+wrap('Paketet innehåller utvecklingsmaterial, bland annat filer och ett statiskt bibliotek för HDF-paketet samt några referensmansidor för HDF:s API.')),
 'libxml-light-ocaml-dev': ('Enkel XML-tolk och XML-skrivare för OCaml (utvecklingspaket)',
  wrap('Det här är en XML-tolk och XML-skrivare som underlättar tolkning av enkla XML-dokument till OCaml-datastrukturer och utskrift av dem till XML-dokument igen.')+
  P+wrap('Den stöder också DTD.')),
}
_s,_l=REVIEW['plasma-sdk']
REVIEW['plasma-sdk']=('IDE för utveckling av Plasma-komponenter',
 wrap('En liten integrerad utvecklingsmiljö (IDE) för Plasma-komponenter som Widgets, Runners och Dataengines.')+
 P+wrap('Det här paketet ingår i KDE Plasma.'))
