"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'libfuture-xs-perl':('Experimentell XS-implementation av Future',
 wrap('Future::XS tillhandahåller en XS-baserad implementation av klassen Future. Den är för närvarande experimentell och distribueras separat för testning. När den verkar stabil är planen att flytta den till huvuddistributionen av Future och automatiskt läsa in den i stället för den rent Perl-baserade implementationen på system som stöds.')),
 'libjs-jquery-scrollto':('Rulla sidan till en angiven plats med effekter',
 wrap('jQuery.ScrollTo är en insticksmodul som gör det enkelt att rulla sidan dit du vill med några trevliga effekter.')+P+wrap('En demonstration finns på <http://demos.flesler.com/jquery/scrollTo>.')),
 'libmnemonicsetter-java':('Java-bibliotek för automatisk tilldelning av Swing-snabbtangenter',
 wrap('Det här enkla Java-biblioteket genererar snabbtangenter för Swing-menyposter och verktygsfältselement.')+P+wrap('Det har inga beroenden utöver Java 7.')),
 'libounit-ocaml-dev':('Ramverk för enhetstester i OCaml',
 wrap('OUnit är ett ramverk för enhetstester i OCaml, inspirerat av JUnit för Java och HUnit för Haskell.')+P+wrap('OUnit är utformat för att ge dig ett smidigt sätt att skriva tester för din OCaml-kod. Tester kan samlas i testsviter, vilket gör det enkelt att både skriva tester nära koden som undersöks och köra en omfattande samling tester eller valfri del av den.')),
 'libtext-levenshtein-perl':('Implementation av Levenshteins redigeringsavstånd',
 wrap('Text::Levenshtein implementerar Levenshteins redigeringsavstånd. Det mäter hur nära två strängar ligger varandra. Avståndet är antalet ersättningar, borttagningar eller infogningar (”redigeringar”) som behövs för att omvandla den ena strängen till den andra och vice versa. När avståndet mellan två strängar är 0 är de lika.')),
 'mtkbabel':('Verktyg för att hantera i-Blue 747 och kompatibla GPS-dataloggrar',
 wrap('MTKBabel är ett kommandoradsprogram för att använda GPS-dataloggern i-Blue 747. Det bör även fungera med andra GPS-enheter baserade på MediaTek-kretsuppsättningen MTK. Exempelvis är GPS-dataloggrarna Holux M-241 och Holux M-1200E samt 747 A+ GPS Trip Recorder också kända för att fungera.')+P+wrap('Huvudfunktionerna är:')+'\n'+bullets(['Kommandoradsgränssnitt','Spara dataloggen i GPX och rått binärformat','Vid behov hämta alla data, även äldre data som skrivs över','Ändra loggningskriterierna tid, avstånd och hastighet','Ändra loggformat','Starta eller stoppa loggning (START/STOP)','Välj OVERLAP eller STOP när minnet är fullt','Radera internminnet'],'-')),
 'python3-loguru':('Behaglig loggning för Python',
 wrap('Loggning är grundläggande för alla program och underlättar felsökning. Med Loguru är det lika enkelt som from loguru import logger, så användaren har ingen ursäkt att inte logga från början.')+P+
 wrap('Biblioteket är också avsett att göra loggning i Python mindre besvärlig genom att lägga till användbara funktioner som löser problem med standardloggrarna. Att använda loggar i ett program bör vara en självklarhet. Loguru försöker göra det både behagligt och kraftfullt och är klart att använda utan standardkod.')+P+
 bullets(['Ingen Handler, ingen Formatter, ingen Filter, en funktion sköter allt','Enklare filloggning med rotation, lagringstid och komprimering','Modern strängformatering med klammerparenteser','Hantering av undantag i trådar eller huvudprogrammet','Tydlig loggning med färger','Asynkron, trådsäker och processäker','Fullständigt beskrivande undantag','Strukturerad loggning vid behov','Lat utvärdering av kostsamma funktioner','Anpassningsbara nivåer','Bättre hantering av datum och tid','Lämpligt för skript och bibliotek','Fullt kompatibelt med standardloggning','Standardvärden som kan anpassas via miljövariabler','Praktisk parser','Uttömmande notifierare'],'*')),
 'python3-python-utils':('Samling små Python-funktioner och klasser',
 wrap('Python Utils är en samling små Python-funktioner och klasser som gör vanliga mönster kortare och enklare.')),
}
