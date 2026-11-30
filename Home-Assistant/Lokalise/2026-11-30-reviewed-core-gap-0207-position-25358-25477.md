# Home Assistant Core – granskning batch 207

**Lokalise-positioner:** 25 358–25 477 (120 poster).  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.  
**Ändringar:** 23 aktuella strängar och 3 retroaktiva historiska strängar sparade och API-återlästa. Review-flaggor orörda eftersom kontot saknar review-behörighet.  
**Omfattning:** 58 direkta källmatchningar, 52 referensposter (52/52 live-matchade mot 49 ägare) och 10 historiska nyckelvägar.  
**QA:** tomma mål 0; pluralposter 0; platshållaravvikelser 0; 13 poster tidigare dokumenterade och kontrollerade. `svlang` passerade; Hunspell flaggade bara egennamn/tekniska termer.  
**TMX:** 64084 poster; SHA-256 `4a91ed619b070446bff5a16c504977fade4ea41b8ab64ffaa413ea33202f42e4`.  

## Ändrade aktuella översättningar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 25358 | `component::reolink::entity::select::visitor_tone::name` | Ringsignal för besökare | **Ljudsignal vid besök** | Konfigurationen väljer ljudton som klockan spelar när en besökare ringer på. |
| 25371 | `component::climate::exceptions::temp_out_of_range::message` | Angiven temperatur {check_temp} är inte giltig. Accepterat intervall är {min_temp} till {max_temp}. | **Temperaturen {check_temp} ligger utanför det tillåtna intervallet {min_temp}–{max_temp}.** | Kortare och naturligare feltext; alla tre platshållare bevaras. |
| 25372 | `component::husqvarna_automower::entity::sensor::work_area::state_attributes::work_area_id_assignment::name` | Tilldelning av arbetsområdes-ID | **Arbetsområdes-ID-tilldelning** | Naturligare sammansättning. |
| 25374 | `component::husqvarna_automower::exceptions::work_areas_not_supported::message` | Denna klipparen stödjer inte arbetsområden. | **Den här klipparen stöder inte arbetsområden.** | Rättar fel böjning och väljer etablerad svensk verbform. |
| 25375 | `component::husqvarna_automower::services::override_schedule_work_area::description` | Låter gräsklipparen klippa under en viss tid i ett angivet arbetsområde och åsidosätter alla scheman. | **Låter klipparen klippa i ett angivet arbetsområde under en viss tid, oavsett scheman.** | Gör det tydligt att åtgärden gäller arbetstid och tillfälligt åsidosätter scheman. |
| 25378 | `component::husqvarna_automower::services::override_schedule_work_area::fields::work_area_id::description` | I vilket arbetsområde som klipparen ska klippa. | **Arbetsområdet där klipparen ska arbeta.** | Rättar ordföljden och undviker upprepningen ”klippa”. |
| 25379 | `component::husqvarna_automower::services::override_schedule_work_area::fields::work_area_id::name` | Arbetsområdets ID | **Arbetsområdes-ID** | Konsekvent svensk sammansättning. |
| 25380 | `component::husqvarna_automower::services::override_schedule_work_area::name` | Åsidosätt schemats arbetsområde | **Åsidosätt schema för arbetsområde** | Tydliggör att tjänsten åsidosätter schemat för ett angivet arbetsområde. |
| 25391 | `component::elevenlabs::options::step::init::data_description::model` | ElevenLabs modell att använda. Observera att alla modeller inte stöder alla språk lika bra. | **Modellen från ElevenLabs som ska användas. Alla modeller stöder inte alla språk lika bra.** | Rättar sammansättningen och stramar åt instruktionen. |
| 25393 | `component::doorbird::issues::error_registering_events::fix_flow::step::confirm::description` | Konfigurationen av DoorBird {name} misslyckades med felet: `{error}`. Aktivera API Operator-behörigheten för DoorBird-användaren och fortsätt att ladda om integrationen. | **Det gick inte att konfigurera DoorBird {name}: `{error}`. Aktivera behörigheten API Operator för DoorBird-användaren och ladda sedan om integrationen.** | Rättar felaktig instruktion ”fortsätt att ladda om” och förbättrar feltexten. |
| 25408 | `component::vicare::entity::sensor::pcc_transfer_power_exchange::name` | Effektutbyte med elnät | **Effektutbyte med elnätet** | Rättar bestämd form. |
| 25412 | `component::todoist::services::new_task::fields::section::name` | Sektion | **Avsnitt** | Använder etablerad svensk term för Todoists projektavsnitt. |
| 25413 | `component::apsystems::entity::binary_sensor::dc_1_short_circuit_error_status::name` | Status för kortslutningsfel DC 1 | **Kortslutningsfel på DC 1** | Tar bort otydlig och tung konstruktion; sensorn signalerar ett fel. |
| 25414 | `component::apsystems::entity::binary_sensor::dc_2_short_circuit_error_status::name` | Status för kortslutningsfel DC 2 | **Kortslutningsfel på DC 2** | Tar bort otydlig och tung konstruktion; sensorn signalerar ett fel. |
| 25415 | `component::apsystems::entity::binary_sensor::off_grid_status::name` | Ödriftsstatus | **Frånkopplad från elnätet** | ”Off-grid” här är ett nätfelstillstånd, inte en isolerad ödriftsinstallation. |
| 25416 | `component::apsystems::entity::binary_sensor::output_fault_status::name` | Status för utgångsfel | **Fel på växelriktarens utgång** | Beskriver sensorns problemstatus snarare än abstrakt ”status för fel”. |
| 25426 | `component::swiss_public_transport::services::fetch_connections::description` | Hämtar en lista över anslutningar från Swiss public transport. | **Hämtar en lista över kollektivtrafikförbindelser från Swiss Public Transport.** | Gör ”connections” begripligt som resförbindelser och använder tjänstens namn konsekvent. |
| 25427 | `component::swiss_public_transport::services::fetch_connections::fields::config_entry_id::description` | Swiss Public Transport-instans att hämta anslutningar för. | **Swiss Public Transport-instansen som förbindelserna ska hämtas från.** | Naturligare svensk formulering. |
| 25445 | `component::homeassistant::issues::integration_not_found::fix_flow::abort::issue_ignored` | Icke-befintlig integration {domain} ignorerad. | **Den okända integrationen {domain} ignorerades.** | Rättar oidiomatisk konstruktion i avslutsmeddelandet. |
| 25446 | `component::homeassistant::issues::integration_not_found::fix_flow::step::init::description` | Integrationen `{domain}` kunde inte hittas. Detta händer när en (anpassad) integration har tagits bort från Home Assistant, men det fortfarande finns konfigurationer för denna `integration`. Använd knapparna nedan för att antingen ta bort de tidigare konfigurationerna för `{domain}` eller ignorera detta. | **Integrationen `{domain}` kunde inte hittas. Det kan hända om en (anpassad) integration har tagits bort från Home Assistant men det fortfarande finns konfigurationer kvar för den. Använd knapparna nedan för att ta bort de gamla konfigurationerna för `{domain}` eller ignorera problemet.** | Rättar oidiomatisk ”denna integration”, undviker felaktig kodformatreferens och förtydligar valen. |
| 25439 | `component::gpsd::entity::sensor::climb::name` | Klättra | **Vertikal hastighet** | GPSD climb anger vertikal hastighet och är inte en uppmaning att klättra. |
| 25471 | `component::nice_go::issues::firmware_update_required::title` | Firmware-uppdatering krävs | **Uppdatering av fast programvara krävs** | Använder svensk fackterm enligt terminologibanken. |
| 25476 | `component::template::config::step::number::data::set_value` | Åtgärder vid inställning av värde | **Åtgärder när värdet anges** | Kortare och tydligare etikett i formuläret. |

