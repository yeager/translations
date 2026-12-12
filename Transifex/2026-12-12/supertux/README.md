# SuperTux svensk granskning — 2026-12-12

SuperTux kvalificerar enligt 24-månadersgränsen: version **v0.7.0.1** släpptes 2026-11-22.

## Omfattning och resultat

- Alla 25 svenska resurser kontrollerades via Transifex API: **2 418 strängar**, inga tomma måltexter.
- Jämfört med snapshoten efter granskningen 2026-12-08 hade **147** måltexter ändrats. Inga strängar hade tillkommit eller tagits bort och källtexterna var oförändrade.
- **121** ändringar hade exakt käll-/måltextmatchning i TM inom samma resurs och återanvändes utan dubbelgranskning. Övriga **26** granskades rad för rad.
- Tre formuleringar korrigerades och lästes tillbaka från API med exakt matchning.
- Alla 147 uppdaterade par skrevs in i `sv-transifex-supertux.tmx` och den samlade `sv-transifex-reviewed.tmx`.
- PO-formatkontroll: 0 fel. `msgfmt --check`: godkänd. svlang: 0 träffar för anglicismer och skrivregler. l10n-lint: 0 fel, 7 varningar; noteringar finns i `summary.json`.

Transifex nekade uppdatering av granskningsflaggor (HTTP 403); översättningarna sparades och lästes tillbaka via API.
