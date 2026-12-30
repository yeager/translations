# Peach – svensk granskning av gränssnittstexter

33 lokala rättningar av missvisande statusmeddelanden, sökning, katalogregler och nätverksinställningar. Källtexterna jämfördes med den lokala upstream-revisionen 945ae9bbcc3f6fb3a98271d8ac22a6a347497041 i föregående granskning. Se delta.json för varje källtext, tidigare text och förslag.

build.py skapar kandidater utifrån föregående språkgranskning och kontrollerar variabler. Katalogerna innehåller fortfarande ogranskade utkast utanför dessa rättningar och är inte färdiga för publicering.

Kontrollerade med msgfmt, l10n-lint, svlang, Hunspell (sv_SE), svensk FOSS-terminologi och svensk TM. l10n-lint rapporterade 0 fel och 10 varningar, huvudsakligen interpunktion. Stavningsverktyget markerar även variabelnamn och facktermer. Verktygen ersätter inte betydelsegranskning.

Ändringarna är lokala och har inte skickats till Weblate.
