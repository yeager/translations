# Home Assistant Core – granskning av Lokalise-batch 0236

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 838–28 957.

## Omfattning och kontroller

- 120 poster granskades: 1 direkta strängar och 117 referenser.
- 6 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- 117 referenser verifierades live mot 117 ägare. Ett separat alias hade ägaravvikelse och lämnades utanför TM; se `review.json`.
- 0 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::home_connect::entity::select::active_program::state::laundry_care_dryer_program_super_40` | Super 40 °C | Super 40 °C |
| `component::home_connect::entity::select::active_program::state::laundry_care_washer_program_monsoon` | Monsun | Monsun |
| `component::home_connect::entity::select::selected_program::state::consumer_products_coffee_maker_program_coffee_world_dead_eye` | Dead Eye | Dead Eye |

## Uppföljning

Ett alias hade ett tidigare inlagt förslag som inte matchade ägarsträngen; det sparades inte som verifierad TM-post. Råindexen innehöll inga äldre strängar vars källväg saknas i aktuell Core.

Kanonisk HA-TMX validerad med 62,680 enheter. SHA-256: `7157fdc468f1ccbfa756f5188b8ed0314c722e59383794bcfd1e7c8547715232`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **28 958**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
