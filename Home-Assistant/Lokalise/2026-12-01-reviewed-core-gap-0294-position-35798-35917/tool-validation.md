# Verktygs- och terminologikontroller – batch 0294

- **svlang:** `skrivregler` hittade inga skrivregelfel; `svengelska` hittade inga anglicismer i de 120 slutliga texterna.
- **Hunspell-sv:** flaggade namn, tekniska protokollbeteckningar och identifierare: Cloud, Connect, JS, Jom tov, Long Range, NUT, OTA, S0/S2, Z-Wave, ZCC, Zimi, samt engelska plats-/parameterord i tekniska namn. `Avstängningsfördröjning` passerar Hunspell. Inga tydliga vanliga svenska ord saknades; ingen Hunspell-ändring behövdes i denna batch.
- **swedish-foss-terminology:** kontrollerade HA-terminologins granskade data; ingen direkt träff som ändrar besluten i denna batch. Användes som vägledning, medan aktuella Core-strängar och live-ägare avgjorde alias och terminologisk konsekvens.
- **swedish-tm:** TMX-rotfilen validerades. Valideraren hade en saknad status för redan förekommande historiska Lokalise-rader (`reviewed-historical-lokalise-source`); statusen lades till som giltig och valideringen passerade. Ingen paketrelease gjordes.
