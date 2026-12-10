# PCSX-Redux — svensk granskning på Transifex

Granskning av huvudresursen på Transifex den 10 december 2026.

## Aktuell status

- Resurs: `o:grumpycoders:p:pcsx-redux:r:8c3d14c5ab2b473c91401b8f029d791b`
- Källfil: `i18n/pcsx-redux.pot (main)`
- API-inventering: 1 266 strängar; 1 266 översatta; 0 tomma
- Genomgången mot föregående granskade PO: 196 strängar med nya källtexter och 13 live-värden som avvek
- Rättade och uppladdade: 65 poster; samtliga 65 verifierade med API-avläsning

Transifex visar ännu `reviewed=false` för samtliga strängar. Inga granskarflaggor ändrades; den här uppladdningen sparade översättningarna och rättningarna.

## Underlag

- `pcsx-redux-sv-reviewed-20261210.po` — komplett, sammanställd svensk katalog med 1 266 poster
- `pre-upload-inventory-2026-12-10.json` och `current-inventory-2026-12-10.json` — API-inventering före och efter rättning
- `reviewed-changes-2026-12-10.json` — ändringslista med källtext och tidigare/ny svensk text
- `api-upload-readback-2026-12-10.json` och `api-final-status-2026-12-10.json` — inskick och verifiering
- `review-current-2026-12-10.py` och `submit-reviewed-2026-12-10.py` — reproducerbara gransknings- och API-skript
- QA-filerna med prefixen `svlang-`, `l10n-lint-` och `hunspell-`

## Kvalitetskontroller

- `msgfmt --check`: godkänd
- svlang skrivregler: inga fel
- svlang svengelska: inga anglicismer efter terminologigranskningen
- l10n-lint: 0 fel och 0 varningar
- svlang naturlighetspoäng: 10/10; ovanliga identifierare och tekniska namn bedöms i kontext
- Hunspell-resultat sparat separat; identifierare, varumärken och källkodstermer har inte lagts till som svenska ord utan belägg

Terminologin för PSYQo-profileraren utgår från projektets dokumentation om profileringsscopes som tidsatta kodavsnitt: https://github.com/pcsx-redux/nugget/blob/main/psyqo/GETTING_STARTED.md
