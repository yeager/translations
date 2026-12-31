#!/usr/bin/env python3
"""Source-compared Swedish drafts. Unlisted entries remain on hold."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
T={
'libkf6idletime-dev':('Utvecklingshuvudfiler för kidletime-biblioteket','Det här paketet innehåller utvecklingsfiler för att bygga programvara som använder bibliotek från KDE-ramverket kidletime.'),
'libxml-compile-perl':('Perl-modul för översättning mellan XML och Perl med XML-scheman','Många professionella program bearbetar XML-meddelanden enligt en formell specifikation uttryckt i XML-scheman. XML::Compile översätter mellan XML och Perl med hjälp av sådana scheman. Perl-programmet behöver bara hantera ett träd av kapslade HASH- och ARRAY-strukturer och behöver inte förstå namnutrymmen eller andra besvärliga detaljer i XML och scheman.'),
'libxml-libxml-lazybuilder-perl':('Enkelt sätt att skapa XML-dokument för XML::LibXML','XML::LibXML är ett Perl-gränssnitt till GNOME-biblioteket libxml2.\n\nModulen XML::LibXML::LazyBuilder minskar arbetsinsatsen vid användning av XML::LibXML genom att låta utvecklare skriva kortfattade, kapslade strukturer som utvärderas till XML::LibXML-objekt.'),
'libxml-parser-lite-perl':('Lättviktig XML-parser baserad på reguljära uttryck','XML::Parser::Lite tillhandahåller en XML-parser med ett gränssnitt som liknar XML::Parser. Även om inte alla återanrop stöds bör den kunna användas på samma sätt som XML::Parser.\n\nReguljära uttryck och split kan inte användas i återanropen. Det beror på en begränsning i Perls implementation av reguljära uttryck, som inte är återinträdesbar.'),
'libxml-rss-libxml-perl':('Modul för att skapa, analysera och uppdatera RSS-filer med XML::LibXML','XML::RSS::LibXML använder XML::LibXML (libxml2) för att analysera RSS i stället för XML::RSS:s XML::Parser (expat), samtidigt som den försöker behålla gränssnittskompatibiliteten med XML::RSS.\n\nXML::RSS är ett mycket praktiskt verktyg men tyvärr inte den mest resurssnåla eller effektiva RSS-parsern, särskilt i en långlivad process.\n\nAnvänd modulen när du har höga prestandakrav vid arbete med RSS-filer.'),
'python3-aiohttp-cors':('Stöd för Cross Origin Resource Sharing (CORS) i aiohttp','Biblioteket aiohttp_cors implementerar stöd för Cross Origin Resource Sharing (CORS) för aiohttp, en asynkron HTTP-server som drivs av asyncio.'),
'python3-astroalign':('Astrometrisk registrering av bilder utan WCS-information','Astroalign är en Python-modul som försöker linjera två astronomiska stjärnbilder, särskilt när WCS-information saknas.\n\nDet görs genom att hitta liknande stjärnfigurer med tre punkter (trianglar) i båda bilderna och härleda den affina transformationen mellan dem.\n\nGenerella registreringsrutiner försöker matcha särdragspunkter med hjälp av hörndetektering för att fastställa vilka punkter som motsvarar varandra. Detta fungerar vanligen dåligt för astronomiska stjärnbilder eftersom stjärnor har mycket lite beständig struktur och därför i allmänhet är omöjliga att skilja åt. Matchning av stjärnfigurer är robustare och ligger närmare människans sätt att matcha stjärnbilder.'),
'python3-biplist':('Python 3-bibliotek för att läsa och skriva binära plist-filer för Mac OS X','biplist är en parser och generator för binära plist-filer i Python. Binära egenskapslistor (plist) ger ett snabbare och mindre serialiseringsformat för egenskapslistor i Mac OS X. Biblioteket genererar binära plist-filer som kan läsas av Mac OS X, iOS och andra klienter.\n\nDet här paketet innehåller Python 3-versionen av biplist.'),
'python3-braceexpand':('Klammerutvidgning i Bash-stil för Python','Paketet implementerar klammerutvidgning enligt Bash-dokumentationen.\n\nFunktionen braceexpand returnerar en iterator över de utvidgningar som genereras från ett mönster.'),
'python3-btrfsutil':('Verktyg för kontrollsummor och kopiering vid skrivning i filsystem (Python 3-bindningar)','Btrfs är ett filsystem för Linux som använder kopiering vid skrivning och syftar till att erbjuda avancerade funktioner med fokus på feltolerans, reparation och enkel administration.\n\nDet här paketet innehåller Python 3-bindningar.'),
'python3-coverage-test-runner':('Underkänn enhetstester i Python om inte alla satser testas','Det här paketet innehåller Python-modulen CoverageTestRunner som kör enhetstester implementerade med unittest i Pythons standardbibliotek. Den kör dem med coverage.py (i paketet python-coverage) och underkänner testet om inte alla satser täcks.'),
'python3-cson':('Python-parser för CoffeeScript Object Notation (CSON)','CoffeeScript Object Notation liknar JSON men används för CoffeeScript-objekt. Det här paketet innehåller en Python-parser för CSON.'),
'python3-defconqt':('Qt-objekt för användning i defcon-program','Paketet tillhandahåller Qt-objekt från defcon i teckensnittsredigeraren trufont.'),
}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-044.json').read_text()):
 if r['package'] not in T:continue
 short,long=T[r['package']]
 long='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in long.split('\n\n'))
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, identifiers and paragraph structure.'))
(root/'DDTP-ubuntu-proposals-044.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Compared',len(out),'held',20-len(out))
