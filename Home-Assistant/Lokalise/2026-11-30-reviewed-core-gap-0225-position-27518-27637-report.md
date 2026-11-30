# Home Assistant Core – granskning av Lokalise-batch 0225

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 518–27 637.

## Omfattning och kontroller

- 120 poster granskades: 105 direkta källsträngar, 13 referensalias och 2 äldre nycklar vars källväg saknas i aktuell Core.
- Fem nycklar hade tidigare granskningsspår. Alla 13 alias verifierades live mot sina 13 ägare.
- 21 rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- LG ThinQ fel- och aviseringstexter granskades i apparatkontext; ZHA- och Bring-referenser verifierades live.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::door_close_error` | Stängd dörr-fel | Fel: dörren är stängd | ”Door closed error” avser fel kopplat till att dörren är stängd; den nuvarande bindestreckskonstruktionen är felaktig. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::empty_water_alert_error` | Töm vatten | Vattnet är slut | ”Empty water” är ett status-/felmeddelande, inte en uppmaning att tömma vatten. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::fan_motor_error` | Fläktlåsfel | Fläktmotorn är blockerad | ”Fan lock error” beskriver en blockerad fläktmotor, inte ett fel på själva fläktlåset. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::inner_lid_open_error` | Lock öppet-fel | Fel: locket är öppet | Lid betyder lock på apparaten; nuvarande svenska kan tolkas som ett dörrlås. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::no_dust_bin_error` | Dammbehållaren är inte installerad | Dammbehållaren är inte monterad | Komponent i robotdammsugaren ska vara monterad, inte ”installerad”. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::out_of_balance_error` | Obalanserad belastning | Obalans i tvätten | Återger obalanserad tvättlast som ett felmeddelande. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::time_to_run_the_tub_clean_cycle_error` | Rekommendation för rengöring av badkar | Rengöring av trumman rekommenderas | Tub clean gäller tvättmaskinens trumma, inte ett badkar. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::timeout_error` | Timeout-fel | Tidsgränsen överskreds | Svenskt och tydligt statusmeddelande för timeout. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::unable_to_lock_error` | Dörrlåsfel | Fel på dörrlåset | Gör felmeddelandet idiomatiskt. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::water_drain_error` | Vattenavloppsfel | Fel vid tömning av vatten | Tydlig svensk formulering för fel vid vattenavledning. |
| `component::lg_thinq::entity::event::error::state_attributes::event_type::state::water_leakage_error` | Problem med vattenläckage | Vattenläcka upptäckt | Kortar felaktiga ”problem med vattenläckage” och anger händelsen. |
| `component::lg_thinq::entity::event::notification::state_attributes::event_type::state::cleaning_is_complete` | Cykel är avslutad | Programmet är klart | Cycle i denna apparatnotis syftar på ett program/körningsförlopp. |
| `component::lg_thinq::entity::event::notification::state_attributes::event_type::state::rinse_is_not_enough` | Tillsätt sköljmedel för bättre torkprestanda | Tillsätt spolglans för bättre torkresultat | Rinse aid i diskmaskin är spolglans; sköljmedel kan betyda tvättmedel för textilier. |
| `component::lg_thinq::entity::event::notification::state_attributes::event_type::state::salt_refill_is_needed` | Tillsätt salt för bättre mjukgöringseffekt | Tillsätt salt för att avhärda vattnet | Dishwasher salt används till vattenavhärdning; nuvarande mjukgöringseffekt är missvisande. |
| `component::lg_thinq::entity::event::notification::state_attributes::event_type::state::time_to_clean` | Behöver självrengöra | Dags för självrengöring | Naturlig svensk avisering i stället för ”behöver självrengöra”. |
| `component::lg_thinq::entity::event::notification::state_attributes::event_type::state::timer_is_complete` | Timern har slutförts | Timern har löpt ut | Timer har löpt ut, snarare än ”slutförts”. |
| `component::lg_thinq::entity::number::relative_hour_to_start::name` | Schemalagd påslagning | Schemalagd start | Kompakt och idiomatisk etikett för schemalagd påslagning. |
| `component::lg_thinq::entity::number::relative_hour_to_start_for_location::name` | {location} schema påslagning | {location}: schemalagd start | Gör etiketten med platshållare naturlig på svenska. |
| `component::lg_thinq::entity::number::relative_hour_to_stop_for_location::name` | {location} schema avstängning | {location}: schemalagd avstängning | Sammansatt svensk term för planerad avstängning. |
| `component::lg_thinq::entity::number::relative_hour_to_stop_wm::name` | Fördröjt slut | Fördröjd avstängning | Delayed end syftar här på fördröjd tid till avstängning. |
| `component::lg_thinq::entity::number::relative_hour_to_stop_wm_for_location::name` | {location} fördröjt slut | {location}: fördröjd avstängning | Gör etiketten med platshållare naturlig på svenska. |

## Uppföljning

Två äldre källfrånvarande nycklar behålls utanför verifierad TM; fullständiga nycklar och tidigare texter finns i `review.json`.

## TM och underlag

Kanonisk TMX uppdaterades med 118 aktuella par och validerar med 61 469 enheter. SHA-256: `b54c6a06546e7116918a5b862a47523885ab8dcf6135d152d033be8aff6a0c9b`. TMX och dess manifest hör till `yeager/swedish-tm`; granskningsrapport, QA och API-återläsning hör till `yeager/translations`.

Nästa råindexposition: **27 638**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
