# Home Assistant Core – granskning av Lokalise-batch 0246

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 30 038–30 157.

## Omfattning och kontroller

- 120 poster granskades: 111 direkta strängar, 7 referenser och 2 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 8 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 7 referenser verifierades live mot 7 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål, pluralformer eller placeholder-avvikelser i batchen.
- Två historiska poster utan aktuell källväg står kvar som uppföljning.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::fronius::entity::sensor::error_message::state::polarity_of_dc_strings_reversed` | Polariteten hos DC-slingorna är felvänd | DC-strängarnas polaritet är omvänd | I solcellssammanhang avses strängar, inte slingor. |
| `component::fronius::entity::sensor::error_message::state::memory_error_detected` | Minnesfel upptäckt | Minnesfel har upptäckts | Fullständig, naturlig svensk sats. |
| `component::fronius::entity::sensor::error_message::state::neutral_conductor_not_connected` | Neutralledare ej ansluten | Neutralledaren är inte ansluten | Fullständig och idiomatisk svensk formulering. |
| `component::fronius::entity::sensor::error_message::state::storage_unit_not_available` | Lagringsenhet inte tillgänglig | Lagringsenheten är inte tillgänglig | Rättar ordföljd. |
| `component::fronius::entity::sensor::error_message::state::time_lost` | Tid förlorad | Tidsförlust | Kort felstatus på svenska. |
| `component::fronius::entity::sensor::error_message::state::unique_id_conflict` | Unik ID-konflikt | Konflikt med unikt ID | Rättar genitiv/ordföljd. |
| `component::fronius::entity::sensor::error_message::state::update_file_does_not_match_device` | Uppdateringsfilen matchar inte enheten, uppdateringsfilen är för gammal | Uppdateringsfilen är för gammal och passar inte enheten | Tar bort upprepning och använder idiomatiskt språk. |
| `component::music_assistant::selector::order_by::options::artist_name_desc` | Artistens namn (minskande) | Artistnamn (fallande) | Sorteringsordning anges som fallande, inte minskande. |
| `component::music_assistant::selector::order_by::options::last_played_desc` | Senast spelad (minskande) | Senast spelad (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::name_desc` | Namn (minskande) | Namn (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::play_count_desc` | Antal uppspelningar (minskande) | Antal uppspelningar (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::position_desc` | Position (minskande) | Position (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::sort_name_desc` | Sorteringsnamn (minskande) | Sorteringsnamn (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::timestamp_added_desc` | Tillagd (minskande) | Tillagd (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::year_desc` | År (minskande) | År (fallande) | Sorteringsordning anges som fallande. |
| `component::music_assistant::selector::order_by::options::random_play_count` | Slumpvis + minst spelade | Slumpmässigt, med minst spelade först | Klargör sorteringsprincipen. |
| `component::music_assistant::services::get_queue::description` | Hämtar information om den aktiva kön för en Music Assistant-spelare. | Hämtar information om den aktiva kön och dess objekt för en Music Assistant-spelare. | Återställer källans utelämnade uppgift om köinnehållet. |
| `component::music_assistant::services::get_queue::name` | Hämta playerQueue-information | Hämta information om spelarens kö | Tar bort oöversatt intern sammansättning. |
| `component::music_assistant::services::search::description` | Utför en global sökning på Music Assistant-biblioteket och hos alla leverantörer. | Söker globalt i Music Assistant-biblioteket och hos alla leverantörer. | Naturligare svensk formulering. |
| `component::music_assistant::services::search::fields::limit::description` | Maximalt antal artiklar att returnera (per mediatyp). | Maximalt antal objekt att returnera per medietyp. | Music Assistant-resultat är objekt; rättar även parentesformuleringen. |
| `component::music_assistant::services::search::fields::media_type::name` | Mediatyp(er) | Medietyper | Tar bort onaturlig parentesform. |
| `component::music_assistant::services::search::fields::name::description` | Namnet/titeln att söka efter. | Namnet eller titeln att söka efter. | Byter snedstreck mot tydlig svensk konjunktion. |
| `component::music_assistant::services::search::fields::name::name` | Sök namn | Sök efter namn | Rättar felaktig svensk verbkonstruktion. |
| `component::music_assistant::services::search::fields::artist::description` | När du anger ett spår- eller albumnamn i namnfältet kan du valfritt begränsa resultaten med detta artistnamn. | När du anger ett spår- eller albumnamn i namnfältet kan du begränsa resultaten till den här artisten. | Klarare och naturligare instruktion. |
| `component::music_assistant::services::search::fields::album::description` | När du anger ett spårnamn i namnfältet kan du välja att begränsa resultaten med detta albumnamn. | När du anger ett spårnamn i namnfältet kan du begränsa resultaten till det här albumet. | Klarare och naturligare instruktion. |

## Osäkerhet och uppföljning

Fronius felkoder `interrupt_check_fail`, `no_communication_with_filter` och `pmc_power_stage_set_not_available` innehåller produktspecifika termer som inte kan lösas säkert från källfraserna ensamma; befintliga värden behölls för de fallen. Två historiska nycklar saknar aktuell källväg; se `review.json` och `audit.txt`. Olösta referensmål: 0.

Kanonisk HA-TMX validerad med 63 662 enheter. SHA-256: `7d81682585536850af91f2cb493ea958448e253d7e279118967367ed65608677`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 158**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
