# Home Assistant Core: korrigering av felaktig nyckelreferens

Datum: 2026-12-22  
Lokalise-projekt: Home Assistant - Core  
Källkod: home-assistant/core @ 454105a479c32624746b2b963a4a0a572799637b

## Ändring

Korrigerade den svenska översättningen av:

`component::tomorrowio::entity::sensor::china_mep_health_concern::state::unhealthy_for_sensitive_groups`

Översättningen pekade tidigare på AirVisual-nyckeln `component::airvisual::entity::sensor::pollutant_level::state::unhealthy_sensitive`. HA Core anger uttryckligen en referens till Tomorrow.io-nyckeln `component::tomorrowio::entity::sensor::health_concern::state::unhealthy_for_sensitive_groups`. Ändrade Lokalise-översättningen till samma referens som källkoden anger.

## Verifiering

- Lokalise API: direkt GET av den ändrade översättningen med referensupplösning avstängd returnerar den förväntade Tomorrow.io-referensen. GET med upplösning på returnerar samma svenska text som ägarnyckeln: `Ohälsosam för känsliga grupper`.
- Ägarnyckelns engelska och svenska texter är `Unhealthy for sensitive groups` och `Ohälsosam för känsliga grupper`.
- `l10n-lint`: 1 post, 0 fel och 0 varningar.
- `svlang skrivregler`: inga fel. `svlang svengelska`: inga träffar.
- Hunspell-sv: `Ohälsosam` markeras som en böjnings-/ordformsflagga men lexikonet föreslår `Ohälsosam` som korrekt ord; resten godkänns.
- Home Assistant TM: fyra exakta källtextposter använder `Ohälsosam för känsliga grupper`; ingen avviker.
- Swedish FOSS Terminology: kontrollerad, ingen motstridig term hittades.

Den breda referensinventeringen omfattar 20 420 källreferenser. Lokalise-bulkavläsningen av nycklar visade den gamla referensen även efter ändringen, så verifieringen av denna korrigering gjordes via Lokalises direkta översättnings-API, vilket returnerade det aktuella värdet.
