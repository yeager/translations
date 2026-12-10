# OpenXcom Mods: Hardmode Expansion

- Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
- Radgranskning: 450 strängar i arton block (`0001–0025`, `0026–0050`, `0051–0075`, `0076–0100`, `0101–0125`, `0126–0150`, `0151–0175`, `0176–0200`, `0201–0225`, `0226–0250`, `0251–0275`, `0276–0300`, `0301–0325`, `0326–0350`, `0351–0375`, `0376–0400`, `0401–0425`, `0426–0450`), plus 11 parallella rubrikposter som granskades mot identiska strängar och inte skrevs över. Alla batchmål lästes tillbaka exakt. 124 tomma poster skrevs med API; en post (`STR_SUPPORT_DRONES`) och 11 identiska nyhetsrubriker hade redan fyllts parallellt och skrevs därför inte över.
- Senaste API-statistik efter batch tre: 1027/1 685 översatta, 658 tomma, 0 granskarflaggor. Totalsiffran inkluderar ändringar utanför dessa granskade block, så den ska inte tolkas som att hela projektet är granskat.
- Källkontroll: blockens engelska värden matchar upstream-filen `source-en-US.yml` från [hellrazor4223/hardmode-expansion](https://github.com/hellrazor4223/hardmode-expansion/blob/master/Language/en-US.yml).
- Källfel rapporterade: nio kategoriers engelska textvärden ligger på fel `STR_`-nycklar ([issue #4](https://github.com/hellrazor4223/hardmode-expansion/issues/4)); engelska grammatik- och apostrofproblem i fyra strängar ([issue #5](https://github.com/hellrazor4223/hardmode-expansion/issues/5)). Översättningen av de nio kategori-nycklarna följer OpenXcoms grundkatalogs semantik.
- Kontroller per block: `l10n-lint` 0 fel/0 varningar; `svlang skrivregler` och `svlang svengelska` utan träffar; `msgfmt --check` godkänd. Hunspell-träffar i block tre är egennamn och etablerade spel-/teknikförkortningar. Alla platshållare bevarade.
- Swedish TM: en exakt match i block två, `Support Drones` → `Understödsdrönare`, återanvändes.

Filerna innehåller källsnapshot, batchdelta, PO/TMX, API-readback och QA-utdata. Fortsätt efter ID 450 och kontrollera aktuell Transifex-status innan nästa batch för att undvika dubbla uppdateringar.