## Retroaktiva Anthropics-strängar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 25402 | `component::anthropic::options::step::init::data::llm_hass_api` | AI-verktyg | **AI-verktyg för styrning av Home Assistant** | Synkas med den nuvarande gemensamma ägarnyckeln för samma AI-verktygsfält. |
| 25403 | `component::anthropic::options::step::init::data::max_tokens` | Maximalt antal tokens som ska returneras i svaret | **Maximalt antal token att returnera i svaret** | Synkas med motsvarande aktuella Anthropic-fält för maximalt svarstokenantal. |
| 25407 | `component::anthropic::options::step::init::data_description::prompt` | Instruera hur LLM:en ska svara. Detta kan vara en mall. | **Ange hur språkmodellen ska svara. Texten kan innehålla en mall.** | Synkas med den aktuella promptbeskrivningen i samma Anthropic-integration och använder naturligare svensk terminologi. |

## Historiska källvägar

Nio av tio gamla nycklar har nu en exakt engelsk/svensk live-motsvarighet (56 matchande ägarpar). En Swiss Public Transport-feltext saknar aktuell nyckel med samma källa. Alla poster kontrollerades mot tidigare rapporter och dagens Core-källa; värdena är spårbara i `historic-equivalents.json`.

## Oförändrade poster

35 direkta källmatchningar lämnades oförändrade och alla 52 referenser verifierades mot aktuell engelsk/svensk ägartext. Fullständiga poster finns i `review.json`, `manifest.json`, `reviewed-no-change.json`, `resolved-refs.json` och `qa.json`.

Nästa position: 25 478 av 77 854; 52 377 poster återstår.
