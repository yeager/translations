# Home Assistant Core – granskning av Lokalise-batch 0231

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 238–28 357.

## Omfattning och kontroller

- 120 poster granskades: 75 direkta strängar, 42 referenser och 3 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 5 nycklar hade tidigare rapportspår; de matchades via fullständig nyckel och granskades mot aktuell källa/livevärden.
- Alla 42 referenser verifierades live mot 26 unika ägare.
- 20 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::bang_olufsen::services::beolink_allstandby::description` | Sätter alla anslutna Beolink-enheter i standby. | Ställer alla anslutna Beolink-enheter i viloläge. |
| `component::bang_olufsen::services::beolink_allstandby::name` | Beolink alla standby | Aktivera viloläge för alla Beolink-enheter |
| `component::bang_olufsen::services::beolink_expand::name` | Beolink expandera | Utöka Beolink-gruppen |
| `component::bang_olufsen::services::beolink_join::description` | Går med i en Beolink-upplevelse. | Ansluter till en Beolink-grupp. |
| `component::bang_olufsen::services::beolink_join::fields::beolink_jid::description` | Ange manuellt Beolink JID för att ansluta. | Ange Beolink-JID manuellt för att ansluta. |
| `component::bang_olufsen::services::beolink_join::fields::beolink_jid::name` | Beolink JID | Beolink-JID |
| `component::bang_olufsen::services::beolink_join::name` | Beolink gå med | Anslut till Beolink-grupp |
| `component::bang_olufsen::services::beolink_leave::description` | Lämnar en Beolink-upplevelse. | Lämnar Beolink-gruppen. |
| `component::bang_olufsen::services::beolink_leave::name` | Beolink lämna | Lämna Beolink-gruppen |
| `component::bang_olufsen::services::beolink_unexpand::fields::beolink_jids::description` | Specificera vilka Beolink JID:n som kommer att lämna den nuvarande Beolink-upplevelsen. | Ange vilka Beolink-JID:er som ska lämna den aktuella Beolink-gruppen. |
| `component::bang_olufsen::services::beolink_unexpand::name` | Beolink minska | Minska Beolink-gruppen |
| `component::nordpool::entity::sensor::block_average::name` | {block} genomsnitt | {block}: genomsnitt |
| `component::nordpool::entity::sensor::block_end_time::name` | {block} tills tid | {block}: tid till slut |
| `component::nordpool::entity::sensor::block_start_time::name` | {block} från tid | {block}: tid till start |
| `component::lektrico::entity::binary_sensor::overtemp::name` | Överhättningsskydd | Termiskt strypt |
| `component::sensor::device_automation::condition_type::is_blood_glucose_concentration` | Nuvarande {entity_name} blodsockerkoncentration | Aktuell blodsockerkoncentration för {entity_name} |
| `component::sensor::device_automation::trigger_type::blood_glucose_concentration` | {entity_name} förändringar i blodsockerkoncentrationen | Blodsockerkoncentrationen för {entity_name} ändras |
| `component::habitica::exceptions::quest_action_unallowed::message` | Åtgärden är inte tillåten, endast uppdragsledaren eller gruppledaren kan utföra denna åtgärd | Åtgärden är inte tillåten. Endast uppdragsledaren eller gruppledaren kan utföra den. |
| `component::habitica::exceptions::quest_not_found::message` | Det gick inte att slutföra åtgärden, uppdraget eller gruppen hittades inte | Det gick inte att slutföra åtgärden eftersom uppdraget eller gruppen inte hittades. |
| `component::habitica::services::abort_quest::description` | Avslutar din grupps pågående uppdrag. Alla framsteg går förlorade och uppdragsrullen återgår till ägarens inventarieförteckning. Endast uppdragsledaren eller gruppledaren kan utföra denna åtgärd. | Avslutar gruppens pågående uppdrag. Alla framsteg går förlorade och uppdragsrullen återgår till ägarens inventarium. Endast uppdragsledaren eller gruppledaren kan utföra åtgärden. |

## Uppföljning

Tre tidigare dokumenterade nycklar saknar källväg i aktuell Core. De fullständiga nycklarna och äldre texter finns i `review.json`; posterna lämnas utanför verifierad TM i väntan på källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 117 aktuella poster och validerad med 62,148 enheter. SHA-256: `1d23e3d8df15e60415797c2ba4ec36e490e104f6c7137321cc83eebd3ad146b5`. Endast TMX-filen sparas i `yeager/swedish-tm`; granskningsrapport och API-/QA-underlag sparas i `yeager/translations`.

Nästa råindexposition: **28 358**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
