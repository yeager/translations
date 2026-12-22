# bareFTP svensk granskning — 2026-12-22

Hela katalogen radgranskades: 160 av 160 rader är översatta och markerade granskade via Transifex API. API-svar lästes tillbaka. Nitton befintliga översättningar rättades; inga tomma poster återstår.

TM-kontrollen hittade tidigare fel eller sämre mål för flera poster. Den kanoniska filen `swedish-tm/sv-bareftp.tmx` har uppdaterats med samtliga granskade mål och skriver över äldre felaktiga termer.

## Verktyg

- `l10n-lint`: 0 fel. Fyra varningar gäller bara att källan skriver `..` medan svensk text använder korrekt ellipstecken `…` i statusmeddelandena.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer.
- Hunspell: träffar granskades; kvarvarande är varumärken/protokollnamn, ordet `anonymous` som literal och GTK-acceleratorer. Inga obekräftade ord har lagts till i ordlistan.
- FOSS-termbank och tidigare BareFTP-TMX jämfördes; felaktiga äldre TM-mål ersattes.

Se `final-live-readback.json`, `reviewed-rows.sv.po`, `tool-checks.json` och `final-status.json`.
