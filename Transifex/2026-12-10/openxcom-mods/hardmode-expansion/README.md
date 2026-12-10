# OpenXcom Mods: Hardmode Expansion

- Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
- Radgranskning: 75 strängar i tre block (`0001–0025`, `0026–0050`, `0051–0075`). Alla batchmål lästes tillbaka exakt. 74 tomma poster skrevs med API; en post (`STR_SUPPORT_DRONES`) fick exakt samma värde från en annan uppdatering före batch två och skrevs därför inte över.
- Senaste API-statistik efter batch tre: 652/1 685 översatta, 1 033 tomma, 0 granskarflaggor. Totalsiffran inkluderar ändringar utanför dessa granskade block, så den ska inte tolkas som att hela projektet är granskat.
- Källkontroll: blockens engelska värden matchar upstream-filen `source-en-US.yml` från [hellrazor4223/hardmode-expansion](https://github.com/hellrazor4223/hardmode-expansion/blob/master/Language/en-US.yml).
- Källfel rapporterade: nio kategoriers engelska textvärden ligger på fel `STR_`-nycklar ([issue #4](https://github.com/hellrazor4223/hardmode-expansion/issues/4)); engelska grammatik- och apostrofproblem i fyra strängar ([issue #5](https://github.com/hellrazor4223/hardmode-expansion/issues/5)). Översättningen av de nio kategori-nycklarna följer OpenXcoms grundkatalogs semantik.
- Kontroller per block: `l10n-lint` 0 fel/0 varningar; `svlang skrivregler` och `svlang svengelska` utan träffar; `msgfmt --check` godkänd. Hunspell-träffar i block tre är egennamn och etablerade spel-/teknikförkortningar. Alla platshållare bevarade.
- Swedish TM: en exakt match i block två, `Support Drones` → `Understödsdrönare`, återanvändes.

Filerna innehåller källsnapshot, batchdelta, PO/TMX, API-readback och QA-utdata. Fortsätt efter ID 75 och kontrollera aktuell Transifex-status innan nästa batch för att undvika dubbla uppdateringar.
