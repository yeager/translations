# Home Assistant Core – granskning av Lokalise-batch 0228

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 878–27 997.

## Omfattning och kontroller

- Alla 120 poster har aktuell källtext eller referens: 28 direkta strängar och 92 referenser.
- Ingen rad hade tidigare rapportspår i avstämningen.
- Alla 92 referenser verifierades live mot 76 unika ägare; svenska och engelska värden matchade.
- Tre rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::lg_thinq::entity::sensor::growth_mode::state::ext_herb` | Kryddor | Örter | Herbs i LG:s växtodlingsläge betyder örter, inte bara kryddor. |
| `component::lg_thinq::entity::sensor::light_start_for_location::name` | {location} lampor tid | {location}: tändningstid för lampor | Gör den platshållarbaserade etiketten grammatisk och bevarar variabeln. |
| `component::lg_thinq::entity::sensor::odor_level::name` | Odör | Lukt | Odor är en neutral mätetikett här; ”odör” antyder specifikt dålig lukt. |

## TM och underlag

Kanonisk HA-TMX uppdaterad med 120 aktuella poster; validerad med 61 824 enheter. SHA-256: `333da6420700038e6a9fd4ce6b386570425112bca4ff8f00091f7fd808ac7687`. Endast TMX-filen sparas i `yeager/swedish-tm`; rapport och granskningsunderlag sparas i `yeager/translations`.

Nästa råindexposition: **27 998**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
