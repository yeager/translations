# MuseScore Studio: granskning av svensk l10n

Katalogerna gäller MuseScore Studio 4.7.8 (källsnapshot 2026-12-03). Granskningen gäller endast `sv`; `sv_SE` har inte ändrats. Svenska måltexter granskades mot engelska källsträngar, Qt-kontexter och instrumentkommentarer. Tidigare svenska översättningar användes inte som facit.

## Terminologi och fel som rättats

`musescore-terminology.csv` dokumenterar termer och kontext. Exempel:

- `score`: **partitur** för dokumentet i redigeraren och filåtgärder; **noter** för offentliga verk på MuseScore.com.
- `staff` / `staves`: **notrad** / **notrader**; `voice` i notskrift: **stämma**.
- `measure repeat`: **taktrepris**; `tie`: **bindebåge**; `slur`: **legatobåge**.
- `hammered dulcimer`: **hackbräde**; mountain/Appalachian dulcimer: **appalachiskt hackbräde**.
- steel pan: **stålpanna**, plural **stålpannor**; instrumentnamn och varianter har granskats i sammanhang.

Granskningen rättade bland annat felaktiga oljefatsöversättningar av stålpannor, engelska namn på flera varianter av appalachiskt hackbräde och det generiska hackbrädet, en felaktig etikett för valthorn i basklav, ett kvarlämnat engelskt instrumentord, fel i tuplettexter, stavfel, citattecken och kortkommandon. Nya granskningen rättade också fel i panflöjtsbeskrivningen, instrumentbeskrivningar, en importinstruktion, en ljudav/på-inställning och Unicode-områdesnamn. Engelska etiketter för Braille ersattes konsekvent med punktskrift, gagaku-stavningen korrigerades, fler stav- och grammatikfel rättades formuleringen skiljer nu tydligt mellan sidbrytningar och systembrytningar och den generiska palettetiketten översattes. Den senaste kontextgranskningen hittade dessutom en helt felaktig justeringsöversättning och korrigerade palett-, klammer-, systemtext- och notnamnstermer. Tydliga interpunktionsfel i etiketter och beskrivningar har också rättats. Se fullständig ändringslista i `*-transifex-diff-latest.json` och kontrollnoteringar i `review-report.json`.

## Validering

- `musescore_sv.ts`: 7 425 meddelanden, 0 tomma/unfinished; Qt `lrelease` kompilerar 7 425 översättningar. l10n-lint: 0 fel, 32 varningar. svlang: 0 anglicismträffar; dess 10 skrivregelträffar gäller avsiktliga dynamiksymboler som `ppp` och `fff`.
- `instruments_sv.ts`: 3 171 meddelanden, 0 tomma/unfinished; Qt `lrelease` kompilerar 3 171 översättningar. l10n-lint: 0 fel, 233 varningar. svlang: 0 anglicismträffar och 0 skrivregelfel.
- Totalt har 883 översättningar ändrats jämfört med det sparade Transifex-snapshotet. 265 l10n-lint-varningar är främst interpunktionsskillnader och tekniska instrument-/notationsetiketter; de är separerade från felräkningen och kan granskas i JSON-rapporterna.

Se `review-report.json`, `musescore-terminology-audit.json`, `*-lint-latest*.json` och `*-svlang-latest.json` för resultat.

## Kvarvarande granskningsarbete

`english-identical-current-review.json` listar strängar där måltexten fortfarande är identisk med engelska. Listan har räknats om efter den senaste granskningen. Den innehåller nu 1483 kandidater. Många är musiktermer, egennamn eller tonbeteckningar; listan är en granskningskö och inte en felräkning.

## Inskickning

Inte uppladdat till MuseScore/Transifex. Denna katalog är en lokal granskningskopia.
