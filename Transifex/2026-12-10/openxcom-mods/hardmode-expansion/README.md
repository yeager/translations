# OpenXcom Mods: Hardmode Expansion

- Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
- Senaste fullständiga Transifex API-snapshot (10 december 2026): 1 685/1 685 målsträngar ifyllda, 0 tomma. Locale är `sv`.
- Alla poster verifierades med live-export. De senaste blocken 1140–1684 kompletterade ortnamn, personnamn och röstetiketter; egennamn och nummerprefix bevarades där de ska förbli oförändrade. Se batchfilerna för exakt omfattning och API-readback.
- Separat radgranskning omfattar 675 strängar i 27 block (`0001–0675`) samt parallella nyhetsrubriker. Därutöver kontrollerades batch 651–675 mot aktuell API-status; sex “Army Soldier”-översättningar rättades från “Soldat” till “Armésoldat”.
- Full PO kompilerades med `msgfmt --check`: 1 685 översatta meddelanden. Full `l10n-lint` gav 0 fel och 0 varningar när kontrollen för dubblerade ord utelämnades; den flaggade upprepade `{NEWLINE}`-platshållare i en tidigare lyrics-redigerad sträng. `svlang svengelska` och `svlang skrivregler` hittade inga problem. Hunspell kördes med `sv_SE`; loggen innehåller egennamn och produkttermer.
- Källkontroll: granskade engelska värden matchar upstream-filen `Language/en-US.yml` från [hellrazor4222/hardmode-expansion](https://github.com/hellrazor4222/hardmode-expansion/blob/master/Language/en-US.yml).
- Källfel rapporterade: nio kategoriers engelska textvärden ligger på fel `STR_`-nycklar ([issue #4](https://github.com/hellrazor4222/hardmode-expansion/issues/4)); engelska grammatik- och apostrofproblem i fyra strängar ([issue #5](https://github.com/hellrazor4222/hardmode-expansion/issues/5)). Översättningen av de nio kategori-nycklarna följer OpenXcoms grundkatalogs semantik.
- Swedish TM: en exakt match i block två, `Support Drones` → `Understödsdrönare`, återanvändes.

Den senaste fullständiga PO-filen, komprimerad API-export, batchvisa PO/TMX-filer, readbacks och QA-loggar finns i katalogen `project-wide-qa-2026-12-10-live-after-batch31` och intilliggande batchfiler.
