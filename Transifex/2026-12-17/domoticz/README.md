# Domoticz — svensk Transifex-granskning

Domoticz 2026.4 släpptes 1 oktober 2026, inom användarens 24-månadersgräns.

- Aktuell Transifex-resurs: 1 326 rader, inga tomma måltexter.
- 27 tidigare rättade rader återanvändes efter ny API-jämförelse.
- 130 nya rader har granskats rad för rad. Totalt 157/1 326 täcks; 1 169 återstår.
- 46 unika översättningar rättades hittills; samtliga API-sparningar lästes tillbaka.
- l10n-lint, svlang, Hunspell-SV, Swedish FOSS Terminology och Swedish TM används per batch.
- Batch 2: 70 rader, 0 fel och 0 varningar i l10n-lint; tre informationsnotiser gäller Ampere-kanalnamn som är identiska i källan och svenskan. svlang hittade inga skrivregelfel eller anglicismer.
- Helkatalogens l10n-lint visar ännu 3 fel och 84 varningar i poster som inte har granskats färdigt.

`review-progress.json` och `reviewed-rows-batch-00N.json` håller exakt täckning.
