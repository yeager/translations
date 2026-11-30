# Home Assistant Core – granskning av Lokalise-batch 0224

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 398–27 517.

## Omfattning och kontroller

- 120 poster granskades: 89 direkta källsträngar, 20 referensalias och 11 historiska poster utan aktuell källväg.
- Sju nycklar hade tidigare rapportspår; samtliga jämfördes på fullständig nyckel. Alla 20 alias verifierades live mot 15 unika ägare.
- Sju rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar. Hunspell flaggade namn och formatplatshållare.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::linkplay::exceptions::invalid_grouping_entity::message` | Entitet med ID {entity_id} kan inte läggas till i LinkPlay multiroom. Är entiteten en LinkPlay-mediaspelare? | Entiteten med ID {entity_id} kan inte läggas till i LinkPlays ljuduppspelning i flera rum. Är entiteten en LinkPlay-mediaspelare? | Översätter multiroom till en tydlig svensk beskrivning och bevarar entitetsplatshållaren. |
| `component::smarty::entity::sensor::extract_fan_speed::name` | Frånluft fläkthastighet | Frånluftsfläktens hastighet | Rättar felaktig sammansättning; värdet gäller fläkthastighet för frånluften. |
| `component::smarty::entity::sensor::outdoor_air_temperature::name` | Utomhus lufttemperatur | Utomhusluftens temperatur | Rättar felaktig särskrivning/sammansättning. |
| `component::home_connect::entity::sensor::rinse_aid_nearly_empty::name` | Sköljmedlet nästan tomt | Spolglansmedlet är nästan slut | I diskmaskin betyder rinse aid spolglans/sköljglans, inte sköljmedel för tvätt. |
| `component::zha::entity::number::state_after_power_restored::name` | Start-up standard dimnivå | Standardnivå för dimning vid uppstart | Ersätter blandningen ”Start-up standard” med idiomatisk svenska; gäller nivå efter uppstart/återställd ström. |
| `component::home_connect::exceptions::turn_off_not_supported::message` | {appliance_name} har inte stöd för att stänga av eller gå in i standby-läge. | {appliance_name} har inte stöd för att stängas av eller försättas i viloläge. | Gör infinitivkonstruktionen naturligare och använder svensk term för standby. |
| `component::switcher_kis::entity::cover::cover::name` | Skydd {cover_id} | Jalusi {cover_id} | Switcher KiS källkod beskriver en motoriserad jalusi med position och öppna/stänga-funktioner; ”Skydd” är fel betydelse. |

## TM och underlag

TMX uppdaterades med 109 aktuella poster och validerar med 61 351 enheter. SHA-256: `73c179560ca2279e49c4a5aa95d582604aa413d33fb6dc4789aa88cc927af1d3`. Fullständiga beslut och spårning finns i review-, readback-, references- och manifestfilerna.

Nästa råindexposition: **27 518**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
