# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`.

API-snapshoten innehåller 1 412 Backend-rader och 3 648 Frontend-rader, totalt 5 060. Tre tomma mål har kompletterats. Samtliga 1 412 Backend-rader är nu radgranskade och dokumenterade. Ändringar har skickats via API och verifierats med readback. Transifex-kontot har rollen `translator`; reviewer-flaggorna är inte satta.

Backend-underlag: `line-review-coverage-backend-*.json` och `reviewed-batch-*.json` med readbacks. Granskningen av alla 3 648 Frontend-rader återstår.

`current-rows.json` och `api-current.xliff` innehåller sammanställda aktuella måltexter. `l10n-lint-api-current.json`, svlang-rapporterna och Hunspell-underlaget täcker katalogen efter uppdatering.

Den senaste fullständiga API-hämtningen av Frontend-resursen nådde timeout. Ändrade Frontend-poster har tidigare lästs tillbaka individuellt; aktuell radgranskning behöver fortsatt hämta och verifiera rader.
