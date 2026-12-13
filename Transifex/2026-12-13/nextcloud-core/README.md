# Nextcloud Core: svensk granskning (2026-12-13)

Granskningen görs mot aktuell Transifex-API-export. Ingen sträng markeras som granskad i Transifex eftersom den behörigheten inte finns.

## Omfattning och läge

- Aktuell resurs: 624 strängar; 0 tomma.
- 65 strängar var redan markerade som granskade i Transifex.
- 62 ytterligare strängar matchade exakt granskad svensk TM.
- 200 av de återstående strängarna har radgranskats manuellt i fem block.
- 27 översättningar korrigerades och lästes tillbaka via API.
- Kvar att radgranska manuellt enligt den sparade ögonblicksbilden: 297 strängar.

`*-live.json` och `*-after.json` dokumenterar den hämtade resursen. `*-tm-match.json` samt `*-unmatched-for-review.json` visar TM-avstämningen. Varje batch innehåller granskningsbeslut, PO-underlag, verktygsresultat och API-avläsning efter ändring.

## Kvalitetskontroll batch 5

40 strängar granskades. Två UI-texter förbättrades, båda ändringarna verifierades genom API-avläsning. `svlang` skrivregler, svengelska och konsekvenskontroll: utan anmärkning. `l10n-lint`: 0 fel och 0 varningar. `msgfmt --check`: 40 översatta meddelanden. Hunspell-utdata sparas separat för manuell bedömning av tekniska namn.
