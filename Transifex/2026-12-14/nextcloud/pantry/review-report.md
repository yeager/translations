# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 1 000/1 000 rader i tjugofem batcher (1 046 former); 256 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade terminologirader (Inventory → Lager) samt fyra pluralsträngar (åtta former) korrigerades retroaktivt; API-readback verifierad.
- Totalt granskade: 1 103/1 103 rader (1 154 former). Samtliga 1 103 stabila ID:n har per-radbeslut och måltexten stämmer med färsk API-readback.
- Batch 1–25 genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade, anglicismträffar var endast platshållarnamn; Hunspell-träffar är platshållare eller produktnamn. De fyra retroaktiva pluralposterna validerades också med `msgfmt`, l10n-lint och platshållarkontroll (0 fel/varningar).
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i nya batcher och retroaktiva fixar har hämtats tillbaka från API.
- Batch 26 slutförd: 10 rader, 12 former, 4 korrigerade måltexter; alla 10 lästes tillbaka från Transifex API. `msgfmt`, svlang och skrivregler passerade. `l10n-lint`: 0 fel och varningar, en informationsnotis för avsiktligt oförändrat `< 1 min`. Hunspell-träffarna `hours` och `minutes` kommer från dokumenterade platshållare.
- Färsk slutavstämning verifierar 1 103/1 103 käll-ID:n och måltexter, noll tomma mål och noll käll-/målskillnader. Alla 1 154 former matchar kanonisk Nextcloud-TMX (`15 924` TU totalt). API-kontot kan inte sätta Transifex reviewed-flaggan. Resursen är färdig; nästa resurs i API-ordning är `passman` (382 rader).

- Batch 11: 40 rader, 42 former, 16 rättelser; samtliga poster API-readback-verifierade. Verktyg: `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade. Hunspell-träffar är platshållarnamn (`amount`, `level`, `onHand`, `target`).

- Batch 12: 40 rader, 44 former, 4 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade. Hunspell-träffar är platshållarnamn (`amount`, `target`, `value`).

- Batch 13: 40 rader, 43 former, 10 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade.

- Batch 14: 40 rader, 40 former, 9 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, svlang anglicismer och skrivregler passerade. `l10n-lint` gav enbart en informativ längdnotering om knappen ”Lossa från toppen”.

- Batch 15: 40 rader, 40 former, 5 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, svlang anglicismer och skrivregler passerade. `l10n-lint` noterade endast att ”Every 2 weeks” översattes betydelsemässigt som ”Varannan vecka”.

- Batch 16: 40 rader, 40 former, 13 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, l10n-lint och svlang skrivregler passerade. En svlang-träff gäller den bokstavliga undermappens namn ”Checklist items”, som återges ordagrant enligt källan; variabel-/produktnamn förklarar Hunspell-träffarna.

- Batch 17: 40 rader, 40 former, 10 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, l10n-lint, svlang anglicismer och skrivregler passerade.

- Batch 18: 40 rader, 43 former, 16 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, l10n-lint och svlang skrivregler passerade. Svlang-träffar avser `{item}`-platshållare; Hunspell-träffar är `checklist`, `matches` och `storage` i platshållare/produkttermer.

- Batch 19: 40 rader, 40 former, 2 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, l10n-lint, svlang anglicismer och skrivregler passerade.

- Batch 20: 40 rader, 51 former, 2 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, l10n-lint, svlang anglicismer och skrivregler passerade. Pluralformer med omställd svensk meningsbyggnad gav endast informationsnoteringar.

- Batch 21: 40 rader, 40 former, 18 rättelser; samtliga API-readback-verifierade. QA: msgfmt, l10n-lint (0 fel/varningar), svlang skrivregler och Hunspell passerade.

- Batch 22: 40 rader, 42 pluralformer, 16 rättade strängar / 17 former; samtliga 42 former API-readback-verifierade. QA: msgfmt, l10n-lint (0 fel/varningar), svlang skrivregler och Hunspell passerade; Hunspell-träffarna är platshållardelarna `name`, `path` och `title`.

- Batch 23: 40 rader, 44 former, 3 rättelser; samtliga 44 former API-readback-verifierade. `msgfmt`, l10n-lint (0 fel/varningar), svlang skrivregler och Hunspell passerade; Hunspell-träffarna är platshållaren `name`.

- Batch 24: 40 rader, 42 pluralformer, 11 rättade strängar / 13 former; samtliga former API-readback-verifierade. `msgfmt`, l10n-lint (0 fel/varningar), svlang skrivregler och Hunspell passerade; Hunspell-träffen är produktnamnet `Pantry`.

- Batch 25: 40 rader, 44 former, 19 rättelser; samtliga 44 former API-readback-verifierade. `msgfmt`, l10n-lint (0 fel/varningar), svlang skrivregler och Hunspell passerade. Linter-info om pluralformen `Removed (%n)` och den utelämnade “All”-mängdskomponenten i singularen är förväntad plural-/idiomatikskillnad; Hunspell-träffen `picked` kommer från platshållaren `{picked}`.


## Slutlig API-avstämning 2026-12-14

Se `pantry-final-reconciliation.json`: 1 103/1 103 rader och 1 154/1 154 former har granskningsbevis; 0 rader utan bevis, 0 käll- eller målskillnader, 0 tomma mål och 0 skillnader mot TMX.
