# Home Assistant Core – radgranskning position 21278–21397

Batch 173: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 77 aktuella källmatchningar och 32 referensanvändningar granskades; alla 32 referenskanter matchar sina mål.
- 11 nycklar saknar direkt aktuell Core-källväg; samtliga fanns redan i tidigare rapporter och dokumenteras för uppföljning.
- 34 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; saknade HA-integrations- och funktionsnamn lades till.
- TMX uppdateras med alla 109 aktuella käll- och referensposter; svenska mål skrivs över med de verifierade Lokalise-värdena.

- `is_reviewed`-flaggan är inte satt via API; behörighetsfelet HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 21284 | `component::vicare::entity::number::comfort_heating_temperature::name` | Comfort heating temperature | Komforttemperatur värme | Komforttemperatur för uppvärmning | Förtydligar vad komforttemperaturen avser. |
| 21285 | `component::vicare::entity::number::normal_heating_temperature::name` | Normal heating temperature | Normaltemperatur värme | Normaltemperatur för uppvärmning | Förtydligar vad normaltemperaturen avser. |
| 21286 | `component::vicare::entity::number::reduced_heating_temperature::name` | Reduced heating temperature | Reducerad temperatur värme | Sänkt temperatur för uppvärmning | Ersätter den oidiomatiska ”reducerad temperatur värme” och bevarar betydelsen. |
| 21306 | `component::vicare::entity::sensor::photovoltaic_power_production_current::name` | PV power | Solceller effekt | Solcellseffekt | Rättar särskrivningen. |
| 21307 | `component::vicare::entity::sensor::photovoltaic_status::name` | PV state | Solceller tillstånd | Solcellsstatus | Rättar särskrivningen och använder en naturlig statusbenämning. |
| 21312 | `component::water_heater::exceptions::operation_list_not_defined::message` | Operation mode {operation_mode} is not valid for {entity_id}. The operation list is not defined. | Driftläge {operation_mode} är inte giltigt för {entity_id}. Operationslistan är inte definierad. | Driftläget {operation_mode} är inte giltigt för {entity_id}. Listan över driftlägen är inte definierad. | Gör felmeddelandet idiomatiskt och behåller alla platshållare. |
| 21313 | `component::mqtt::exceptions::command_template_error::message` | Parsing template `{command_template}` for entity `{entity_id}` failed with error: {error}. | Tolkning av mall `{command_template}` för entitet `{entity_id}` misslyckades med fel: {error}. | Det gick inte att tolka mallen `{command_template}` för entiteten `{entity_id}`: {error}. | Översätter felbeskrivningen idiomatiskt och behåller kodmarkeringar och platshållare. |
| 21314 | `component::mqtt::exceptions::invalid_publish_topic::message` | Unable to publish: topic template `{topic_template}` produced an invalid topic `{topic}` after rendering ({error}) | Kan inte publicera: ämnesmallen `{topic_template}` producerade ett ogiltigt ämne `{topic}` efter rendering ({error}) | Det gick inte att publicera: ämnesmallen `{topic_template}` gav det ogiltiga MQTT-ämnet `{topic}` efter mallbearbetning ({error}). | Använder etablerad svensk MQTT-term och ersätter de engelska kalkeringarna. |
| 21335 | `component::webmin::entity::sensor::swap_free::name` | Swap free | Swap ledigt | Ledigt växlingsutrymme | Översätter ”swap” med etablerad svensk term. |
| 21336 | `component::webmin::entity::sensor::swap_total::name` | Swap total | Swap totalt | Totalt växlingsutrymme | Översätter ”swap” med etablerad svensk term. |
| 21343 | `component::tado::services::add_meter_reading::description` | Adds a meter reading to Tado Energy IQ. | Lägger till mätaravläsningar i Tado Energy IQ. | Lägger till en mätaravläsning i Tado Energy IQ. | Rättar pluralformen: tjänsten lägger till en avläsning. |
| 21344 | `component::tado::services::add_meter_reading::fields::config_entry::description` | Config entry to add meter reading to. | Konfigurationspost för att lägga till mätaravläsning till. | Konfigurationsposten som mätaravläsningen ska läggas till i. | Gör den avslutande prepositionen begriplig och idiomatisk. |
| 21359 | `component::enphase_envoy::entity::sensor::lifetime_net_consumption::name` | Lifetime net energy consumption | Livstid nettoenergiförbrukning | Total nettoenergiförbrukning | Ersätter den engelskpåverkade konstruktionen ”livstid nettoenergi”. |
| 21360 | `component::enphase_envoy::entity::sensor::lifetime_net_consumption_phase::name` | Lifetime net energy consumption {phase_name} | Livstid nettoenergiförbrukning {phase_name} | Total nettoenergiförbrukning {phase_name} | Ersätter den engelskpåverkade konstruktionen; platshållaren bevaras. |
| 21361 | `component::enphase_envoy::entity::sensor::lifetime_net_production::name` | Lifetime net energy production | Livstid nettoenergiproduktion | Total nettoenergiproduktion | Ersätter den engelskpåverkade konstruktionen ”livstid nettoenergi”. |
| 21362 | `component::enphase_envoy::entity::sensor::lifetime_net_production_phase::name` | Lifetime net energy production {phase_name} | Livstid nettoenergiproduktion {phase_name} | Total nettoenergiproduktion {phase_name} | Ersätter den engelskpåverkade konstruktionen; platshållaren bevaras. |
| 21363 | `component::enphase_envoy::entity::sensor::net_consumption::name` | Current net power consumption | Aktuell nettoströmförbrukning | Aktuell nettoeffektförbrukning | Rättar ”strömförbrukning”, som avser elektrisk ström snarare än effekt. |
| 21364 | `component::enphase_envoy::entity::sensor::net_consumption_phase::name` | Current net power consumption {phase_name} | Aktuell nettoströmförbrukning {phase_name} | Aktuell nettoeffektförbrukning {phase_name} | Rättar effektenheten; platshållaren bevaras. |
| 21365 | `component::enphase_envoy::entity::sensor::net_ct_frequency::name` | Frequency net consumption CT | Frekvens nettoförbrukning CT | Nettokonsumtionsmätarens frekvens | Rättar ordföljden och gör det tydligt vilken mätare värdet gäller. |
| 21366 | `component::enphase_envoy::entity::sensor::net_ct_frequency_phase::name` | Frequency net consumption CT {phase_name} | Frekvens nettoförbrukning CT {phase_name} | Nettokonsumtionsmätarens frekvens {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21367 | `component::enphase_envoy::entity::sensor::net_ct_metering_status::name` | Metering status net consumption CT | Mätstatus nettoförbrukning CT | Nettokonsumtionsmätarens mätstatus | Rättar ordföljden. |
| 21368 | `component::enphase_envoy::entity::sensor::net_ct_metering_status_phase::name` | Metering status net consumption CT {phase_name} | Mätstatus nettoförbrukning CT {phase_name} | Nettokonsumtionsmätarens mätstatus {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21369 | `component::enphase_envoy::entity::sensor::net_ct_status_flags::name` | Meter status flags active net consumption CT | Mätstatus flaggor aktiv nettoförbrukning CT | Nettokonsumtionsmätarens aktiva statusflaggor | Rättar ordföljden och anger att värdet avser aktiva statusflaggor. |
| 21370 | `component::enphase_envoy::entity::sensor::net_ct_status_flags_phase::name` | Meter status flags active net consumption CT {phase_name} | Mätstatus flaggor aktiv nettoförbrukning CT {phase_name} | Nettokonsumtionsmätarens aktiva statusflaggor {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21371 | `component::enphase_envoy::entity::sensor::net_ct_voltage::name` | Voltage net consumption CT | Spänning nettoförbrukning CT | Nettokonsumtionsmätarens spänning | Rättar ordföljden. |
| 21372 | `component::enphase_envoy::entity::sensor::net_ct_voltage_phase::name` | Voltage net consumption CT {phase_name} | Spänning nettoförbrukning CT {phase_name} | Nettokonsumtionsmätarens spänning {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21373 | `component::enphase_envoy::entity::sensor::production_ct_metering_status::name` | Metering status production CT | Mätstatus produktion CT | Produktionsmätarens mätstatus | Rättar ordföljden. |
| 21374 | `component::enphase_envoy::entity::sensor::production_ct_metering_status_phase::name` | Metering status production CT {phase_name} | Mätstatus produktion CT {phase_name} | Produktionsmätarens mätstatus {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21375 | `component::enphase_envoy::entity::sensor::production_ct_status_flags::name` | Meter status flags active production CT | Mätstatus flaggor aktiv produktion CT | Produktionsmätarens aktiva statusflaggor | Rättar ordföljden och anger att värdet avser aktiva statusflaggor. |
| 21376 | `component::enphase_envoy::entity::sensor::production_ct_status_flags_phase::name` | Meter status flags active production CT {phase_name} | Mätstatus flaggor aktiv produktion CT {phase_name} | Produktionsmätarens aktiva statusflaggor {phase_name} | Rättar ordföljden och bevarar fasplatshållaren. |
| 21381 | `component::kitchen_sink::device::n_ch_power_strip::name` | Power strip with {number_of_sockets} sockets | Eldosa med {number_of_sockets} uttag | Grenuttag med {number_of_sockets} uttag | Använder korrekt svensk term för en power strip. |
| 21386 | `component::ecovacs::entity::switch::cross_map_border_warning::name` | Cross map border warning | Varning för korsande kartkant | Varning vid passage över kartgräns | Rättar den oidiomatiska konstruktionen och tydliggör när varningen gäller. |
| 21387 | `component::ecovacs::entity::switch::move_up_warning::name` | Move up warning | Varning för att flytta upp | Lyftvarning | Dokumentationen beskriver detta som en varning när enheten lyfts. |
| 21388 | `component::ecovacs::entity::switch::safe_protect::name` | Safe protect | Säkert skydd | Skyddsfunktionen Safe Protect | Bevarar funktionsnamnet och gör dess roll begriplig. |

## Källfel rapporterade

- [Home Assistant-issue #195477](https://github.com/home-assistant/core/issues/195477): button_timer_60_minutes har samma källtext som 30-minuterstimern.
- [Home Assistant-issue #195484](https://github.com/home-assistant/core/issues/195484): UniFi Protect-meddelandet beskriver en MFA-tidsfrist från juli 2024 i framtidsform.

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 21278 | `component::husqvarna_automower::entity::sensor::total_charging_time::name` | aktuell källtext matchar | oförändrad |
| 21279 | `component::husqvarna_automower::entity::sensor::total_cutting_time::name` | aktuell källtext matchar | oförändrad |
| 21280 | `component::husqvarna_automower::entity::sensor::total_drive_distance::name` | aktuell källtext matchar | oförändrad |
| 21281 | `component::husqvarna_automower::entity::sensor::total_running_time::name` | aktuell källtext matchar | oförändrad |
| 21282 | `component::husqvarna_automower::entity::sensor::total_searching_time::name` | aktuell källtext matchar | oförändrad |
| 21283 | `component::husqvarna_automower::entity::switch::enable_schedule::name` | aktuell källtext matchar | oförändrad |
| 21284 | `component::vicare::entity::number::comfort_heating_temperature::name` | aktuell källtext matchar | ändrad |
| 21285 | `component::vicare::entity::number::normal_heating_temperature::name` | aktuell källtext matchar | ändrad |
| 21286 | `component::vicare::entity::number::reduced_heating_temperature::name` | aktuell källtext matchar | ändrad |
| 21287 | `component::tplink::config::error::invalid_auth` | aktuell källtext matchar | oförändrad |
| 21288 | `component::airzone_cloud::entity::binary_sensor::air_quality_active::name` | aktuell källtext matchar | oförändrad |
| 21289 | `component::moon::entity::sensor::phase::state_attributes::options::state::first_quarter` | referensmål verifierat | oförändrad |
| 21290 | `component::moon::entity::sensor::phase::state_attributes::options::state::full_moon` | referensmål verifierat | oförändrad |
| 21291 | `component::moon::entity::sensor::phase::state_attributes::options::state::last_quarter` | referensmål verifierat | oförändrad |
| 21292 | `component::moon::entity::sensor::phase::state_attributes::options::state::new_moon` | referensmål verifierat | oförändrad |
| 21293 | `component::moon::entity::sensor::phase::state_attributes::options::state::waning_crescent` | referensmål verifierat | oförändrad |
| 21294 | `component::moon::entity::sensor::phase::state_attributes::options::state::waning_gibbous` | referensmål verifierat | oförändrad |
| 21295 | `component::moon::entity::sensor::phase::state_attributes::options::state::waxing_crescent` | referensmål verifierat | oförändrad |
| 21296 | `component::moon::entity::sensor::phase::state_attributes::options::state::waxing_gibbous` | referensmål verifierat | oförändrad |
| 21297 | `component::glances::entity::sensor::processor_load::name` | aktuell källtext matchar | oförändrad |
| 21298 | `component::vicare::entity::sensor::ess_power_current::name` | aktuell källtext matchar | oförändrad |
| 21299 | `component::vicare::entity::sensor::ess_state::name` | aktuell källtext matchar | oförändrad |
| 21300 | `component::vicare::entity::sensor::ess_state::state::charge` | referensmål verifierat | oförändrad |
| 21301 | `component::vicare::entity::sensor::ess_state::state::discharge` | referensmål verifierat | oförändrad |
| 21302 | `component::vicare::entity::sensor::ess_state::state::standby` | referensmål verifierat | oförändrad |
| 21303 | `component::vicare::entity::sensor::pcc_energy_consumption::name` | aktuell källtext matchar | oförändrad |
| 21304 | `component::vicare::entity::sensor::pcc_energy_feed_in::name` | aktuell källtext matchar | oförändrad |
| 21305 | `component::vicare::entity::sensor::photovoltaic_energy_production_today::name` | aktuell källtext matchar | oförändrad |
| 21306 | `component::vicare::entity::sensor::photovoltaic_power_production_current::name` | aktuell källtext matchar | ändrad |
| 21307 | `component::vicare::entity::sensor::photovoltaic_status::name` | aktuell källtext matchar | ändrad |
| 21308 | `component::vicare::entity::sensor::photovoltaic_status::state::production` | aktuell källtext matchar | oförändrad |
| 21309 | `component::vicare::entity::sensor::photovoltaic_status::state::ready` | referensmål verifierat | oförändrad |
| 21310 | `component::technove::entity::switch::auto_charge::name` | aktuell källtext matchar | oförändrad |
| 21311 | `component::water_heater::exceptions::not_valid_operation_mode::message` | aktuell källtext matchar | oförändrad |
| 21312 | `component::water_heater::exceptions::operation_list_not_defined::message` | aktuell källtext matchar | ändrad |
| 21313 | `component::mqtt::exceptions::command_template_error::message` | aktuell källtext matchar | ändrad |
| 21314 | `component::mqtt::exceptions::invalid_publish_topic::message` | aktuell källtext matchar | ändrad |
| 21315 | `component::webmin::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 21316 | `component::webmin::config::abort::cannot_connect` | referensmål verifierat | oförändrad |
| 21317 | `component::webmin::config::abort::invalid_auth` | referensmål verifierat | oförändrad |
| 21318 | `component::webmin::config::abort::unknown` | referensmål verifierat | oförändrad |
| 21319 | `component::webmin::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 21320 | `component::webmin::config::error::invalid_auth` | referensmål verifierat | oförändrad |
| 21321 | `component::webmin::config::error::unknown` | referensmål verifierat | oförändrad |
| 21322 | `component::webmin::config::flow_title` | aktuell källtext matchar | oförändrad |
| 21323 | `component::webmin::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 21324 | `component::webmin::config::step::user::data::password` | referensmål verifierat | oförändrad |
| 21325 | `component::webmin::config::step::user::data::port` | referensmål verifierat | oförändrad |
| 21326 | `component::webmin::config::step::user::data::ssl` | referensmål verifierat | oförändrad |
| 21327 | `component::webmin::config::step::user::data::username` | referensmål verifierat | oförändrad |
| 21328 | `component::webmin::config::step::user::data::verify_ssl` | referensmål verifierat | oförändrad |
| 21329 | `component::webmin::config::step::user::description` | aktuell källtext matchar | oförändrad |
| 21330 | `component::webmin::entity::sensor::load_15m::name` | aktuell källtext matchar | oförändrad |
| 21331 | `component::webmin::entity::sensor::load_1m::name` | aktuell källtext matchar | oförändrad |
| 21332 | `component::webmin::entity::sensor::load_5m::name` | aktuell källtext matchar | oförändrad |
| 21333 | `component::webmin::entity::sensor::mem_free::name` | aktuell källtext matchar | oförändrad |
| 21334 | `component::webmin::entity::sensor::mem_total::name` | aktuell källtext matchar | oförändrad |
| 21335 | `component::webmin::entity::sensor::swap_free::name` | aktuell källtext matchar | ändrad |
| 21336 | `component::webmin::entity::sensor::swap_total::name` | aktuell källtext matchar | ändrad |
| 21337 | `component::weatherflow_cloud::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 21338 | `component::weatherflow_cloud::config::abort::reauth_successful` | referensmål verifierat | oförändrad |
| 21339 | `component::weatherflow_cloud::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 21340 | `component::weatherflow_cloud::config::error::invalid_api_key` | referensmål verifierat | oförändrad |
| 21341 | `component::weatherflow_cloud::config::step::user::data::api_token` | aktuell källtext matchar | oförändrad |
| 21342 | `component::weatherflow_cloud::config::step::user::description` | aktuell källtext matchar | oförändrad |
| 21343 | `component::tado::services::add_meter_reading::description` | aktuell källtext matchar | ändrad |
| 21344 | `component::tado::services::add_meter_reading::fields::config_entry::description` | aktuell källtext matchar | ändrad |
| 21345 | `component::tado::services::add_meter_reading::fields::config_entry::name` | aktuell källtext matchar | oförändrad |
| 21346 | `component::tado::services::add_meter_reading::fields::reading::description` | aktuell källtext matchar | oförändrad |
| 21347 | `component::tado::services::add_meter_reading::fields::reading::name` | aktuell källtext matchar | oförändrad |
| 21348 | `component::tado::services::add_meter_reading::name` | aktuell källtext matchar | oförändrad |
| 21349 | `component::logi_circle::issues::integration_removed::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 21350 | `component::logi_circle::issues::integration_removed::title` | saknar källväg; tidigare rapporterad | oförändrad |
| 21351 | `component::ambiclimate::issues::integration_removed::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 21352 | `component::ambiclimate::issues::integration_removed::title` | saknar källväg; tidigare rapporterad | oförändrad |
| 21353 | `component::asterisk_mbox::issues::deprecated_integration::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 21354 | `component::asterisk_mbox::issues::deprecated_integration::title` | saknar källväg; tidigare rapporterad | oförändrad |
| 21355 | `component::mailbox::issues::deprecated_mailbox::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 21356 | `component::mailbox::issues::deprecated_mailbox::title` | saknar källväg; tidigare rapporterad | oförändrad |
| 21357 | `component::homeassistant::config::abort::single_instance_allowed` | referensmål verifierat | oförändrad |
| 21358 | `component::homeassistant::config::step` | saknar källväg; tidigare rapporterad | oförändrad |
| 21359 | `component::enphase_envoy::entity::sensor::lifetime_net_consumption::name` | aktuell källtext matchar | ändrad |
| 21360 | `component::enphase_envoy::entity::sensor::lifetime_net_consumption_phase::name` | aktuell källtext matchar | ändrad |
| 21361 | `component::enphase_envoy::entity::sensor::lifetime_net_production::name` | aktuell källtext matchar | ändrad |
| 21362 | `component::enphase_envoy::entity::sensor::lifetime_net_production_phase::name` | aktuell källtext matchar | ändrad |
| 21363 | `component::enphase_envoy::entity::sensor::net_consumption::name` | aktuell källtext matchar | ändrad |
| 21364 | `component::enphase_envoy::entity::sensor::net_consumption_phase::name` | aktuell källtext matchar | ändrad |
| 21365 | `component::enphase_envoy::entity::sensor::net_ct_frequency::name` | aktuell källtext matchar | ändrad |
| 21366 | `component::enphase_envoy::entity::sensor::net_ct_frequency_phase::name` | aktuell källtext matchar | ändrad |
| 21367 | `component::enphase_envoy::entity::sensor::net_ct_metering_status::name` | aktuell källtext matchar | ändrad |
| 21368 | `component::enphase_envoy::entity::sensor::net_ct_metering_status_phase::name` | aktuell källtext matchar | ändrad |
| 21369 | `component::enphase_envoy::entity::sensor::net_ct_status_flags::name` | aktuell källtext matchar | ändrad |
| 21370 | `component::enphase_envoy::entity::sensor::net_ct_status_flags_phase::name` | aktuell källtext matchar | ändrad |
| 21371 | `component::enphase_envoy::entity::sensor::net_ct_voltage::name` | aktuell källtext matchar | ändrad |
| 21372 | `component::enphase_envoy::entity::sensor::net_ct_voltage_phase::name` | aktuell källtext matchar | ändrad |
| 21373 | `component::enphase_envoy::entity::sensor::production_ct_metering_status::name` | aktuell källtext matchar | ändrad |
| 21374 | `component::enphase_envoy::entity::sensor::production_ct_metering_status_phase::name` | aktuell källtext matchar | ändrad |
| 21375 | `component::enphase_envoy::entity::sensor::production_ct_status_flags::name` | aktuell källtext matchar | ändrad |
| 21376 | `component::enphase_envoy::entity::sensor::production_ct_status_flags_phase::name` | aktuell källtext matchar | ändrad |
| 21377 | `component::comelit::entity::sensor::dehumidifier::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 21378 | `component::comelit::entity::sensor::humidifier::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 21379 | `component::comelit::exceptions::humidity_while_off::message` | aktuell källtext matchar | oförändrad |
| 21380 | `component::balboa::entity::fan::pump::name` | aktuell källtext matchar | oförändrad |
| 21381 | `component::kitchen_sink::device::n_ch_power_strip::name` | aktuell källtext matchar | ändrad |
| 21382 | `component::balboa::entity::light::light_of_n::name` | aktuell källtext matchar | oförändrad |
| 21383 | `component::balboa::entity::light::only_light::name` | aktuell källtext matchar | oförändrad |
| 21384 | `component::ecovacs::entity::switch::border_switch::name` | aktuell källtext matchar | oförändrad |
| 21385 | `component::ecovacs::entity::switch::child_lock::name` | aktuell källtext matchar | oförändrad |
| 21386 | `component::ecovacs::entity::switch::cross_map_border_warning::name` | aktuell källtext matchar | ändrad |
| 21387 | `component::ecovacs::entity::switch::move_up_warning::name` | aktuell källtext matchar | ändrad |
| 21388 | `component::ecovacs::entity::switch::safe_protect::name` | aktuell källtext matchar | ändrad |
| 21389 | `component::vallox::entity::date::filter_change_date::name` | aktuell källtext matchar | oförändrad |
| 21390 | `component::idasen_desk::entity::button::connect::name` | referensmål verifierat | oförändrad |
| 21391 | `component::idasen_desk::entity::button::disconnect::name` | referensmål verifierat | oförändrad |
| 21392 | `component::onvif::entity::switch::autofocus::name` | aktuell källtext matchar | oförändrad |
| 21393 | `component::onvif::entity::switch::ir_lamp::name` | aktuell källtext matchar | oförändrad |
| 21394 | `component::onvif::entity::switch::wiper::name` | aktuell källtext matchar | oförändrad |
| 21395 | `component::ping::entity::sensor::round_trip_time_avg::name` | aktuell källtext matchar | oförändrad |
| 21396 | `component::ping::entity::sensor::round_trip_time_max::name` | aktuell källtext matchar | oförändrad |
| 21397 | `component::ping::entity::sensor::round_trip_time_mdev::name` | aktuell källtext matchar | oförändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 21349 | `component::logi_circle::issues::integration_removed::description` | Logitech stopped accepting applications for access to the Logi Circle API in May 2022, and the Logi Circle integration will be removed from Home Assistant.

To resolve this issue, please remove the integration entries from your Home Assistant setup. [Click here to see your existing Logi Circle integration entries]({entries}). |
| 21350 | `component::logi_circle::issues::integration_removed::title` | The Logi Circle integration has been deprecated and will be removed |
| 21351 | `component::ambiclimate::issues::integration_removed::description` | All Ambiclimate services will be terminated, effective March 31, 2024, as Ambi Labs winds down business operations, and the Ambiclimate integration will be removed from Home Assistant.

To resolve this issue, please remove the integration entries from your Home Assistant setup. [Click here to see your existing Logi Circle integration entries]({entries}). |
| 21352 | `component::ambiclimate::issues::integration_removed::title` | The Ambiclimate integration has been deprecated and will be removed |
| 21353 | `component::asterisk_mbox::issues::deprecated_integration::description` | {integration_title} is being removed as the `{mailbox}` platform is being removed and {integration_title} supports no other platforms. Remove the `{domain}` configuration from your configuration.yaml file and restart Home Assistant to fix this issue. |
| 21354 | `component::asterisk_mbox::issues::deprecated_integration::title` | The {integration_title} is being removed |
| 21355 | `component::mailbox::issues::deprecated_mailbox::description` | The mailbox platform is being removed. Please report it to the author of the "{integration_domain}" custom integration. |
| 21356 | `component::mailbox::issues::deprecated_mailbox::title` | The mailbox platform is being removed |
| 21358 | `component::homeassistant::config::step` | {"one":"","other":""} |
| 21377 | `component::comelit::entity::sensor::dehumidifier::name` | Dehumidifier |
| 21378 | `component::comelit::entity::sensor::humidifier::name` | Humidifier |

## Osäkra fall och källvägsuppföljning

- Position 21358 (`component::homeassistant::config::step`) har pluralobjekt men saknar aktuell källtext; behålls tills rätt källa kan fastställas.
- Position 21384 (`component::ecovacs::entity::switch::border_switch::name`) saknar dokumenterad betydelse i HA-källan; den befintliga översättningen behålls i väntan på produktspecifik referens.
- Övriga tio historiska nycklar utan aktuell källväg var tidigare rapporterade; de bevaras i Lokalise och hålls utanför TMX.

Nästa granskning: position 21398. Core-omfattningen är fortsatt pågående.
