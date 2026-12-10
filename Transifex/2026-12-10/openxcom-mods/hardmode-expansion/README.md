# OpenXcom Mods: Hardmode Expansion

- Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
- Radgranskning: 50 strängar i två block (`0001–0025`, `0026–0050`). Alla mål lästes tillbaka exakt. 49 tomma poster skrevs med API; en post (`STR_SUPPORT_DRONES`) fick exakt samma värde från en annan uppdatering före batch två och skrevs därför inte över.
- Senaste API-statistik efter batch två: 616/1 685 översatta, 1 069 tomma, 0 granskarflaggor. En ytterligare översättning utanför dessa två batcher tillkom samtidigt; den ingår i totalsiffran men har inte räknats som radgranskad här.
- Källkontroll: båda blockens engelska värden matchar upstream-filen `source-en-US.yml` från [hellrazor4223/hardmode-expansion](https://github.com/hellrazor4223/hardmode-expansion/blob/master/Language/en-US.yml).
- Källfel rapporterat: nio kategoriers engelska textvärden ligger på fel `STR_`-nycklar i rad 5–13. Semantiken jämfördes med [OpenXcoms grundkatalog](https://github.com/OpenXcom/OpenXcom/blob/master/bin/standard/xcom1/Language/en-US.yml). Översättningarna för dessa nycklar följer grundkatalogens betydelse. [Issue #4](https://github.com/hellrazor4223/hardmode-expansion/issues/4).
- Verktyg per block: `l10n-lint` 0 fel/0 varningar; `svlang skrivregler` och `svlang svengelska` utan träffar; `msgfmt --check` godkänd. Hunspell-träffar är egennamn, tekniska tokens och `fu` i det etablerade uttrycket `kung fu`; inga ord lades till automatiskt. Alla platshållare bevarade.
- Swedish TM: en exakt match i block två, `Support Drones` → `Understödsdrönare`, återanvändes. Inga exakta träffar för block ett.

Filerna innehåller källsnapshot, batchdelta, PO/TMX, API-readback och QA-utdata. Fortsätt från `missing-page-001.json` efter ID 50; redan granskade ID:n ska inte dupliceras.
