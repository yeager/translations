# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`. Officiella projektutgåvor har publicerats under december 2026, så projektet ryms inom 24-månadersgränsen.

## API-inventering och komplettering

Den färska API-inventeringen omfattar 1 412 Backend-rader och 3 648 Frontend-rader (5 060 totalt). Tre saknade mål översattes. Därefter radgranskades och rättades 45 unika befintliga översättningar i fem batcher. De 51 uppdateringarna (3 tomma mål och 48 batchinlämningar) lästes tillbaka från API:t och verifierades. Inga tomma mål återstår.

## Radgranskning

De första 80 Backend-raderna har dokumenterad rad-för-rad-granskning i `line-review-coverage-backend-0001-0080.json`. Därtill granskades 45 unika befintliga översättningar som korrigerades och tre tomma mål som kompletterades. Fem av de ändrade översättningarna ingår redan bland de första 80; totalt är 123 unika rader granskade eller kompletterade. Resterande katalog är fortfarande inte radgranskad.

## Granskningsstatus

Detta är en pågående arbetskopia, inte en färdig radgranskning. Av 5 060 rader är 123 unika rader dokumenterat granskade eller kompletterade; övriga behöver granskas. `current-rows.json` innehåller aktuell API-data för id, källtext, måltext och granskningsflagga. Transifex-kontot har rollen `translator`, så granskningsflaggorna förblir avstängda.

`l10n-lint-api-current.json` har körts på alla 5 102 pluralformsposter från de färska API-raderna: noll fel och noll varningar. `svlang-*api-current.txt` har körts på måltexter där XLIFF-markörer rensats bort; inga anglicismer eller skrivregelfel hittades. Hunspell-underlaget har 813 unika okända ord som behöver termvis bedömning, inte automatisk ändring. `termbank-exact-hits.json` är en tidigare exaktträffslista och bör uppdateras efter fortsatt granskning.

Batch 001: 15 befintliga poster radgranskades, ändrades och verifierades individuellt mot API:t. Detaljer och readback finns i `reviewed-batch-001.json` och `reviewed-batch-001-readback.json`.

Fem ändringsbatcher och API-readbacks finns i `reviewed-batch-001*.json` till `reviewed-batch-005*.json`. `line-review-coverage-backend-0001-0080.json` dokumenterar de första 80 Backend-raderna.
