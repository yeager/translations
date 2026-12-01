# Verktygs- och terminologikontroller – batch 0293

- **svlang:** `svlang skrivregler` och `svlang svengelska` gav inga fynd i batchens svenska texter.
- **Hunspell-sv:** flaggade namn/identifierare och tekniska/kodnära former (bl.a. `BLE-nyckel`, `AuthD`, `Tväracceleration`, `energy`, `settings`, `target`, `utility`, `account`); inga tydliga vanliga svenska ord saknades i detta urval. Verktyget uppdaterades separat med `modultemperatur` och böjningar, `flakskydd` och böjningar samt varumärket `Powershare`; båda ordböckerna och regressionstesterna uppdaterades. Validerade former: modultemperatur, modultemperaturen, modultemperaturer, modultemperaturerna, flakskydd, flakskyddet, flakskydden, Powershare; Hunspell flaggade ingen av dem. Hunspell-repo commit `accdb70819d0ae4c8e406f695a779c043feacc78`. Ingen ny paketrelease idag.
- **swedish-foss-terminology:** Tesla-källterm för hard/soft TPMS-varningar avgjordes med Teslas officiella Fleet API-dataordlista; generiska terminologiträffar användes inte som facit.
- **swedish-tm:** den rootplacerade HA Core TMX uppdaterades och validerades (64 402 TU, 19 uppdaterade/tillagda värden, rotplacering), se hash och commit i rapporten.
