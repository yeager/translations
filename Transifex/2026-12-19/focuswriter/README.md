# FocusWriter — svensk granskning

Granskad rad för rad mot aktuell Transifex-katalog den 2026-12-19. Samtliga 442 översatta strängar är täckta: 435 i release-resursen och 7 i beskrivningsresursen. Inga tomma målsträngar.

## Ändringar i denna genomgång

Sju strängar korrigerades och lästes tillbaka från Transifex API. Se `corrections-current-review.json` för källtext, tidigare måltext, slutlig måltext och skäl. Alla andra rader behölls efter kontextuell kontroll eller återanvände tidigare dokumenterad granskning.

## Kvalitetskontroller

- PO-validering med `msgfmt --check`: godkänd.
- `l10n-lint` för 442 poster, inklusive terminologi: 0 fel och 0 varningar.
- `svlang`: inga anglicismer och inga skrivregelfel.
- Hunspell `sv_SE`: återstående flaggor är produktnamn, filformat, tangentbeteckningar, platshållare och granskade tekniska termer.
- Formatkontroll: inga avvikelser i platshållare, antal genvägsmarkörer eller inledande/avslutande blanksteg. De 19 skiljeteckensskillnaderna är `...` i engelska källor mot svensk typografisk ellips `…`.
- Swedish FOSS-term bank: 372 exakta källtermträffar; kontextuella skillnader har bedömts manuellt.
- Swedish TM: 442 exakta källtextträffar; skillnader från befintliga översättningar granskades mot aktuell produktkontext.
- Den kanoniska TMX-filen innehåller 419 unika källtext–måltext-par, med sammanförda dubbletter och kontext-ID:n.

`focuswriter-sv-reviewed.po`, `review-all-442.json`, `review-progress.json` och `QA-summary.json` innehåller fullständigt granskningsunderlag. Transifex statusflaggor är separata från denna manuella radgranskning.
