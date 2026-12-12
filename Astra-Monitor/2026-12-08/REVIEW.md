# Astra Monitor – svensk L10n-granskning

Datum: 2026-12-08
Källa: `yeager/astra-monitor`, `po/sv.po`; granskningen matchar `po/monitor@astraext.pot`.

## Omfattning och resultat

- Radgranskade katalogen: 566 meddelanden, inklusive två pluralmeddelanden. Alla är översatta; 0 fuzzy och 0 tomma.
- `msgcmp` mot projektets POT: inga avvikelser. `msgfmt --check`: godkänd, 566 översatta meddelanden.
- `l10n-lint`: 0 fel och 0 varningar (31 informationsnotiser om bl.a. tekniska beteckningar, oförändrade standardnamn och längd).
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga anglicismer hittades.
- Hunspell gav 91 kandidater. De granskades som möjliga fel; huvuddelen är produktnamn, maskinvarunamn, måttenheter, Linux-/sysfs-termer och identifierare. Kandidatlistan sparas separat.
- Den svenska TMX:en gav inga exakta träffar för katalogens källsträngar. Termbanken granskades för lagrings- och processbegrepp.

## Ändringar

- Översatte lagringsattributen `Discard Alignment`, `Discard Granularity`, `Discard Max Size` och `Discard Zeroes Data` med Linux-blocklagringens betydelse i åtanke: kassering av block kan användas för discard/TRIM, och nollor avser läsning efter kassering. Detta följer termbruket i svensk util-linux.
- Rensade PO-huvudets malltext och tog bort fuzzy-markeringen från kataloghuvudet. Uppdaterade revisionsdatumet till 2026-12-08.
- Behöll tekniska namn och standardvärden när de är identifierare eller avsiktligt oförändrade.

## Filer

- `sv.po`: granskad katalog som publicerats i projektets `main`.
- `sv-before-review.po`: filen före denna granskning.
- `l10n-lint.json`, `svlang-*.txt`, `hunspell-candidates.txt`: verktygsrapporter.
