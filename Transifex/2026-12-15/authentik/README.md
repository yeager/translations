# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`. Officiella projektutgåvor har publicerats under december 2026, så projektet ryms inom 24-månadersgränsen.

## API-inventering och komplettering

Den färska API-inventeringen omfattar 1 412 Backend-rader och 3 648 Frontend-rader (5 060 totalt). Tre saknade mål översattes. Därefter radgranskades och rättades 56 unika befintliga översättningar i sex batcher. De 62 uppdateringarna (3 tomma mål och 59 batchinlämningar) lästes tillbaka från API:t och verifierades. Inga tomma mål återstår.

## Radgranskning

De första 160 Backend-raderna har dokumenterad rad-för-rad-granskning i `line-review-coverage-backend-0001-0080.json` och `line-review-coverage-backend-0081-0160.json`. Därtill granskades 56 unika befintliga översättningar som korrigerades och tre tomma mål som kompletterades. Vissa ändringar ligger inom de första 160; totalt är 201 unika rader granskade eller kompletterade. Resterande katalog är fortfarande inte radgranskad.

## Granskningsstatus

Detta är en pågående arbetskopia, inte en färdig radgranskning. Av 5 060 rader är 201 unika rader dokumenterat granskade eller kompletterade; övriga behöver granskas. `current-rows.json` innehåller aktuell API-data för id, källtext, måltext och granskningsflagga. Transifex-kontot har rollen `translator`, så granskningsflaggorna förblir avstängda.

`l10n-lint-api-current.json` har körts på alla 5 102 pluralformsposter från de färska API-raderna: noll fel och noll varningar. `svlang-*api-current.txt` har körts på måltexter där XLIFF-markörer rensats bort; inga anglicismer eller skrivregelfel hittades. Hunspell-underlaget har 812 unika okända ord som behöver termvis bedömning, inte automatisk ändring. `termbank-exact-hits.json` är uppdaterad mot aktuell API-data: 837 exakta källtermträffar, varav 223 inte använder termbankens föreslagna form. Dessa avvikelser behöver bedömas i sitt Authentik-sammanhang; termbanken innehåller även sammanhangsberoende och felaktiga förslag.

Batch 001: 15 befintliga poster radgranskades, ändrades och verifierades individuellt mot API:t. Detaljer och readback finns i `reviewed-batch-001.json` och `reviewed-batch-001-readback.json`.

Sex ändringsbatcher och API-readbacks finns i `reviewed-batch-001*.json` till `reviewed-batch-006*.json`. `line-review-coverage-backend-0001-0080.json` och `line-review-coverage-backend-0081-0160.json` dokumenterar de första 160 Backend-raderna.
