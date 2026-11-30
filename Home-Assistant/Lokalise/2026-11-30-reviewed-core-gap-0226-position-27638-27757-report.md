# Home Assistant Core – granskning av Lokalise-batch 0226

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 638–27 757.

## Omfattning och kontroller

- 120 poster granskades: 66 direkta källsträngar och 54 referenser. Tre poster hade tidigare granskningsspår.
- Alla 54 referenser verifierades live mot 39 unika ägare. Ett tomt/empty-alias hade avvikande svensk böjning; det rättades så att ägare och mål nu matchar.
- 15 rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::lg_thinq::entity::select::cook_mode::state::convection_bake` | Konvektion grädda | Varmluftsgräddning | Sammansätter convection och bake idiomatiskt för ugnens tillagningsläge. |
| `component::lg_thinq::entity::select::cook_mode::state::convection_roast` | Konvektion ugnssteka | Ugnsstekning med varmluft | Gör tillagningsläget begripligt och undviker ”konvektion ugnssteka”. |
| `component::lg_thinq::entity::select::cook_mode::state::crisp_convection` | Krispig konvektion | Krispning med varmluft | Återger crisp convection som en tillagningsfunktion, inte som en ”krispig konvektion”. |
| `component::lg_thinq::entity::select::cook_mode::state::roast` | Ugnssteka | Ugnsstekning | Tillagningsläget återges som substantiv parallellt med övriga lägesetiketter. |
| `component::lg_thinq::entity::select::current_job_mode::state::direct_clean` | Direkt läge | Direktläge | Rättar särskrivningen av sammansatt lägesnamn. |
| `component::lg_thinq::entity::select::current_job_mode::state::dual_clean` | Dubbel | Dubbelläge | Gör state-etiketten tydlig och parallell med Single/ Dual-lägeskontext. |
| `component::lg_thinq::entity::select::current_job_mode::state::humidity` | Fuktig | Befuktning | Humid är ett driftläge för befuktning, inte adjektivet ”fuktig”. |
| `component::lg_thinq::entity::select::current_job_mode::state::sleep` | Vila | Viloläge | Sleep avser ett apparatläge, inte vila som aktivitet. |
| `component::lg_thinq::entity::select::current_job_mode::state::smart` | Smart-läge | Smartläge | Svensk sammansättning skrivs utan bindestreck. |
| `component::lg_thinq::entity::select::current_job_mode::state::up_feature` | Ytterligare läge | Tilläggsläge | Naturligare benämning på additional mode än ”ytterligare läge”. |
| `component::lg_thinq::entity::select::current_job_mode::state::vacation` | Semester | Semesterläge | Tydliggör att Vacation är ett driftläge. |
| `component::lg_thinq::entity::sensor::current_dish_washing_course::state::delicate` | Handtvätt | Skonsam | Dishwasher course delicate är ett skonsamt program, inte handtvätt. |
| `component::lg_thinq::entity::sensor::current_dish_washing_course::state::download_cycle` | Nedladdningscykel | Nedladdat program | I en programstatus betyder download cycle ett program som laddats ned till apparaten. |
| `component::lg_thinq::entity::sensor::current_dish_washing_course::state::refresh` | Fräscha upp | Uppfräschning | Återger Refresh som namn på diskprogram utan uppmaningsform. |
| `component::lg_thinq::entity::sensor::battery_level::state::warning` | Tomt | Tom | Referensmål till common::state::empty; synkroniseras med ägarens aktuella svenska API-värde. |

## TM och underlag

Kanonisk HA-TMX uppdaterad med 120 aktuella poster; validering godkänd med 61 585 enheter. SHA-256: `9234affcfccae6b6599d992c1965a4f5a357965c7ef5c1326efce2a7d17cbf66`. Endast TMX-filen sparas i `yeager/swedish-tm`; den här rapporten och API-/QA-underlagen hör till `yeager/translations`.

Nästa råindexposition: **27 758**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
