# Home Assistant Core – granskning av Lokalise-batch 0235

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 718–28 837.

## Omfattning och kontroller

- 120 poster granskades: 53 direkta strängar, 63 referenser och 0 tidigare dokumentade nycklar vars källväg saknas i aktuell Core.
- 4 poster hade tidigare rapportspår; de matchades via fullständig nyckel och granskades mot aktuell källa/livevärden.
- Alla 63 referenser verifierades live mot 62 unika ägare.
- 24 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::mealie::config::error::ingress_url` | Ingress-URL:er används endast för åtkomst till Mealie UI. Använd din Home Assistant IP-adress och nätverksporten i konfigurationsfliken i Mealie-tillägget. | Ingress-URL:er används endast för att komma åt Mealie-gränssnittet. Använd IP-adressen till din Home Assistant och nätverksporten som anges på konfigurationsfliken i Mealie-appen. |
| `component::esphome::entity::select::wake_word::name` | Väckord | Väckningsord |
| `component::zha::entity::button::reset_summation_delivered::name` | Återställningssummering levererad | Återställ levererad energisumma |
| `component::zha::entity::button::restart_device::name` | Starta om enhet | Starta om enheten |
| `component::zha::entity::number::approach_distance::name` | Inflygningsavstånd | Avstånd vid närmande |
| `component::zha::entity::number::siren_time::name` | Sirentid | Sirentid |
| `component::zha::entity::number::timer_time_left::name` | Timertid kvar | Återstående tid på timern |
| `component::zha::entity::select::external_trigger_mode::name` | Externt triggerläge | Externt utlösningsläge |
| `component::zha::entity::sensor::last_valve_open_duration::name` | Senaste ventilöppningstid | Senaste öppningstiden för ventilen |
| `component::zha::entity::switch::detach_relay::name` | Lossa relä | Frikoppla reläet |
| `component::zha::entity::switch::open_window::name` | Öppna fönster | Fönster öppet |
| `component::swiss_public_transport::config::step::time_fixed::title` | Schweiz Kollektivtrafik | Schweizisk kollektivtrafik |
| `component::swiss_public_transport::config::step::time_offset::title` | Schweiz Kollektivtrafik | Schweizisk kollektivtrafik |
| `component::swiss_public_transport::config::step::time_offset::data::time_offset` | Tidsförskjutning | Tidsförskjutning |
| `component::swiss_public_transport::config::step::time_offset::description` | Välj relevant offset för att lägga till den tidigaste möjliga anslutningen (t.ex. lägg till +00:05:00 offset, med hänsyn till tiden det tar att gå till stationen) | Välj hur mycket tid som ska läggas till den tidigaste möjliga avgången (till exempel 00:05:00 för promenaden till stationen). |
| `component::swiss_public_transport::selector::time_mode::options::offset` | Med en offset från nu | En tidsförskjutning från nu |
| `component::swiss_public_transport::selector::time_station::options::arrival` | Visa ankomsttid vid slutstation | Visa ankomsttiden vid slutstationen |
| `component::swiss_public_transport::selector::time_station::options::departure` | Visa avgångstid från startstationen | Visa avgångstiden från startstationen |
| `component::climate::entity_component::_::state_attributes::swing_horizontal_mode::name` | Horisontellt svepläge | Horisontellt svängläge |
| `component::climate::entity_component::_::state_attributes::swing_horizontal_modes::name` | Horisontella sveplägen | Horisontella svänglägen |
| `component::climate::exceptions::not_valid_horizontal_swing_mode::message` | Horisontellt svängläge {mode} är inte giltigt. Giltiga horisontella svängningslägen är: {modes}. | Det horisontella svängläget {mode} är ogiltigt. Giltiga horisontella svänglägen är: {modes}. |
| `component::climate::services::set_swing_horizontal_mode::fields::swing_horizontal_mode::description` | Driftläge för horisontell svängning. | Horisontellt svängläge. |
| `component::climate::services::set_swing_horizontal_mode::fields::swing_horizontal_mode::name` | Horisontellt svängläge | Horisontellt svängläge |
| `component::demo::entity::climate::ubercool::state_attributes::swing_horizontal_mode::state::rangefull` | Full räckvidd | Hela intervallet |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`. De lämnas utanför verifierad TM i väntan på aktuell källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 116 aktuella poster och validerad med 62,562 enheter. SHA-256: `749e8cbdc9483c718ad98a51f2070b21b0200bc8c4caec5b427d4c6715aa57de`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **28 838**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
