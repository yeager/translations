# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`. Officiella projektutgåvor har publicerats under december 2026, så projektet ryms inom 24-månadersgränsen.

## API-inventering och komplettering

Den färska API-inventeringen omfattar 1 412 Backend-rader och 3 648 Frontend-rader (5 060 totalt). Tre saknade mål översattes. Därefter radgranskades och rättades 93 unika befintliga översättningar i åtta batcher. De 99 uppdateringarna (3 tomma mål och 96 batchinlämningar) lästes tillbaka från API:t och verifierades. Inga tomma mål återstår.

## Radgranskning

De första 320 Backend-raderna har dokumenterad rad-för-rad-granskning i tre coverage-filer. Därtill granskades och korrigerades 93 unika befintliga översättningar och tre tomma mål kompletterades. Vissa ändringar ligger bland de första 320; sammanlagt är 367 unika rader granskade eller kompletterade. Resterande katalog är fortfarande inte radgranskad.

## Granskningsstatus

Detta är en pågående arbetskopia, inte en färdig radgranskning. Av 5 060 rader är 367 unika rader dokumenterat granskade eller kompletterade; övriga behöver granskas. `current-rows.json` innehåller aktuell API-data för id, källtext, måltext och granskningsflagga. Transifex-kontot har rollen `translator`, så granskningsflaggorna förblir avstängda.

`l10n-lint-api-current.json` har körts på alla 5 102 pluralformsposter från de färska API-raderna: noll fel och noll varningar. `svlang-*api-current.txt` har körts på måltexter där XLIFF-markörer rensats bort; inga anglicismer eller skrivregelfel hittades. Hunspell-underlaget har 812 unika okända ord som behöver termvis bedömning, inte automatisk ändring. `termbank-exact-hits.json` är uppdaterad mot sammanställd aktuell data: 837 exakta källtermträffar, varav 224 inte använder termbankens föreslagna form. Dessa avvikelser behöver bedömas i sitt Authentik-sammanhang; termbanken innehåller även sammanhangsberoende och felaktiga förslag.

Batch 001: 15 befintliga poster radgranskades, ändrades och verifierades individuellt mot API:t. Detaljer och readback finns i `reviewed-batch-001.json` och `reviewed-batch-001-readback.json`.

Åtta ändringsbatcher och API-readbacks finns i `reviewed-batch-001*.json` till `reviewed-batch-008*.json`. Coverage-filerna för intervallen 1–80, 81–160 och 161–320 dokumenterar radgranskningen. Den senaste fullhämtningen av API:t nådde inte klart Frontend-resursen på grund av timeout; ändrade Frontend-poster är inlästa via individuella verifierade readbacks.
