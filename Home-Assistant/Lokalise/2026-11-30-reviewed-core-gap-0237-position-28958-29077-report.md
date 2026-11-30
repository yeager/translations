# Home Assistant Core – granskning av Lokalise-batch 0237

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 958–29 077.

## Omfattning och kontroller

- 120 poster granskades: 120 Home Connect-referenser och 0 direkta strängar.
- 6 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 120 referenser verifierades live mot 120 ägare.
- 15 referensägare korrigerades och API-lästes tillbaka så att källägare och alias är synkroniserade. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_flat_white` | Flat white | Flat white |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_grosser_brauner` | Grosser Brauner | Grosser Brauner |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_kleiner_brauner` | Kleiner Brauner | Kleiner Brauner |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter` | Verlängerter | Förlängd espresso |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter_braun` | Verlängerter Brauner | Förlängd espresso med extra vatten |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_frozen_heatup_special` | Speciell uppvärmning för frysta produkter | Specialuppvärmning av frysta livsmedel |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_magic_daily` | Dagligt program | Dagligt program |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_super_40` | Super 40 °C | Super 40 °C |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_super_153045_super_15` | Super 15 min | Super 15 min |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_super_153045_super_1530` | Super 15/30 min | Super 15/30 min |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_monsoon` | Monsun | Monsun |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_water_proof` | Vattentäta plagg | Vattentäta plagg |
| `component::home_connect::selector::programs::options::consumer_products_cleaning_robot_program_cleaning_clean_map` | Rengör kartan | Rengör kartan |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_black_eye` | Black Eye | Black Eye |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_dead_eye` | Dead Eye | Dead Eye |

## TM och underlag

Kanonisk HA-TMX validerad med 62,800 enheter. SHA-256: `65eb342984205067cd5ce6afac45e8648be5d63e6d61ce944b0d11286df9cd63`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **29 078**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
