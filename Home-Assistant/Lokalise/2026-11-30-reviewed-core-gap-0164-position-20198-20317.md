# Home Assistant Core – radgranskning position 20198–20317

Batch 164: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 86 aktuella källmatchningar och 22 referensanvändningar granskades; alla 22 referenskanter matchar sina mål.
- 12 nycklar saknar direkt aktuell Core-källväg; alla 12 fanns redan i tidigare rapporter och dokumenteras för uppföljning.
- 33 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; Withings-termerna `Elektrodermal` och `visceralt` samt Tedee-produktnamn lades till.
- TMX uppdateras med alla 108 aktuella käll- och referensposter; svenska mål skrivs över med de verifierade Lokalise-värdena.
- Osäkert: `component::netgear_lte::entity::sensor::register_network_display::name` (”Register network display”); exakt betydelse i beroendebiblioteket behöver verifieras innan översättning.
- `is_reviewed`-flaggan är inte satt via API; behörighetsfelet HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 20199 | `component::trend::options::step::init::data_description::sample_duration` | The duration in seconds to store samples for. Samples older than this value will be discarded. | Varaktigheten i sekunder som datapunkter kommer att lagras. Datapunkter som är äldre än det här värdet kommer att kasseras. | Hur länge datapunkter ska sparas, i sekunder. Äldre datapunkter tas bort. | Gör instruktionen direkt och uttrycker discarded som att datapunkterna tas bort. |
| 20200 | `component::climate::exceptions::not_valid_fan_mode::message` | Fan mode {mode} is not valid. Valid fan modes are: {modes}. | Fläktläget {mode} är inte giltigt. Giltiga fläktlägen är: {modes}. | Ogiltigt fläktläge: {mode}. Giltiga fläktlägen är: {modes}. | Tar bort upprepningen av att läget inte är giltigt och bevarar båda platshållarna. |
| 20201 | `component::climate::exceptions::not_valid_preset_mode::message` | Preset mode {mode} is not valid. Valid preset modes are: {modes}. | Förinställt läge {mode} är inte giltigt. Giltiga förinställda lägen är: {modes}. | Ogiltigt förinställt läge: {mode}. Giltiga förinställda lägen är: {modes}. | Gör felmeddelandet mer direkt och bevarar båda platshållarna. |
| 20202 | `component::climate::exceptions::not_valid_swing_mode::message` | Swing mode {mode} is not valid. Valid swing modes are: {modes}. | Svängläget {mode} är inte giltigt. Giltiga svänglägen är: {modes}. | Ogiltigt svängläge: {mode}. Giltiga svänglägen är: {modes}. | Gör felmeddelandet mer direkt och bevarar båda platshållarna. |
| 20204 | `component::comelit::entity::sensor::zone_status::state::armed` | Armed | Larmat | Tillkopplad | Återger säkerhetssystemets armerade läge med etablerad svensk term. |
| 20205 | `component::comelit::entity::sensor::zone_status::state::excluded` | Excluded | Utesluten | Förbikopplad | Använder larmtermen för en zon som har undantagits från övervakningen. |
| 20206 | `component::comelit::entity::sensor::zone_status::state::faulty` | Faulty | Felaktig | Felstatus | Undviker att beskriva zonen som felaktig; källan anger statusen faulty. |
| 20207 | `component::comelit::entity::sensor::zone_status::state::inhibited` | Inhibited | Inhiberad | Inaktiverad | Ersätter den ovanliga direktöversättningen och beskriver en inhiberad zon. |
| 20211 | `component::comelit::entity::sensor::zone_status::state::sabotated` | Sabotated | Saboterad | Sabotage | Använder den svenska larmtermen för sabotageindikering. |
| 20223 | `component::zha::entity::number::local_temperature_calibration::name` | Local temperature offset | Lokal temperatur offset | Lokal temperaturavvikelse | Rättar den oidiomatiska sammansättningen "temperatur offset". |
| 20224 | `component::asuswrt::entity::sensor::5ghz_2_temperature::name` | 5GHz temperature (Radio 2) | 5GHz-temperatur (Radio 2) | 5 GHz-temperatur (radio 2) | Skriver frekvensbandet med mellanrum mellan tal och enhet. |
| 20225 | `component::asuswrt::entity::sensor::6ghz_temperature::name` | 6GHz temperature | 6GHz-temperatur | 6 GHz-temperatur | Skriver frekvensbandet med mellanrum mellan tal och enhet. |
| 20227 | `component::blink::exceptions::integration_not_found::message` | Integration "{target}" not found in registry. | Integration "{target}" hittades inte i registret. | Integrationen "{target}" hittades inte i registret. | Översätter integration och bevarar platshållaren och meningen. |
| 20234 | `component::netgear_lte::entity::binary_sensor::mobile_connected::name` | Mobile connected | Mobil uppkopplad | Mobilt nätverk anslutet | Förtydligar att anslutningen gäller det mobila nätverket. |
| 20236 | `component::netgear_lte::entity::binary_sensor::wire_connected::name` | Wire connected | Kabel ansluten | Kabelanslutning | Ersätter den felaktiga särskrivningen och ger en naturlig statusetikett. |
| 20237 | `component::netgear_lte::entity::sensor::band::name` | Current band | Nuvarande band | Aktuellt frekvensband | Förtydligar att band avser LTE-frekvensband. |
| 20239 | `component::netgear_lte::entity::sensor::connection_text::name` | Connection text | Anslutningstext | Anslutningsstatus | Använder en begriplig etikett för en diagnostisk sensor. |
| 20243 | `component::netgear_lte::entity::sensor::rx_level::name` | Rx level | Rx-nivå | Mottagen signalnivå | Förtydligar RX som mottagen signalnivå. |
| 20244 | `component::netgear_lte::entity::sensor::service_type::name` | Service type | Servicetyp | Nättjänsttyp | Sätter service type i sammanhanget för mobilnätet. |
| 20245 | `component::netgear_lte::entity::sensor::sms::name` | SMS | SMS | Olästa SMS | Källkoden räknar endast olästa SMS. |
| 20246 | `component::netgear_lte::entity::sensor::sms_total::name` | SMS total | SMS totalt | Totalt antal SMS | Gör totalsensorns namn idiomatiskt. |
| 20247 | `component::netgear_lte::entity::sensor::tx_level::name` | Tx level | Tx-nivå | Sänd signalnivå | Förtydligar TX som sänd signalnivå. |
| 20248 | `component::netgear_lte::entity::sensor::upstream::name` | Upstream | Uppströms | Upplänk | Använder svensk nätverksterminologi. |
| 20249 | `component::netgear_lte::entity::sensor::usage::name` | Usage | Användning | Dataförbrukning | Källkoden visar datamängd i byte, inte generell användning. |
| 20264 | `component::tedee::entity::sensor::pullspring_duration::name` | Pullspring duration | Dragfjäderns varaktighet | Indragningstid för fallkolven | Översätter funktionen utifrån Tedee-dokumentationen: tiden som dörrens fallkolv hålls indragen. |
| 20265 | `component::tedee::entity::binary_sensor::pullspring_enabled::name` | Pullspring enabled | Dragfjäder aktiverad | Indragning av fallkolven aktiverad | Beskriver att funktionen för att dra in dörrens fallkolv är aktiverad. |
| 20266 | `component::tedee::entity::binary_sensor::semi_locked::name` | Semi locked | Semi-låst | Låset i mellanläge | Beskriver låsets läge mellan ändpositionerna i stället för den oidiomatiska "semi-låst". |
| 20285 | `component::todo::exceptions::item_not_found::message` | Unable to find to-do list item: {item} | Det gick inte att hitta att-göra-uppgift: {item} | Det gick inte att hitta uppgiften {item} i att-göra-listan. | Rättar den staplade sammansättningen och gör tydligt var uppgiften söks. |
| 20292 | `component::emonitor::entity::sensor::max::name` | {label} max | {label} max | Maxvärde för {label} | Förtydligar max och följer motsvarande etikett för genomsnitt. |
| 20293 | `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::name` | Call monitor {phonebook_name} | Övervakning av samtal {phonebook_name} | Samtalsövervakning {phonebook_name} | Gör sensorbenämningen idiomatisk och bevarar platshållaren. |
| 20294 | `component::conversation::services::process::fields::conversation_id::description` | ID of the conversation, to be able to continue a previous conversation | ID för konversationen, för att kunna fortsätta en tidigare konversation | Konversationens ID, som behövs för att fortsätta en tidigare konversation. | Rättar den lösryckta förklaringen och behåller innebörden. |
| 20257 | `component::tedee::config::step::user::data_description::local_access_token` | You can find it in the tedee app under "Bridge Settings" -> "Local API". | Du hittar den i tedee-appen under "Bridge Settings" -> "Local API". | Du hittar den i Tedee-appen under ”Bridge Settings” → ”Local API”. | Använder produktens etablerade versalisering och svensk citattypografi; de engelska menyetiketterna bevaras så att de går att hitta i appen. |
| 20276 | `component::tedee::config::step::reauth_confirm::data_description::local_access_token` | You can find it in the tedee app under "Bridge Settings" -> "Local API". | Du hittar den i tedee-appen under "Bridge Settings" -> "Local API". | Du hittar den i Tedee-appen under ”Bridge Settings” → ”Local API”. | Använder produktens etablerade versalisering och svensk citattypografi; de engelska menyetiketterna bevaras så att de går att hitta i appen. |

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 20198 | `component::trend::options::step::init::data_description::min_samples` | aktuell källtext matchar | oförändrad |
| 20199 | `component::trend::options::step::init::data_description::sample_duration` | aktuell källtext matchar | ändrad |
| 20200 | `component::climate::exceptions::not_valid_fan_mode::message` | aktuell källtext matchar | ändrad |
| 20201 | `component::climate::exceptions::not_valid_preset_mode::message` | aktuell källtext matchar | ändrad |
| 20202 | `component::climate::exceptions::not_valid_swing_mode::message` | aktuell källtext matchar | ändrad |
| 20203 | `component::comelit::entity::sensor::zone_status::state::alarm` | aktuell källtext matchar | oförändrad |
| 20204 | `component::comelit::entity::sensor::zone_status::state::armed` | aktuell källtext matchar | ändrad |
| 20205 | `component::comelit::entity::sensor::zone_status::state::excluded` | aktuell källtext matchar | ändrad |
| 20206 | `component::comelit::entity::sensor::zone_status::state::faulty` | aktuell källtext matchar | ändrad |
| 20207 | `component::comelit::entity::sensor::zone_status::state::inhibited` | aktuell källtext matchar | ändrad |
| 20208 | `component::comelit::entity::sensor::zone_status::state::isolated` | aktuell källtext matchar | oförändrad |
| 20209 | `component::comelit::entity::sensor::zone_status::state::open` | referensmål verifierat | oförändrad |
| 20210 | `component::comelit::entity::sensor::zone_status::state::rest` | aktuell källtext matchar | oförändrad |
| 20211 | `component::comelit::entity::sensor::zone_status::state::sabotated` | aktuell källtext matchar | ändrad |
| 20212 | `component::withings::entity::sensor::electrodermal_activity_feet::name` | aktuell källtext matchar | oförändrad |
| 20213 | `component::withings::entity::sensor::electrodermal_activity_left_foot::name` | aktuell källtext matchar | oförändrad |
| 20214 | `component::withings::entity::sensor::electrodermal_activity_right_foot::name` | aktuell källtext matchar | oförändrad |
| 20215 | `component::withings::entity::sensor::visceral_fat_index::name` | aktuell källtext matchar | oförändrad |
| 20216 | `component::sql::config::error::multiple_queries` | aktuell källtext matchar | oförändrad |
| 20217 | `component::sql::config::error::query_no_read_only` | aktuell källtext matchar | oförändrad |
| 20218 | `component::sql::options::error::multiple_queries` | referensmål verifierat | oförändrad |
| 20219 | `component::sql::options::error::query_no_read_only` | referensmål verifierat | oförändrad |
| 20220 | `component::zha::entity::select::decoupled_mode::name` | aktuell källtext matchar | oförändrad |
| 20221 | `component::zha::entity::select::detection_distance::name` | aktuell källtext matchar | oförändrad |
| 20222 | `component::zha::entity::select::switch_mode::name` | aktuell källtext matchar | oförändrad |
| 20223 | `component::zha::entity::number::local_temperature_calibration::name` | aktuell källtext matchar | ändrad |
| 20224 | `component::asuswrt::entity::sensor::5ghz_2_temperature::name` | aktuell källtext matchar | ändrad |
| 20225 | `component::asuswrt::entity::sensor::6ghz_temperature::name` | aktuell källtext matchar | ändrad |
| 20226 | `component::permobil::entity::sensor::record_distance::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20227 | `component::blink::exceptions::integration_not_found::message` | aktuell källtext matchar | ändrad |
| 20228 | `component::blink::issues::service_deprecation::fix_flow::step::confirm::description` | aktuell källtext matchar | oförändrad |
| 20229 | `component::blink::issues::service_deprecation::fix_flow::step::confirm::title` | referensmål verifierat | oförändrad |
| 20230 | `component::blink::issues::service_deprecation::title` | aktuell källtext matchar | oförändrad |
| 20231 | `component::blink::services::send_pin::fields::config_entry_id::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20232 | `component::blink::services::send_pin::fields::config_entry_id::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20233 | `component::starline::entity::sensor::gps_count::name` | aktuell källtext matchar | oförändrad |
| 20234 | `component::netgear_lte::entity::binary_sensor::mobile_connected::name` | aktuell källtext matchar | ändrad |
| 20235 | `component::netgear_lte::entity::binary_sensor::roaming::name` | aktuell källtext matchar | oförändrad |
| 20236 | `component::netgear_lte::entity::binary_sensor::wire_connected::name` | aktuell källtext matchar | ändrad |
| 20237 | `component::netgear_lte::entity::sensor::band::name` | aktuell källtext matchar | ändrad |
| 20238 | `component::netgear_lte::entity::sensor::cell_id::name` | aktuell källtext matchar | oförändrad |
| 20239 | `component::netgear_lte::entity::sensor::connection_text::name` | aktuell källtext matchar | ändrad |
| 20240 | `component::netgear_lte::entity::sensor::connection_type::name` | aktuell källtext matchar | oförändrad |
| 20241 | `component::netgear_lte::entity::sensor::radio_quality::name` | aktuell källtext matchar | oförändrad |
| 20242 | `component::netgear_lte::entity::sensor::register_network_display::name` | aktuell källtext matchar | oförändrad |
| 20243 | `component::netgear_lte::entity::sensor::rx_level::name` | aktuell källtext matchar | ändrad |
| 20244 | `component::netgear_lte::entity::sensor::service_type::name` | aktuell källtext matchar | ändrad |
| 20245 | `component::netgear_lte::entity::sensor::sms::name` | aktuell källtext matchar | ändrad |
| 20246 | `component::netgear_lte::entity::sensor::sms_total::name` | aktuell källtext matchar | ändrad |
| 20247 | `component::netgear_lte::entity::sensor::tx_level::name` | aktuell källtext matchar | ändrad |
| 20248 | `component::netgear_lte::entity::sensor::upstream::name` | aktuell källtext matchar | ändrad |
| 20249 | `component::netgear_lte::entity::sensor::usage::name` | aktuell källtext matchar | ändrad |
| 20250 | `component::tedee::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20251 | `component::tedee::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20252 | `component::tedee::config::error::invalid_api_key` | referensmål verifierat | oförändrad |
| 20253 | `component::tedee::config::error::invalid_host` | referensmål verifierat | oförändrad |
| 20254 | `component::tedee::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20255 | `component::tedee::config::step::user::data::local_access_token` | aktuell källtext matchar | oförändrad |
| 20256 | `component::tedee::config::step::user::data_description::host` | aktuell källtext matchar | oförändrad |
| 20257 | `component::tedee::config::step::user::data_description::local_access_token` | aktuell källtext matchar | ändrad |
| 20258 | `component::tedee::config::step::user::title` | aktuell källtext matchar | oförändrad |
| 20259 | `component::roomba::entity::sensor::total_cleaned_area::name` | aktuell källtext matchar | oförändrad |
| 20260 | `component::blue_current::config::abort::reauth_successful` | saknar källväg; tidigare rapporterad | oförändrad |
| 20261 | `component::blue_current::config::abort::wrong_account` | aktuell källtext matchar | oförändrad |
| 20262 | `component::vacuum::services::toggle::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20263 | `component::vacuum::services::toggle::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20264 | `component::tedee::entity::sensor::pullspring_duration::name` | aktuell källtext matchar | ändrad |
| 20265 | `component::tedee::entity::binary_sensor::pullspring_enabled::name` | aktuell källtext matchar | ändrad |
| 20266 | `component::tedee::entity::binary_sensor::semi_locked::name` | aktuell källtext matchar | ändrad |
| 20267 | `component::tami4::entity::button::boil_water::name` | aktuell källtext matchar | oförändrad |
| 20268 | `component::energyzero::exceptions::invalid_config_entry::message` | saknar källväg; tidigare rapporterad | oförändrad |
| 20269 | `component::energyzero::exceptions::unloaded_config_entry::message` | saknar källväg; tidigare rapporterad | oförändrad |
| 20270 | `component::energyzero::services::get_energy_prices::fields::config_entry::description` | referensmål verifierat | oförändrad |
| 20271 | `component::energyzero::services::get_energy_prices::fields::config_entry::name` | referensmål verifierat | oförändrad |
| 20272 | `component::energyzero::services::get_gas_prices::fields::config_entry::description` | aktuell källtext matchar | oförändrad |
| 20273 | `component::energyzero::services::get_gas_prices::fields::config_entry::name` | aktuell källtext matchar | oförändrad |
| 20274 | `component::tedee::config::abort::reauth_successful` | saknar källväg; tidigare rapporterad | oförändrad |
| 20275 | `component::tedee::config::step::reauth_confirm::data::local_access_token` | referensmål verifierat | oförändrad |
| 20276 | `component::tedee::config::step::reauth_confirm::data_description::local_access_token` | referensmål verifierat | ändrad |
| 20277 | `component::tedee::config::step::reauth_confirm::description` | aktuell källtext matchar | oförändrad |
| 20278 | `component::tedee::config::step::reauth_confirm::title` | aktuell källtext matchar | oförändrad |
| 20279 | `component::logbook::title` | aktuell källtext matchar | oförändrad |
| 20280 | `component::reolink::entity::number::image_brightness::name` | aktuell källtext matchar | oförändrad |
| 20281 | `component::reolink::entity::number::image_contrast::name` | aktuell källtext matchar | oförändrad |
| 20282 | `component::reolink::entity::number::image_hue::name` | aktuell källtext matchar | oförändrad |
| 20283 | `component::reolink::entity::number::image_saturation::name` | aktuell källtext matchar | oförändrad |
| 20284 | `component::reolink::entity::number::image_sharpness::name` | aktuell källtext matchar | oförändrad |
| 20285 | `component::todo::exceptions::item_not_found::message` | aktuell källtext matchar | ändrad |
| 20286 | `component::todo::exceptions::update_field_not_supported::message` | aktuell källtext matchar | oförändrad |
| 20287 | `component::holiday::title` | aktuell källtext matchar | oförändrad |
| 20288 | `component::streamlabswater::entity::sensor::daily_usage::name` | aktuell källtext matchar | oförändrad |
| 20289 | `component::streamlabswater::entity::sensor::monthly_usage::name` | aktuell källtext matchar | oförändrad |
| 20290 | `component::streamlabswater::entity::sensor::yearly_usage::name` | aktuell källtext matchar | oförändrad |
| 20291 | `component::emonitor::entity::sensor::average::name` | aktuell källtext matchar | oförändrad |
| 20292 | `component::emonitor::entity::sensor::max::name` | aktuell källtext matchar | ändrad |
| 20293 | `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::name` | aktuell källtext matchar | ändrad |
| 20294 | `component::conversation::services::process::fields::conversation_id::description` | aktuell källtext matchar | ändrad |
| 20295 | `component::conversation::services::process::fields::conversation_id::name` | aktuell källtext matchar | oförändrad |
| 20296 | `component::streamlabswater::entity::binary_sensor::away_mode::name` | aktuell källtext matchar | oförändrad |
| 20297 | `component::efergy::entity::sensor::power_usage::name` | aktuell källtext matchar | oförändrad |
| 20298 | `component::rainforest_raven::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20299 | `component::rainforest_raven::config::abort::already_in_progress` | referensmål verifierat | oförändrad |
| 20300 | `component::rainforest_raven::config::abort::no_devices_found` | aktuell källtext matchar | oförändrad |
| 20301 | `component::rainforest_raven::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20302 | `component::rainforest_raven::config::error::timeout_connect` | referensmål verifierat | oförändrad |
| 20303 | `component::rainforest_raven::config::step::meters::data::mac` | aktuell källtext matchar | oförändrad |
| 20304 | `component::rainforest_raven::config::step::user::data::device` | referensmål verifierat | oförändrad |
| 20305 | `component::rainforest_raven::entity::sensor::meter_price::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20306 | `component::rainforest_raven::entity::sensor::meter_price::state_attributes::rate_label::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20307 | `component::rainforest_raven::entity::sensor::meter_price::state_attributes::tier::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20308 | `component::rainforest_raven::entity::sensor::power_demand::name` | aktuell källtext matchar | oförändrad |
| 20309 | `component::rainforest_raven::entity::sensor::signal_strength::name` | aktuell källtext matchar | oförändrad |
| 20310 | `component::rainforest_raven::entity::sensor::signal_strength::state_attributes::channel::name` | aktuell källtext matchar | oförändrad |
| 20311 | `component::rainforest_raven::entity::sensor::total_energy_delivered::name` | aktuell källtext matchar | oförändrad |
| 20312 | `component::rainforest_raven::entity::sensor::total_energy_received::name` | aktuell källtext matchar | oförändrad |
| 20313 | `component::hko::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20314 | `component::hko::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20315 | `component::hko::config::error::unknown` | referensmål verifierat | oförändrad |
| 20316 | `component::hko::config::step::user::data::location` | referensmål verifierat | oförändrad |
| 20317 | `component::hko::config::step::user::description` | aktuell källtext matchar | oförändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 20226 | `component::permobil::entity::sensor::record_distance::name` | Record distance |
| 20231 | `component::blink::services::send_pin::fields::config_entry_id::description` | The Blink integration ID. |
| 20232 | `component::blink::services::send_pin::fields::config_entry_id::name` | Integration ID |
| 20260 | `component::blue_current::config::abort::reauth_successful` | Re-authentication was successful |
| 20262 | `component::vacuum::services::toggle::description` | Toggles a vacuum cleaner on/off. |
| 20263 | `component::vacuum::services::toggle::name` | Toggle vacuum cleaner |
| 20268 | `component::energyzero::exceptions::invalid_config_entry::message` | Invalid config entry provided. Got {config_entry} |
| 20269 | `component::energyzero::exceptions::unloaded_config_entry::message` | Invalid config entry provided. {config_entry} is not loaded. |
| 20274 | `component::tedee::config::abort::reauth_successful` | Re-authentication was successful |
| 20305 | `component::rainforest_raven::entity::sensor::meter_price::name` | Meter price |
| 20306 | `component::rainforest_raven::entity::sensor::meter_price::state_attributes::rate_label::name` | Rate |
| 20307 | `component::rainforest_raven::entity::sensor::meter_price::state_attributes::tier::name` | Tier |

Nästa granskning: position 20318. Core-omfattningen är fortsatt pågående.
