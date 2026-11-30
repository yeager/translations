# Home Assistant Core – granskning av Lokalise-batch 0245

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 918–30 037.

## Omfattning och kontroller

- 120 poster granskades: 111 direkta strängar, 6 referenser och 3 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 3 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 6 referenser verifierades live mot 5 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål, pluralformer eller placeholder-avvikelser i batchen.
- Tre historiska poster utan aktuell källväg står kvar som uppföljning.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::tplink::entity::button::pan_left::name` | Panorera vänster | Panorera åt vänster | Naturlig riktningsangivelse. |
| `component::tplink::entity::button::pan_right::name` | Panorera höger | Panorera åt höger | Naturlig riktningsangivelse. |
| `component::tplink::entity::button::tilt_down::name` | Tilta ner | Luta nedåt | Ersätter svengelskt verb med etablerat svenskt. |
| `component::tplink::entity::button::tilt_up::name` | Tilta upp | Luta uppåt | Ersätter svengelskt verb med etablerat svenskt. |
| `component::tplink::entity::number::pan_step::name` | Panorera grader | Panoreringsvinkel | Grader anger vinkel; nuvarande text är en felaktig instruktion. |
| `component::tplink::entity::number::tilt_step::name` | Tilt grader | Lutningsvinkel | Korrigerar svengelska och felaktig nominalfras. |
| `component::overkiz::config::step::cloud::data_description::password` | Lösenordet för ditt molnkonto (app). | Lösenordet för ditt molnkonto i appen. | Rättar parenteskonstruktionen. |
| `component::overkiz::config::step::cloud::data_description::username` | Användarnamnet för ditt molnkonto (app). | Användarnamnet för ditt molnkonto i appen. | Rättar parenteskonstruktionen. |
| `component::zha::entity::number::boost_amount::name` | Boost mängd | Boostnivå | Rättar felaktig fogning och svengelskt särskrivningsmönster. |
| `component::zha::entity::number::display_activity_timeout::name` | Display timeout efter aktivitet | Skärmens inaktivitetsfördröjning | Display är onödigt engelskt; timeout avser tiden innan skärmen blir inaktiv. |
| `component::zha::entity::number::display_brightness::name` | Display ljusstyrka | Skärmens ljusstyrka | Byter engelskt display mot skärm och rättar ordföljd. |
| `component::zha::entity::number::display_inactive_brightness::name` | Display ljusstyrka vid inaktivitet | Skärmens ljusstyrka vid inaktivitet | Byter engelskt display mot skärm och rättar ordföljd. |
| `component::zha::entity::number::presence_timeout::name` | Fade-tid | Nedtoningstid | Ersätter svengelskt fade. |
| `component::zha::entity::select::heat_transfer_medium::name` | Medium för värmeöverföring | Värmebärare | Etablerad och kortare svensk fackterm. |
| `component::zha::entity::select::heating_emitter_type::name` | Typ av värmesändare | Typ av värmeavgivare | Korrigerar olämplig direktöversättning. |
| `component::zha::entity::select::thermostat_application::name` | Termostatapplikation | Termostatens användningsområde | Applikation blir missvisande i detta sammanhang. |
| `component::zha::entity::sensor::control_status::name` | Kontrollstatus | Styrstatus | Etablerad svensk term i styrsammanhang. |
| `component::zha::entity::switch::find_switch::name` | Avstånd brytare | Avståndsbrytare | Korrigerar felaktig särskrivning. |
| `component::zha::entity::number::open_window_event_duration::name` | Varaktighet på händelse för öppet fönster | Varaktighet för händelse vid öppet fönster | Rättar preposition. |
| `component::fronius::entity::sensor::error_message::state::ac_grid_outside_permissible_limits` | AC-nätet utanför tillåtna gränser | AC-nätet ligger utanför tillåtna gränser | Återställer saknat predikat. |
| `component::fronius::entity::sensor::error_message::state::ac_module_over_temperature` | AC-modul övertemperatur | Övertemperatur i AC-modulen | Rättar ordföljd. |
| `component::fronius::entity::sensor::error_message::state::arc_detection_triggered` | Ljusbågsdetektering utlöst | Ljusbågsdetektering har utlösts | Rättar participkonstruktion. |
| `component::fronius::entity::sensor::error_message::state::dc_low_string_1` | DC låg sträng 1 | Låg DC-spänning i sträng 1 | Nuvarande text är obegriplig; tolkar felstatusen enligt källans tekniska innebörd. |
| `component::fronius::entity::sensor::error_message::state::dc_low_string_2` | DC låg sträng 2 | Låg DC-spänning i sträng 2 | Nuvarande text är obegriplig; tolkar felstatusen enligt källans tekniska innebörd. |
| `component::fronius::entity::sensor::error_message::state::dc_module_over_temperature` | DC-modul övertemperatur | Övertemperatur i DC-modulen | Rättar ordföljd. |
| `component::fronius::entity::sensor::error_message::state::derating_caused_by_over_frequency` | Derating orsakad av överfrekvens | Effektreducering på grund av överfrekvens | Ersätter svengelskt teknikuttryck. |
| `component::fronius::entity::sensor::error_message::state::emergency_power_derating_activated` | Nedväxling av reservkraft aktiverad | Effektreducering av reservkraft aktiverad | Derating avser effektreducering, inte nedväxling. |
| `component::fronius::entity::sensor::error_message::state::insulation_measurement_triggered` | Isolationsmätning utlöst | Isolationsmätning har startats | Naturligare statusmeddelande. |
| `component::fronius::entity::sensor::error_message::state::internal_processor_status` | Varning angående den interna processorns status. Se statuskod för mer information | Varning om den interna processorns status. Se statuskoden för mer information. | Rättar tungt uttryck och bestämd form. |

## Osäkerhet och uppföljning

Fronius-strängen `guard_cannot_be_found` kan avse ett specifikt skydd eller en komponent; ”Vakten kan inte hittas” lämnades oförändrad i väntan på produktkontext. Tre historiska nycklar saknar källväg; se `review.json` och `audit.txt`. Olösta referensmål: 0.

Kanonisk HA-TMX validerad med 63 549 enheter. SHA-256: `c817900f4284577851f26ffeadd0ec20900c53acca926837788bf8aa31b92bb2`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 038**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
