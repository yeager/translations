# dfint-installer: tidigare radgranskning återanvänd

En tidigare fullständig radgranskning finns i Transifex-arkivet `sv-transifex-reviewed.updated8.tmx`. Detta arbetspass hämtade den aktuella resursen från API:t och matchade källtext och svensk text på exakt ID mot arkivposter med status `reviewed-and-read-back` daterade 2026-12-07. Inga strängar behövde granskas på nytt eller ändras.

- Aktuella rader: 39
- Exakta matchningar mot tidigare granskade arkivposter: 39
- Tomma svenska översättningar: 0
- Transifex `reviewed`-flagga: 0 i API-snapshoten. För `package-build` nekades flaggning med HTTP 403 (`permission_denied`).

`before.json` innehåller aktuell API-export; `prior-review-evidence.json` innehåller ID-bundna tidigare granskningsbevis och exaktjämförelsen. Ingen dubbelgranskning utfördes.
