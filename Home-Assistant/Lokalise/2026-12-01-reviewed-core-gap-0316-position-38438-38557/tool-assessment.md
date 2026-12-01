# Verktygsunderlag – batch 0316

- **svlang:** `skrivregler` hittade inga skrivregelfel i målraderna. `check` gav signaler för låg frekvens och långa meningar i det sammanslagna blocket; de orsakades bland annat av egennamn, hoppsorter, tekniska benämningar, platshållare och att separata korta UI-texter lästes som ett stycke. Resultaten användes som granskningssignaler och ingen automatisk ändring gjordes.
- **hunspell-sv:** flaggade namn på humlesorter (`Cascade`, `Chinook`, `Fuggles`, `Goldings`, `Hallertau`), varumärket `Tankerkoenig`, `Citrusaktig`, `förinspelning` och vissa platshållar-/API-token. De granskades i källsammanhang; det fanns inget skäl att lägga in produktiva eller kontextbundna ord i ordlistan.
- **swedish-foss-terminology:** TBX stöder `Additional options` → `Ytterligare alternativ` och batterinivå som etablerad term. Inga matchande projektspecifika poster hittades för LG-bryggarens humlekapslar eller Reolinks stoppgräns.
- **swedish-tm:** HA-minnet visar `Tankerkoenig` som integrationsnamn. De tidigare översättningarna förvaldes som förslag, inte facit. Vid den här kontrollen rättades en äldre TM-enhet retroaktivt så den nu överensstämmer med den levande Lokalise-texten.

Källkontrollerna och verktygsresultaten ersätter inte radgranskningen; samtliga 120 mål bedömdes manuellt mot källtext, ägarreferenser och tidigare rapporter.

- **TMX-validatorn i `swedish-tm`:** hittade en dubbel statusalias som felklassade `reviewed-historical-lokalise-source` som en sparad ändring. Aliaset är borttaget; den godkända statusen och dess historiska betydelse bevaras. Valideringen av hela minnet passerade därefter.
