# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`.

API-snapshoten innehåller 1 412 Backend-rader och 3 648 Frontend-rader, totalt 5 060. Tre tomma mål har kompletterats. Backend-raderna 1–1 120 har radgranskats och dokumenterats. Ändringar skickas via API och verifieras med readback. Transifex-kontot har rollen `translator`, så reviewer-flaggorna är inte satta.

Se `progress-summary.json`, `line-review-coverage-*.json` och `reviewed-batch-*.json` med readbacks för underlag. `current-rows.json` och `api-current.xliff` håller sammanställda aktuella måltexter. Granskningen av Backend-raderna 1 121–1 412 och hela Frontend-resursen återstår.

`l10n-lint` granskar 5 102 pluralformsposter. `svlang` granskar den sanerade måltexten; Hunspell-resultat är ord som behöver bedömas i sammanhang och är inte automatiskt fel.

Den senaste fullständiga API-hämtningen av Frontend-resursen nådde timeout. Ändrade Frontend-poster har lästs tillbaka individuellt.
