# Domoticz — svensk Transifex-granskning

Domoticz 2026.4 släpptes 1 oktober 2026, inom användarens 24-månadersgräns.

- Aktuell Transifex-resurs: 1 326 rader, inga tomma måltexter.
- 27 tidigare rättade rader återanvändes efter ny API-jämförelse.
- 200 nya rader har granskats rad för rad. Totalt 227/1 326 täcks; 1 099 återstår.
- 92 unika översättningar rättades hittills; alla API-skrivningar lästes tillbaka.
- l10n-lint, svlang, Hunspell-SV, Swedish FOSS Terminology och Swedish TM används per batch.
- Batch 3: 70 rader, 0 fel. Två skiljeteckenvarningar beror på avsiktlig svensk normalisering från `!!` till `!`; dessa undantag är dokumenterade. svlang hittade inga skrivregelfel eller anglicismer.
- Helkatalogens l10n-lint visar 3 fel och 71 varningar; posterna fortsätter att granskas.

`review-progress.json` och `reviewed-rows-batch-00N.json` håller exakt täckning.
