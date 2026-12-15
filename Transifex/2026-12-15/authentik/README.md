# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`.

API-snapshoten innehåller 1 412 Backend-rader och 3 648 Frontend-rader, totalt 5 060. Tre tomma mål har kompletterats. Backend-raderna 1–1 240 har radgranskats och dokumenterats. Ändringar skickas via API och verifieras med readback. Transifex-kontot har rollen `translator`; reviewer-flaggorna är inte satta.

Underlag finns i `progress-summary.json`, `line-review-coverage-*.json` och `reviewed-batch-*.json` med readbacks. Granskningen av Backend-raderna 1 241–1 412 och hela Frontend-resursen återstår.

`l10n-lint` och `svlang` körs på hela katalogen efter uppdateringar. Hunspell-resultat är ord som behöver bedömas i sammanhang, inte automatiskt fel.

Den senaste fullständiga API-hämtningen av Frontend-resursen nådde timeout. Ändrade Frontend-poster har lästs tillbaka individuellt.
