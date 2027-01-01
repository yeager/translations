# Console Shelf, PR 3

[PR](https://github.com/Iswebro/console-shelf-ps5/pull/3), commit 8be75b5.

Den befintliga grenen innehöll redan ändringar för granskarens sex punkter. Aktuell main är förfader till grenen. Tre svenska katalogtexter rättades efter språkgranskningen.

Alla fyra kommandon passerade efter rättelserna. Se loggfilerna. PS5-byggningen producerade en körbar fil, men fysisk konsolkörning och konsolpaket har inte verifierats. SDL2:s utvecklingsfiler användes lokalt från ett uppackat distributionspaket.

## Språkkontroller

316 katalogposter kontrollerades. Inga tecken utanför renderarens intervall hittades i de svenska värdena. l10n-lint rapporterade inga fel eller varningar. svlang:s skrivregler och konsekvenskontroll gav inga träffar. svlang:s naturlighetskontroll och hunspell gav även träffar på tekniska ord och namn. Termbanken gav 67 sökträffar och översättningsminnet 31 matchande källtexter med 267 varianter. Dessa är förslag och behöver bedömas i sammanhang. Automatiken bevisar inte fullständig språklig kvalitet.

Testerna jämför också renderade inställningsrader på engelska och svenska. Bildskillnader bevisar inte textens innebörd. Under qa finns katalogen och kontrollresultaten.

Arkivkopian har en loggrad maskerad efter en möjlig hemlighetsträff. Originalets lokala logg är oförändrad.
