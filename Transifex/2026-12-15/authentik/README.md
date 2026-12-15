# authentik — svensk Transifex-granskning (pågår)

Officiellt projekt `goauthentik/authentik`; Transifex project `o:authentik:p:authentik`; locale `sv_SE`.

## API-inventering

API-snapshoten innehåller 1 412 Backend-rader och 3 648 Frontend-rader, totalt 5 060. Tre tomma mål kompletterades och verifierades genom API-readback. Inga tomma mål återstår i snapshoten. Transifex-kontot har rollen `translator`; API:ts reviewer-flaggor är därför inte satta.

## Radgranskning

Backend-raderna 1–760 har dokumenterad rad-för-rad-granskning i coverage-filerna. Coverage är deduplicerad med översättnings-ID vid beräkning. Samtliga ändringar har skickats via Transifex API och lästs tillbaka. Granskningen av Frontend och resterande Backend fortsätter.

Se `progress-summary.json` för aktuella unika räknare och `reviewed-batch-*.json` med motsvarande `*-readback.json` för ändringshistorik. Alla ändringar hålls även i `current-rows.json` och `api-current.xliff`.

## Kvalitetskontroller

Den fullständiga XLIFF-katalogen innehåller 5 102 pluralformsposter. `l10n-lint` rapporterar 0 fel och 0 varningar. `svlang` rapporterar inga anglicismer eller skrivregelfel efter genomförda korrigeringar. Hunspell hittar 766 unika ord som inte finns i ordlistan; de är inte automatiskt fel och ska bedömas i sammanhang.

Den senaste fullständiga API-hämtningen av Frontend-resursen nådde timeout. Ändringar i Frontend är därför sammanställda från individuellt verifierade readbacks där fullhämtning saknas.
