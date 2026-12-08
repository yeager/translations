# SuperTux svensk radgranskning – 2026-12-08

## Resultat

- Alla 2 418 svenska strängar i de 25 Transifex-resurserna radgranskades.
- 210 översättningar ändrades och sparades via Transifex API.
- API-exporten efter uppladdningen innehåller exakt samtliga 210 nya måltexter.
- Kvar oöversatta: 0.
- GitHub-backup: `SuperTux/current-sv-20261208/` i `yeager/translations`.

## Kontroller

- Formatvariabler och radbrytningar: 210/210 oförändrade.
- `svlang skrivregler`: inga fynd.
- `l10n-lint`: inga fel eller varningar i slutlig batch.
- Hunspell-sv: kandidatord kontrollerades; okända poster är huvudsakligen egennamn, tekniska termer och kommandoradsflaggor.
- Tidigare sparade SuperTux-ändringar jämfördes. Äldre fixar som inte längre fanns i Transifex behandlades som återställda och ingår bara när de ändrats på nytt i denna batch.

## Transifex granskningsflagga

Transifex avslog API-anropet som skulle markera strängarna som granskade: HTTP 403 `permission_denied`, med beskedet att kontot saknar rätt att granska resursöversättningar. Därför står API:ts granskningsflagga kvar som `false` för 2 418 poster, trots att den manuella radgranskningen och textändringarna är klara.
