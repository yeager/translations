"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-immutabledict':('Oföränderligt skal kring ordböcker (förgrening av frozendict)',
 wrap('Immutabledict implementerar hela avbildningsgränssnittet och kan ersätta ordböcker direkt när oföränderlighet önskas. Konstruktorn för immutabledict efterliknar dict och alla förväntade gränssnitt (iter, len, repr, hash, getitem) tillhandahålls. En immutabledict garanterar inte att dess värden är oföränderliga, så nyttan av hash-metoden begränsas av användningen.')+P+wrap('Den enda skillnaden är att metoden copy() för immutable tar ett varierande antal nyckelordsargument, som finns med som nyckel/värde-par i den nya, oföränderliga kopian.')),
'python3-pyregfi':('Python 3-bindningar för reglookup',
 wrap('Det här paketet innehåller Python 3-bindningar för libregfi. Här finns lågnivådatastrukturer för biblioteket winsec och mappningar av C-API:et för åtkomst till registerdatastrukturer.')),
'safeeyes':('Skydda ögonen mot ansträngning med regelbundna pauser',
 wrap('Safe Eyes är ett enkelt verktyg som påminner dig om att ta regelbundna pauser för ögonen. Detta är viktigt för alla som tillbringar mycket tid vid datorn för att undvika ansträngda ögon och andra fysiska besvär.')+P+wrap('Funktioner:')+'\n'+bullets([
 'Korta pauser med ögonövningar','Långa pauser för att ändra kroppsställning och mjuka upp kroppen','Strikt paus för dem som är beroende av datorn','Stör inte vid arbete med helskärmsprogram','Aviseringar före varje paus','Valfri ljudsignal när pausen är slut','Möjlighet att låsa skärmen efter långa pauser','Smart paus och återupptagning utifrån systemets inaktivitetstid','Stöd för flera bildskärmar','Insticksmoduler för att använda Safe Eyes','Elegant och anpassningsbar design'])),
'skladnik':('Japanskt lagerarbetarspel av typen sokoban',
 wrap('Spelet är det klassiska pusselspelet sokoban med många nivåer.')+P+wrap('Spelaren måste flytta kristaller i labyrinter men kan bara skjuta dem framför sig, aldrig dra dem.')+P+wrap('Det går att spela med mus, tangentbord eller pekskärm.')),
'smcroute':('Demon för statisk multicastroutning',
 wrap('SMCRoute är en demon och ett kommandoradsverktyg för att ändra multicast-routningstabellen i en UNIX-kärna. Det kan användas som ett alternativ till dynamiska multicast-routrar som pimd, mrouted, quagga-pimd eller xorp i situationer där statiska multicast-rutter ska underhållas eller där korrekt IGMP-signalering saknas, eller båda.')),
'vdr-plugin-streamdev-server':('VDR-insticksmodul för strömning av direktsänd TV, serverdel',
 wrap('Den här insticksmodulen för vdr låter programvaran strömma videor till nätverket. På så sätt kan du koppla samman flera vdr-instanser eller titta på strömmarna med särskilda klientprogram som video lan client eller mplayer. Det här är serverdelen.')),
'xscreensaver-gl-extra':('Extra GL(Mesa)-skärmsläckarmoduler för skärmsläckargränssnitt',
 wrap('XScreenSaver är en modulär skärmsläckare och skärmlåsare för X11 med fler än 200 skärmsläckare.')+P+wrap('Det här paketet innehåller resterande 3D-skärmsläckarmoduler (OpenGL) från xscreensaver-samlingen. Paketet kan användas av xscreensaver och även av vissa andra skärmsläckarmotorer.')+P+wrap('Det här är uppsättningen GL-skärmsläckare som inte levereras som standard med xscreensaver-gl: antmaze, atlantis, blocktube, boing, bouncingcow, boxed, cage, carousel, companioncube, crackberg, cube21, cubenetic, cubicgrid, dangerball, deepstars, extrusion, fliptext, flurry, gravitywell, glhanoi, glplanet, handsy, hilbert, hypnowheel, jigsaw, juggler3d, klein, lament, menger, noof, photopile, pinion, providence, rubik, rubikblocks, sballs, skytentacles, sproingies, stairs, starwars, surfaces, tangram, timetunnel, tronbit, unknownpleasures.')+P+wrap('Fler visningslägen finns i paketen xscreensaver-data, xscreensaver-data-extra och xscreensaver-gl.')),
'clipman':('Enkel urklippshanterare för Wayland',
 wrap('Clipman är en grundläggande urklippshanterare för Wayland med stöd för att bevara kopieringsbuffertar när ett program avslutas.')),
}
