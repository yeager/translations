# Home Assistant Core – radgranskning position 20318–20437

Batch 165: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 87 aktuella källmatchningar och 17 referensanvändningar granskades; alla 17 referenskanter matchar sina mål.
- 16 nycklar saknar direkt aktuell Core-källväg; alla 16 fanns redan i tidigare rapporter och dokumenteras för uppföljning.
- 16 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; Lutron-, YoLink-, Life360-, Roborock-, SpeakerHub- och containertermer lades till.
- TMX uppdateras med alla 104 aktuella käll- och referensposter; svenska mål skrivs över med de verifierade Lokalise-värdena.

- `is_reviewed`-flaggan är inte satt via API; behörighetsfelet HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 20362 | `component::roborock::entity::sensor::vacuum_error::state::collect_dust_error_3` | Clean auto-empty dock | Rengör dockan för automatisk tömning | Rengör den självtömmande dockan. | Översätter auto-empty dock som självtömmande docka och återger instruktionen direkt. |
| 20363 | `component::roborock::entity::sensor::vacuum_error::state::collect_dust_error_4` | Auto-empty dock voltage error | Spänningsfel vid automatisk tömning av dockan | Spänningsfel i den självtömmande dockan | Gör det tydligt att spänningsfelet gäller dockan. |
| 20368 | `component::roborock::entity::sensor::vacuum_error::state::light_touch` | Wall sensor error | Väggsensorfel | Fel på väggsensorn | Ersätter den oidiomatiska sammansättningen med en tydlig feltext. |
| 20371 | `component::roborock::entity::sensor::vacuum_error::state::mopping_roller_error_2` | Wash roller not lowered properly | Tvättvalsen inte sänkt ordentligt | Tvättvalsen har inte sänkts ordentligt | Gör den ofullständiga frasen till en fullständig feltext. |
| 20378 | `component::life360::issues::integration_removed::description` | The Life360 integration has been removed from Home Assistant.<br><br>Life360 has blocked all third-party integrations.<br><br>To resolve this issue, please remove the (now defunct) integration entries from your Home Assistant setup. [View your existing Life360 integration entries]({entries}). | Life360-integrationen har tagits bort från Home Assistant.<br><br>Life360 har blockerat alla tredjepartsintegrationer.<br><br>För att lösa problemet tar du bort de numera obrukbara integrationsposterna från din Home Assistant-konfiguration. [Visa dina befintliga Life360-integrationsposter]({entries}). | Life360-integrationen har tagits bort från Home Assistant.<br><br>Life360 har blockerat alla integrationer från tredje part.<br><br>Ta bort de inaktuella Life360-integrationsposterna från din Home Assistant-konfiguration för att åtgärda problemet. [Visa dina befintliga Life360-integrationsposter]({entries}). | Rättar den engelskpåverkade frasen "numera obrukbara", förbättrar meningsbyggnaden och bevarar länken och platshållaren. |
| 20387 | `component::yolink::selector::speaker_tone::options::warn` | Warn | Varna | Varning | Översätter alternativets namn som substantiv och gör det konsekvent med de andra tonkategorierna. |
| 20391 | `component::yolink::services::play_on_speaker_hub::fields::repeat::description` | The amount of times the text will be repeated. | Antalet gånger texten kommer att upprepas. | Antal gånger texten ska upprepas. | Gör formuleringen kortare och mer naturlig. |
| 20395 | `component::yolink::services::play_on_speaker_hub::fields::tone::description` | Tone before playing audio. | Ton att spela före uppspelning av ljud. | Ton som spelas före ljudet. | Rättar den oidiomatiska formuleringen "ton att spela". |
| 20397 | `component::yolink::services::play_on_speaker_hub::fields::volume::description` | Overrides the speaker volume during playback of this message only. | Åsidosätter högtalarvolymen endast under uppspelning av detta meddelande. | Åsidosätter högtalarvolymen bara medan meddelandet spelas upp. | Gör det tydligt att volymändringen gäller endast det aktuella meddelandet. |
| 20399 | `component::yolink::services::play_on_speaker_hub::name` | Play on SpeakerHub | Spela på SpeakerHub | Spela upp på SpeakerHub | Använder det naturliga uttrycket för ljuduppspelning. |
| 20421 | `component::glances::entity::sensor::charge::name` | {sensor_label} charge | {sensor_label} laddning | Batterinivå för {sensor_label} | Källkoden kopplar sensorn till batteriladdning; gör det tydligt och bevarar platshållaren. |
| 20422 | `component::glances::entity::sensor::container_active::name` | Containers active | Aktiva containers | Aktiva containrar | Använder svensk böjning av den tekniska termen. |
| 20423 | `component::glances::entity::sensor::container_cpu_usage::name` | Containers CPU usage | Containers processoranvändning | Processoranvändning för containrar | Ersätter engelska pluralformen och gör sensorens omfattning tydlig. |
| 20424 | `component::glances::entity::sensor::container_memory_used::name` | Containers memory used | Använt container-minne | Använt minne i containrar | Ersätter engelska singularformen och gör sensorens omfattning tydlig. |
| 20434 | `component::glances::entity::sensor::process_sleeping::name` | Sleeping | Sover | Vilande | Använder den tekniska svenska termen för processer som sover. |
| 20436 | `component::glances::entity::sensor::process_total::name` | Total | Totalt | Totalt antal processer | Källkoden anger att sensorn räknar processer; precisera den annars oklara etiketten. |

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 20318 | `component::rest_command::exceptions::client_error::message` | aktuell källtext matchar | oförändrad |
| 20319 | `component::rest_command::exceptions::decoding_error::message` | aktuell källtext matchar | oförändrad |
| 20320 | `component::rest_command::exceptions::timeout::message` | aktuell källtext matchar | oförändrad |
| 20321 | `component::rabbitair::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20322 | `component::rabbitair::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20323 | `component::rabbitair::config::error::invalid_access_token` | referensmål verifierat | oförändrad |
| 20324 | `component::rabbitair::config::error::invalid_host` | referensmål verifierat | oförändrad |
| 20325 | `component::rabbitair::config::error::timeout_connect` | referensmål verifierat | oförändrad |
| 20326 | `component::rabbitair::config::error::unknown` | referensmål verifierat | oförändrad |
| 20327 | `component::rabbitair::config::step::user::data::access_token` | referensmål verifierat | oförändrad |
| 20328 | `component::rabbitair::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20329 | `component::lutron::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20330 | `component::lutron::config::error::unknown` | referensmål verifierat | oförändrad |
| 20331 | `component::lutron::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20332 | `component::lutron::config::step::user::data::password` | referensmål verifierat | oförändrad |
| 20333 | `component::lutron::config::step::user::data::username` | referensmål verifierat | oförändrad |
| 20334 | `component::lutron::config::step::user::data_description::host` | aktuell källtext matchar | oförändrad |
| 20335 | `component::lutron::config::step::user::description` | aktuell källtext matchar | oförändrad |
| 20336 | `component::lutron::config::step::user::title` | aktuell källtext matchar | oförändrad |
| 20337 | `component::suez_water::entity::sensor::water_usage_yesterday::name` | aktuell källtext matchar | oförändrad |
| 20338 | `component::renson::entity::time::day_time::name` | aktuell källtext matchar | oförändrad |
| 20339 | `component::renson::entity::time::night_time::name` | aktuell källtext matchar | oförändrad |
| 20340 | `component::motionmount::entity::select::motionmount_preset::name` | aktuell källtext matchar | oförändrad |
| 20341 | `component::motionmount::entity::select::motionmount_preset::state::0_wall` | aktuell källtext matchar | oförändrad |
| 20342 | `component::google_generative_ai_conversation::options::step::init::data::max_tokens` | saknar källväg; tidigare rapporterad | oförändrad |
| 20343 | `component::google_generative_ai_conversation::services::generate_content::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20344 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20345 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::example` | saknar källväg; tidigare rapporterad | oförändrad |
| 20346 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20347 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20348 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::example` | saknar källväg; tidigare rapporterad | oförändrad |
| 20349 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20350 | `component::google_generative_ai_conversation::services::generate_content::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20351 | `component::mullvad::entity::binary_sensor::exit_ip::name` | aktuell källtext matchar | oförändrad |
| 20352 | `component::kmtronic::entity::switch::relay::name` | aktuell källtext matchar | oförändrad |
| 20353 | `component::luftdaten::config::step::user::data::sensor_id` | aktuell källtext matchar | oförändrad |
| 20354 | `component::roborock::entity::sensor::status::state::air_drying_stopping` | aktuell källtext matchar | oförändrad |
| 20355 | `component::roborock::entity::sensor::status::state::egg_attack` | aktuell källtext matchar | oförändrad |
| 20356 | `component::roborock::entity::sensor::status::state::locked` | aktuell källtext matchar | oförändrad |
| 20357 | `component::roborock::entity::sensor::status::state::unknown` | aktuell källtext matchar | oförändrad |
| 20358 | `component::roborock::entity::sensor::vacuum_error::state::clear_brush_exception` | aktuell källtext matchar | oförändrad |
| 20359 | `component::roborock::entity::sensor::vacuum_error::state::clear_brush_exception_2` | aktuell källtext matchar | oförändrad |
| 20360 | `component::roborock::entity::sensor::vacuum_error::state::clear_water_box_exception` | aktuell källtext matchar | oförändrad |
| 20361 | `component::roborock::entity::sensor::vacuum_error::state::clear_water_box_hoare` | aktuell källtext matchar | oförändrad |
| 20362 | `component::roborock::entity::sensor::vacuum_error::state::collect_dust_error_3` | aktuell källtext matchar | ändrad |
| 20363 | `component::roborock::entity::sensor::vacuum_error::state::collect_dust_error_4` | aktuell källtext matchar | ändrad |
| 20364 | `component::roborock::entity::sensor::vacuum_error::state::compass_error` | aktuell källtext matchar | oförändrad |
| 20365 | `component::roborock::entity::sensor::vacuum_error::state::dirty_water_box_hoare` | aktuell källtext matchar | oförändrad |
| 20366 | `component::roborock::entity::sensor::vacuum_error::state::dock` | aktuell källtext matchar | oförändrad |
| 20367 | `component::roborock::entity::sensor::vacuum_error::state::filter_screen_exception` | aktuell källtext matchar | oförändrad |
| 20368 | `component::roborock::entity::sensor::vacuum_error::state::light_touch` | aktuell källtext matchar | ändrad |
| 20369 | `component::roborock::entity::sensor::vacuum_error::state::mopping_roller_1` | aktuell källtext matchar | oförändrad |
| 20370 | `component::roborock::entity::sensor::vacuum_error::state::mopping_roller_2` | saknar källväg; tidigare rapporterad | oförändrad |
| 20371 | `component::roborock::entity::sensor::vacuum_error::state::mopping_roller_error_2` | aktuell källtext matchar | ändrad |
| 20372 | `component::roborock::entity::sensor::vacuum_error::state::sink_strainer_hoare` | aktuell källtext matchar | oförändrad |
| 20373 | `component::roborock::entity::sensor::vacuum_error::state::strainer_error` | aktuell källtext matchar | oförändrad |
| 20374 | `component::roborock::entity::sensor::vacuum_error::state::temperature_protection` | aktuell källtext matchar | oförändrad |
| 20375 | `component::roborock::entity::sensor::vacuum_error::state::visual_sensor` | aktuell källtext matchar | oförändrad |
| 20376 | `component::guardian::entity::valve::valve_controller::name` | aktuell källtext matchar | oförändrad |
| 20377 | `component::yolink::entity::number::config_volume::name` | aktuell källtext matchar | oförändrad |
| 20378 | `component::life360::issues::integration_removed::description` | aktuell källtext matchar | ändrad |
| 20379 | `component::life360::issues::integration_removed::title` | aktuell källtext matchar | oförändrad |
| 20380 | `component::guardian::entity::sensor::current::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20381 | `component::guardian::entity::sensor::instantaneous_current::name` | aktuell källtext matchar | oförändrad |
| 20382 | `component::guardian::entity::sensor::instantaneous_current_ddt::name` | aktuell källtext matchar | oförändrad |
| 20383 | `component::guardian::entity::sensor::travel_count::name` | aktuell källtext matchar | oförändrad |
| 20384 | `component::yolink::selector::speaker_tone::options::alert` | aktuell källtext matchar | oförändrad |
| 20385 | `component::yolink::selector::speaker_tone::options::emergency` | aktuell källtext matchar | oförändrad |
| 20386 | `component::yolink::selector::speaker_tone::options::tip` | aktuell källtext matchar | oförändrad |
| 20387 | `component::yolink::selector::speaker_tone::options::warn` | aktuell källtext matchar | ändrad |
| 20388 | `component::yolink::services::play_on_speaker_hub::description` | aktuell källtext matchar | oförändrad |
| 20389 | `component::yolink::services::play_on_speaker_hub::fields::message::description` | aktuell källtext matchar | oförändrad |
| 20390 | `component::yolink::services::play_on_speaker_hub::fields::message::name` | aktuell källtext matchar | oförändrad |
| 20391 | `component::yolink::services::play_on_speaker_hub::fields::repeat::description` | aktuell källtext matchar | ändrad |
| 20392 | `component::yolink::services::play_on_speaker_hub::fields::repeat::name` | aktuell källtext matchar | oförändrad |
| 20393 | `component::yolink::services::play_on_speaker_hub::fields::target_device::description` | aktuell källtext matchar | oförändrad |
| 20394 | `component::yolink::services::play_on_speaker_hub::fields::target_device::name` | aktuell källtext matchar | oförändrad |
| 20395 | `component::yolink::services::play_on_speaker_hub::fields::tone::description` | aktuell källtext matchar | ändrad |
| 20396 | `component::yolink::services::play_on_speaker_hub::fields::tone::name` | aktuell källtext matchar | oförändrad |
| 20397 | `component::yolink::services::play_on_speaker_hub::fields::volume::description` | aktuell källtext matchar | ändrad |
| 20398 | `component::yolink::services::play_on_speaker_hub::fields::volume::name` | aktuell källtext matchar | oförändrad |
| 20399 | `component::yolink::services::play_on_speaker_hub::name` | aktuell källtext matchar | ändrad |
| 20400 | `component::myuplink::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20401 | `component::myuplink::config::abort::already_in_progress` | saknar källväg; tidigare rapporterad | oförändrad |
| 20402 | `component::myuplink::config::abort::authorize_url_timeout` | saknar källväg; tidigare rapporterad | oförändrad |
| 20403 | `component::myuplink::config::abort::missing_configuration` | referensmål verifierat | oförändrad |
| 20404 | `component::myuplink::config::abort::no_url_available` | saknar källväg; tidigare rapporterad | oförändrad |
| 20405 | `component::myuplink::config::abort::oauth_error` | saknar källväg; tidigare rapporterad | oförändrad |
| 20406 | `component::myuplink::config::abort::user_rejected_authorize` | saknar källväg; tidigare rapporterad | oförändrad |
| 20407 | `component::myuplink::config::create_entry::default` | referensmål verifierat | oförändrad |
| 20408 | `component::myuplink::config::step::pick_implementation::title` | referensmål verifierat | oförändrad |
| 20409 | `component::nuki::entity::binary_sensor::ring_action::name` | aktuell källtext matchar | oförändrad |
| 20410 | `component::electric_kiwi::entity::select::hop_selector::name` | aktuell källtext matchar | oförändrad |
| 20411 | `component::electric_kiwi::entity::sensor::hop_free_power_end::name` | aktuell källtext matchar | oförändrad |
| 20412 | `component::electric_kiwi::entity::sensor::hop_free_power_start::name` | aktuell källtext matchar | oförändrad |
| 20413 | `component::electric_kiwi::entity::sensor::hop_power_savings::name` | aktuell källtext matchar | oförändrad |
| 20414 | `component::electric_kiwi::entity::sensor::next_billing_date::name` | aktuell källtext matchar | oförändrad |
| 20415 | `component::electric_kiwi::entity::sensor::total_current_balance::name` | aktuell källtext matchar | oförändrad |
| 20416 | `component::electric_kiwi::entity::sensor::total_running_balance::name` | aktuell källtext matchar | oförändrad |
| 20417 | `component::tessie::entity::lock::charge_state_charge_port_latch::name` | aktuell källtext matchar | oförändrad |
| 20418 | `component::tessie::exceptions::no_cable::message` | aktuell källtext matchar | oförändrad |
| 20419 | `component::tessie::entity::sensor::drive_state_active_route_destination::name` | aktuell källtext matchar | oförändrad |
| 20420 | `component::blink::entity::sensor::wifi_strength::name` | aktuell källtext matchar | oförändrad |
| 20421 | `component::glances::entity::sensor::charge::name` | aktuell källtext matchar | ändrad |
| 20422 | `component::glances::entity::sensor::container_active::name` | aktuell källtext matchar | ändrad |
| 20423 | `component::glances::entity::sensor::container_cpu_usage::name` | aktuell källtext matchar | ändrad |
| 20424 | `component::glances::entity::sensor::container_memory_used::name` | aktuell källtext matchar | ändrad |
| 20425 | `component::glances::entity::sensor::cpu_usage::name` | aktuell källtext matchar | oförändrad |
| 20426 | `component::glances::entity::sensor::disk_free::name` | aktuell källtext matchar | oförändrad |
| 20427 | `component::glances::entity::sensor::disk_usage::name` | aktuell källtext matchar | oförändrad |
| 20428 | `component::glances::entity::sensor::disk_used::name` | aktuell källtext matchar | oförändrad |
| 20429 | `component::glances::entity::sensor::fan_speed::name` | aktuell källtext matchar | oförändrad |
| 20430 | `component::glances::entity::sensor::memory_free::name` | aktuell källtext matchar | oförändrad |
| 20431 | `component::glances::entity::sensor::memory_usage::name` | aktuell källtext matchar | oförändrad |
| 20432 | `component::glances::entity::sensor::memory_use::name` | aktuell källtext matchar | oförändrad |
| 20433 | `component::glances::entity::sensor::process_running::name` | aktuell källtext matchar | oförändrad |
| 20434 | `component::glances::entity::sensor::process_sleeping::name` | aktuell källtext matchar | ändrad |
| 20435 | `component::glances::entity::sensor::process_threads::name` | aktuell källtext matchar | oförändrad |
| 20436 | `component::glances::entity::sensor::process_total::name` | aktuell källtext matchar | ändrad |
| 20437 | `component::glances::entity::sensor::raid_available::name` | aktuell källtext matchar | oförändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 20342 | `component::google_generative_ai_conversation::options::step::init::data::max_tokens` | Maximum tokens to return in response |
| 20343 | `component::google_generative_ai_conversation::services::generate_content::description` | Generate content from a prompt consisting of text and optionally images (deprecated) |
| 20344 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::description` | Deprecated. Use filenames instead. |
| 20345 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::example` | /config/www/image.jpg |
| 20346 | `component::google_generative_ai_conversation::services::generate_content::fields::image_filename::name` | Image filename |
| 20347 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::description` | The prompt |
| 20348 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::example` | Describe what you see in these images |
| 20349 | `component::google_generative_ai_conversation::services::generate_content::fields::prompt::name` | Prompt |
| 20350 | `component::google_generative_ai_conversation::services::generate_content::name` | Generate content (deprecated) |
| 20370 | `component::roborock::entity::sensor::vacuum_error::state::mopping_roller_2` | Wash roller may be jammed |
| 20380 | `component::guardian::entity::sensor::current::name` | Current |
| 20401 | `component::myuplink::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. |
| 20402 | `component::myuplink::config::abort::authorize_url_timeout` | Timeout while generating an authorization URL. |
| 20404 | `component::myuplink::config::abort::no_url_available` | No URL available. For information about this error, [check the help section]({docs_url}) |
| 20405 | `component::myuplink::config::abort::oauth_error` | Received invalid token data. |
| 20406 | `component::myuplink::config::abort::user_rejected_authorize` | Account linking rejected: {error} |

Nästa granskning: position 20438. Core-omfattningen är fortsatt pågående.
