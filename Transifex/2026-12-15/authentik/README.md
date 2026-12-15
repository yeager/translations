# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`.

API-snapshoten innehåller 1 412 Backend-rader och 3 648 Frontend-rader, totalt 5 060. Tre tomma mål har kompletterats. Backend-raderna 1–1 000 har radgranskats och dokumenterats. Ändringar skickas via API och verifieras med readback. Transifex-kontot har rollen `translator`, så reviewer-flaggorna är inte satta.

Sammanställning och verifieringsunderlag finns i `progress-summary.json`, `line-review-coverage-*.json` och `reviewed-batch-*.json` med readbacks. Granskningen av Backend-raderna 1 001–1 412 och hela Frontend-resursen återstår.

`l10n-lint` granskar 5 102 pluralformsposter; `svlang` granskar hela den sanerade måltexten. Hunspell hittar ord som inte automatiskt kan klassas som fel.

Den senaste fullständiga API-hämtningen av Frontend-resursen nådde timeout. Ändrade Frontend-poster har lästs tillbaka individuellt.
