# Home Assistant Core – radgranskning position 20078–20197

Batch 163: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 82 aktuella källmatchningar och 33 referensanvändningar kontrollerades; alla 33 referenskanter matchar sina mål.
- 5 nycklar saknar direkt aktuell Core-källväg; samtliga hade tidigare rapporterats och står kvar som uppföljning.
- 43 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; `EVSE` och `Laddpunktstimer` tillagda efter kontroll mot V2C-källsträngar.
- TMX uppdateras med alla 115 aktuella käll- och referensposter; sparade svenska värden skriver över tidigare TM-värden.
- `is_reviewed`-flaggan är inte satt via API; rollens behörighetsfel HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 20078 | `component::blue_current::entity::sensor::actual_v2::name` | Voltage phase 2 | Spänning, fas 2 | Spänning fas 2 | Tar bort onödigt kommatecken och harmoniserar med motsvarande fasnamn. |
| 20079 | `component::blue_current::entity::sensor::actual_v3::name` | Voltage phase 3 | Spänning, fas 3 | Spänning fas 3 | Tar bort onödigt kommatecken och harmoniserar med motsvarande fasnamn. |
| 20083 | `component::blue_current::entity::sensor::grid_actual_p1::name` | Grid current phase 1 | Elnätsström, fas 1 | Nätström fas 1 | Rättar den oidiomatiska sammansättningen 'elnätsström'. |
| 20084 | `component::blue_current::entity::sensor::grid_actual_p2::name` | Grid current phase 2 | Elnätsström, fas 2 | Nätström fas 2 | Rättar den oidiomatiska sammansättningen 'elnätsström'. |
| 20085 | `component::blue_current::entity::sensor::grid_actual_p3::name` | Grid current phase 3 | Elnätsström, fas 3 | Nätström fas 3 | Rättar den oidiomatiska sammansättningen 'elnätsström'. |
| 20086 | `component::blue_current::entity::sensor::grid_avg_current::name` | Average grid current | Genomsnittlig elnätsström | Genomsnittlig nätström | Rättar den oidiomatiska sammansättningen 'elnätsström'. |
| 20087 | `component::blue_current::entity::sensor::grid_max_current::name` | Max grid current | Maximal elnätsström | Maximal nätström | Rättar den oidiomatiska sammansättningen 'elnätsström'. |
| 20088 | `component::blue_current::entity::sensor::max_offline::name` | Offline max usage | Offline max användning | Maximal ström vid nedkoppling | Källkoden visar att värdet mäts i ampere; det är en strömgräns, inte allmän användning. |
| 20089 | `component::blue_current::entity::sensor::max_usage::name` | Max usage | Max användning | Maximal ström | Källkoden visar att värdet mäts i ampere; det är en strömgräns, inte allmän användning. |
| 20091 | `component::blue_current::entity::sensor::smartcharging_max_usage::name` | Smart charging max usage | Smart laddning max användning | Maximal ström vid smartladdning | Källkoden visar att värdet mäts i ampere; det är en strömgräns, inte allmän användning. |
| 20092 | `component::blue_current::entity::sensor::start_datetime::name` | Started on | Startades | Starttid | Nyckeln och sensorns källkod visar att detta är en tidpunkt, inte en händelsefras. |
| 20093 | `component::blue_current::entity::sensor::stop_datetime::name` | Stopped on | Stoppades | Stopptid | Nyckeln och sensorns källkod visar att detta är en tidpunkt, inte en händelsefras. |
| 20100 | `component::blue_current::entity::sensor::vehicle_status::state::vehicle_detected` | Detected | Detekterad | Upptäckt | Rättar böjningsformen för statusvärdet. |
| 20107 | `component::sonos::entity::number::sub_crossover::name` | Sub crossover frequency | Frekvens för sub-crossover | Subwooferns delningsfrekvens | Använder etablerat svenskt ljudtekniskt uttryck i stället för engelsk-svensk sammansättning. |
| 20108 | `component::drop_connect::entity::switch::bypass::name` | Treatment bypass | Förbikoppling av behandling | Förbikoppling av vattenrening | Förtydligar att behandlingen gäller vattenrening i DROP-enheten. |
| 20111 | `component::steamist::entity::sensor::steam_minutes_remain::name` | Steam minutes remain | Ånga minuter återstår | Ångtid kvar | Rättar den engelska ordföljden. |
| 20112 | `component::steamist::entity::sensor::steam_temperature::name` | Steam temperature | Ånga temperatur | Ångtemperatur | Rättar den engelska ordföljden med svensk sammansättning. |
| 20113 | `component::steamist::entity::switch::steam_active::name` | Steam active | Ånga aktiv | Ångfunktion aktiv | Rättar den engelska ordföljden och tydliggör att detta är ett statusvärde. |
| 20119 | `component::v2c::entity::switch::dynamic::name` | Dynamic intensity modulation | Dynamisk intensitetsmodulering | Dynamisk strömreglering | Återger laddarens dynamiska reglering av laddströmmen på svenska. |
| 20120 | `component::v2c::entity::switch::locked::name` | Lock EVSE | Lås EVSE | Lås laddboxen | Ersätter den oöversatta utrustningsförkortningen med en tydlig svensk etikett. |
| 20121 | `component::v2c::entity::switch::pause_dynamic::name` | Pause dynamic control modulation | Pausa dynamisk kontrollmodulering | Pausa dynamisk strömreglering | Gör åtgärden tydlig och harmoniserar med motsvarande dynamiska laddningsinställning. |
| 20122 | `component::v2c::entity::switch::timer::name` | Charge point timer | Laddpunktstimer | Timer för laddstationen | Rättar den oidiomatiska sammansättningen 'laddpunktstimer'. |
| 20126 | `component::drop_connect::entity::select::protect_mode::state::schedule` | Schedule | Schema | Schemalagt | Återger läget som ett valbart driftläge i stället för en schemaresurs. |
| 20136 | `component::systemmonitor::config::step::user::description` | Select **Submit** for initial setup. On the created config entry, select configure to add sensors for selected processes | Välj **Bekräfta** för initial installation. I den skapade konfigurationsposten trycker du på Konfigurera för att lägga till sensorer för valda processer | Välj **Skicka** för att göra den första konfigurationen. När konfigurationsposten har skapats väljer du **Konfigurera** för att lägga till sensorer för valda processer. | Rättar den engelskpåverkade nominalfrasen och gör stegen lättare att följa. |
| 20137 | `component::systemmonitor::options::step::init::data::process` | Processes to add as sensor(s) | Processer att lägga till som sensor(er) | Processer som ska läggas till som sensorer | Tar bort den ogrammatiska parentesformen 'sensor(er)'. |
| 20138 | `component::systemmonitor::options::step::init::data_description::process` | Select a running process from the list or add a custom value. Multiple selections/custom values are supported | Välj en pågående process från listan eller lägg till ett eget värde. Flera val/egna värden stöds | Välj en process som körs i listan eller lägg till ett eget värde. Du kan välja flera processer och ange flera egna värden. | Ersätter snedstrecksformen och förklarar stödet för flera val naturligt. |
| 20146 | `component::tessie::entity::binary_sensor::vehicle_state_fd_window::name` | Front driver window | Sidoruta vänster fram | Vänster sidoruta fram | Rättar ordföljden för bilens fönsterposition. |
| 20147 | `component::tessie::entity::binary_sensor::vehicle_state_fp_window::name` | Front passenger window | Sidoruta höger fram | Höger sidoruta fram | Rättar ordföljden för bilens fönsterposition. |
| 20148 | `component::tessie::entity::binary_sensor::vehicle_state_rd_window::name` | Rear driver window | Sidoruta vänster bak | Vänster sidoruta bak | Rättar ordföljden för bilens fönsterposition. |
| 20149 | `component::tessie::entity::binary_sensor::vehicle_state_rp_window::name` | Rear passenger window | Sidoruta höger bak | Höger sidoruta bak | Rättar ordföljden för bilens fönsterposition. |
| 20155 | `component::tessie::entity::cover::vehicle_state_rt::name` | Trunk | Bagage | Bagageutrymme | Använder den fullständiga svenska benämningen på bilens bakre lastutrymme. |
| 20160 | `component::select::exceptions::not_valid_option::message` | Option {option} is not valid for entity {entity_id}, valid options are: {options}. | Alternativ {option} är inte giltigt för entitet {entity_id}, giltiga alternativ är: {options}. | Alternativet {option} är inte giltigt för entiteten {entity_id}. Giltiga alternativ är: {options}. | Rättar kommatering mellan huvudsatser och lägger till bestämd form. |
| 20168 | `component::tailwind::entity::binary_sensor::operational_problem::state::off` | Operational | Operativ | I drift | Använder en naturlig svensk statusetikett. |
| 20169 | `component::tailwind::entity::binary_sensor::operational_problem::state::on` | Locked out | Utelåst | Spärrad | Återger lockout-läget; 'utelåst' beskriver fel sak. |
| 20171 | `component::tailwind::exceptions::door_disabled::message` | The door is disabled and cannot be operated. | Dörren är inaktiverad och kan inte manövreras. | Garageporten är inaktiverad och kan inte manövreras. | Förtydligar att dörren är garageporten i Tailwind-integrationen. |
| 20172 | `component::tailwind::exceptions::door_locked_out::message` | The door is locked out and cannot be operated. | Dörren är låst och kan inte manövreras. | Garageporten är spärrad och kan inte manövreras. | Återger lockout som en spärr och tydliggör vilken dörr det gäller. |
| 20183 | `component::persistent_notification::title` | Persistent Notification | Beständig avisering | Kvarstående avisering | Använder en mer naturlig svensk benämning på en avisering som ligger kvar tills den stängs. |
| 20188 | `component::trend::config::step::user::description` | The trend helper allows you to create a sensor which show the trend of a numeric state or a state attribute from another entity. | Med trend-hjälparen skapas en sensor som visar trenden för ett numeriskt tillstånd eller ett tillståndsattribut från en annan entitet. | Trendhjälparen låter dig skapa en sensor som visar utvecklingen av ett numeriskt tillstånd eller ett tillståndsattribut från en annan entitet. | Rättar den oidiomatiska sammansättningen och gör meningen naturligare. |
| 20189 | `component::trend::config::step::user::title` | Trend helper | Trend-hjälpare | Trendhjälpare | Tar bort den onödiga bindestreckssammansättningen. |
| 20193 | `component::trend::options::step::init::data::min_gradient` | Minimum rate at which the value must be changing | Minsta hastighet som värdet måste förändras | Minsta förändringstakt för värdet | Rättar den ogrammatiska konstruktionen 'hastighet som värdet måste förändras'. |
| 20195 | `component::trend::options::step::init::data::sample_duration` | Duration in seconds to store samples for | Varaktighet i sekunder att lagra datapunkter | Hur länge datapunkterna ska lagras, i sekunder | Rättar den engelska ordföljden. |
| 20196 | `component::trend::options::step::init::data_description::max_samples` | The maximum number of samples to store. If the number of samples exceeds this value, the oldest samples will be discarded. | Det maximala antalet datapunkter som ska lagras. Om antalet datapunkter överstiger detta värde kommer de äldsta datapunkterna att kasseras. | Det maximala antalet datapunkter som ska lagras. Om antalet datapunkter överskrider detta värde tas de äldsta bort. | Gör texten kortare och mer naturlig. |
| 20197 | `component::trend::options::step::init::data_description::min_gradient` | The minimum rate at which the observed value must be changing for this sensor to switch on. The gradient is measured in sensor units per second. | Den minsta hastighet med vilken det observerade värdet måste ändras för att denna sensor ska slås på. Trendlinjens lutning mäts i sensorenheter per sekund. | Den minsta förändringstakt som krävs för att sensorn ska slås på. Lutningen mäts i sensorenheter per sekund. | Rättar ordval och gör villkoret tydligare. |

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 20078 | `component::blue_current::entity::sensor::actual_v2::name` | aktuell källtext matchar | ändrad |
| 20079 | `component::blue_current::entity::sensor::actual_v3::name` | aktuell källtext matchar | ändrad |
| 20080 | `component::blue_current::entity::sensor::avg_current::name` | aktuell källtext matchar | oförändrad |
| 20081 | `component::blue_current::entity::sensor::avg_voltage::name` | aktuell källtext matchar | oförändrad |
| 20082 | `component::blue_current::entity::sensor::current_left::name` | aktuell källtext matchar | oförändrad |
| 20083 | `component::blue_current::entity::sensor::grid_actual_p1::name` | aktuell källtext matchar | ändrad |
| 20084 | `component::blue_current::entity::sensor::grid_actual_p2::name` | aktuell källtext matchar | ändrad |
| 20085 | `component::blue_current::entity::sensor::grid_actual_p3::name` | aktuell källtext matchar | ändrad |
| 20086 | `component::blue_current::entity::sensor::grid_avg_current::name` | aktuell källtext matchar | ändrad |
| 20087 | `component::blue_current::entity::sensor::grid_max_current::name` | aktuell källtext matchar | ändrad |
| 20088 | `component::blue_current::entity::sensor::max_offline::name` | aktuell källtext matchar | ändrad |
| 20089 | `component::blue_current::entity::sensor::max_usage::name` | aktuell källtext matchar | ändrad |
| 20090 | `component::blue_current::entity::sensor::offline_since::name` | aktuell källtext matchar | oförändrad |
| 20091 | `component::blue_current::entity::sensor::smartcharging_max_usage::name` | aktuell källtext matchar | ändrad |
| 20092 | `component::blue_current::entity::sensor::start_datetime::name` | aktuell källtext matchar | ändrad |
| 20093 | `component::blue_current::entity::sensor::stop_datetime::name` | aktuell källtext matchar | ändrad |
| 20094 | `component::blue_current::entity::sensor::total_cost::name` | aktuell källtext matchar | oförändrad |
| 20095 | `component::blue_current::entity::sensor::total_kw::name` | aktuell källtext matchar | oförändrad |
| 20096 | `component::blue_current::entity::sensor::vehicle_status::name` | aktuell källtext matchar | oförändrad |
| 20097 | `component::blue_current::entity::sensor::vehicle_status::state::no_power` | aktuell källtext matchar | oförändrad |
| 20098 | `component::blue_current::entity::sensor::vehicle_status::state::ready` | aktuell källtext matchar | oförändrad |
| 20099 | `component::blue_current::entity::sensor::vehicle_status::state::standby` | referensmål verifierat | oförändrad |
| 20100 | `component::blue_current::entity::sensor::vehicle_status::state::vehicle_detected` | aktuell källtext matchar | ändrad |
| 20101 | `component::blue_current::entity::sensor::vehicle_status::state::vehicle_error` | referensmål verifierat | oförändrad |
| 20102 | `component::drop_connect::entity::binary_sensor::leak::name` | aktuell källtext matchar | oförändrad |
| 20103 | `component::drop_connect::entity::binary_sensor::pending_notification::name` | aktuell källtext matchar | oförändrad |
| 20104 | `component::drop_connect::entity::binary_sensor::pump::name` | aktuell källtext matchar | oförändrad |
| 20105 | `component::drop_connect::entity::binary_sensor::reserve_in_use::name` | aktuell källtext matchar | oförändrad |
| 20106 | `component::drop_connect::entity::binary_sensor::salt::name` | aktuell källtext matchar | oförändrad |
| 20107 | `component::sonos::entity::number::sub_crossover::name` | aktuell källtext matchar | ändrad |
| 20108 | `component::drop_connect::entity::switch::bypass::name` | aktuell källtext matchar | ändrad |
| 20109 | `component::drop_connect::entity::switch::water::name` | aktuell källtext matchar | oförändrad |
| 20110 | `component::aosmith::entity::sensor::energy_usage::name` | aktuell källtext matchar | oförändrad |
| 20111 | `component::steamist::entity::sensor::steam_minutes_remain::name` | aktuell källtext matchar | ändrad |
| 20112 | `component::steamist::entity::sensor::steam_temperature::name` | aktuell källtext matchar | ändrad |
| 20113 | `component::steamist::entity::switch::steam_active::name` | aktuell källtext matchar | ändrad |
| 20114 | `component::ccm15::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20115 | `component::ccm15::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20116 | `component::ccm15::config::error::unknown` | referensmål verifierat | oförändrad |
| 20117 | `component::ccm15::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20118 | `component::ccm15::config::step::user::data::port` | referensmål verifierat | oförändrad |
| 20119 | `component::v2c::entity::switch::dynamic::name` | aktuell källtext matchar | ändrad |
| 20120 | `component::v2c::entity::switch::locked::name` | aktuell källtext matchar | ändrad |
| 20121 | `component::v2c::entity::switch::pause_dynamic::name` | aktuell källtext matchar | ändrad |
| 20122 | `component::v2c::entity::switch::timer::name` | aktuell källtext matchar | ändrad |
| 20123 | `component::drop_connect::entity::select::protect_mode::name` | aktuell källtext matchar | oförändrad |
| 20124 | `component::drop_connect::entity::select::protect_mode::state::away` | referensmål verifierat | oförändrad |
| 20125 | `component::drop_connect::entity::select::protect_mode::state::home` | referensmål verifierat | oförändrad |
| 20126 | `component::drop_connect::entity::select::protect_mode::state::schedule` | aktuell källtext matchar | ändrad |
| 20127 | `component::modbus::issues::deprecated_retries::description` | saknar källväg; tidigare rapporterad | oförändrad |
| 20128 | `component::modbus::issues::deprecated_retries::title` | saknar källväg; tidigare rapporterad | oförändrad |
| 20129 | `component::netgear_lte::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20130 | `component::netgear_lte::config::abort::cannot_connect` | referensmål verifierat | oförändrad |
| 20131 | `component::netgear_lte::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20132 | `component::netgear_lte::config::error::unknown` | referensmål verifierat | oförändrad |
| 20133 | `component::netgear_lte::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20134 | `component::netgear_lte::config::step::user::data::password` | referensmål verifierat | oförändrad |
| 20135 | `component::systemmonitor::config::abort::already_configured` | saknar källväg; tidigare rapporterad | oförändrad |
| 20136 | `component::systemmonitor::config::step::user::description` | aktuell källtext matchar | ändrad |
| 20137 | `component::systemmonitor::options::step::init::data::process` | aktuell källtext matchar | ändrad |
| 20138 | `component::systemmonitor::options::step::init::data_description::process` | aktuell källtext matchar | ändrad |
| 20139 | `component::systemmonitor::options::step::init::description` | aktuell källtext matchar | oförändrad |
| 20140 | `component::streamlabswater::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20141 | `component::streamlabswater::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20142 | `component::streamlabswater::config::error::unknown` | referensmål verifierat | oförändrad |
| 20143 | `component::streamlabswater::config::step::user::data::api_key` | referensmål verifierat | oförändrad |
| 20144 | `component::streamlabswater::services::set_away_mode::fields::location_id::description` | aktuell källtext matchar | oförändrad |
| 20145 | `component::streamlabswater::services::set_away_mode::fields::location_id::name` | aktuell källtext matchar | oförändrad |
| 20146 | `component::tessie::entity::binary_sensor::vehicle_state_fd_window::name` | aktuell källtext matchar | ändrad |
| 20147 | `component::tessie::entity::binary_sensor::vehicle_state_fp_window::name` | aktuell källtext matchar | ändrad |
| 20148 | `component::tessie::entity::binary_sensor::vehicle_state_rd_window::name` | aktuell källtext matchar | ändrad |
| 20149 | `component::tessie::entity::binary_sensor::vehicle_state_rp_window::name` | aktuell källtext matchar | ändrad |
| 20150 | `component::sleepiq::entity::select::foot_warmer_temp::state::high` | referensmål verifierat | oförändrad |
| 20151 | `component::sleepiq::entity::select::foot_warmer_temp::state::low` | referensmål verifierat | oförändrad |
| 20152 | `component::sleepiq::entity::select::foot_warmer_temp::state::medium` | referensmål verifierat | oförändrad |
| 20153 | `component::sleepiq::entity::select::foot_warmer_temp::state::off` | referensmål verifierat | oförändrad |
| 20154 | `component::tessie::entity::cover::vehicle_state_ft::name` | aktuell källtext matchar | oförändrad |
| 20155 | `component::tessie::entity::cover::vehicle_state_rt::name` | aktuell källtext matchar | ändrad |
| 20156 | `component::tessie::entity::device_tracker::location::name` | aktuell källtext matchar | oförändrad |
| 20157 | `component::tessie::entity::lock::vehicle_state_locked::name` | referensmål verifierat | oförändrad |
| 20158 | `component::tessie::entity::media_player::media::name` | referensmål verifierat | oförändrad |
| 20159 | `component::tessie::entity::update::update::name` | referensmål verifierat | oförändrad |
| 20160 | `component::select::exceptions::not_valid_option::message` | aktuell källtext matchar | ändrad |
| 20161 | `component::qbittorrent::entity::sensor::active_torrents::name` | aktuell källtext matchar | oförändrad |
| 20162 | `component::qbittorrent::entity::sensor::all_torrents::name` | aktuell källtext matchar | oförändrad |
| 20163 | `component::qbittorrent::entity::sensor::download_speed::name` | aktuell källtext matchar | oförändrad |
| 20164 | `component::qbittorrent::entity::sensor::inactive_torrents::name` | aktuell källtext matchar | oförändrad |
| 20165 | `component::qbittorrent::entity::sensor::paused_torrents::name` | aktuell källtext matchar | oförändrad |
| 20166 | `component::qbittorrent::entity::sensor::upload_speed::name` | aktuell källtext matchar | oförändrad |
| 20167 | `component::tailwind::entity::binary_sensor::operational_problem::name` | aktuell källtext matchar | oförändrad |
| 20168 | `component::tailwind::entity::binary_sensor::operational_problem::state::off` | aktuell källtext matchar | ändrad |
| 20169 | `component::tailwind::entity::binary_sensor::operational_problem::state::on` | aktuell källtext matchar | ändrad |
| 20170 | `component::tailwind::exceptions::communication_error::message` | aktuell källtext matchar | oförändrad |
| 20171 | `component::tailwind::exceptions::door_disabled::message` | aktuell källtext matchar | ändrad |
| 20172 | `component::tailwind::exceptions::door_locked_out::message` | aktuell källtext matchar | ändrad |
| 20173 | `component::rainmachine::options::step::init::data::allow_inactive_zones_to_run` | aktuell källtext matchar | oförändrad |
| 20174 | `component::lock::exceptions::add_default_code::message` | aktuell källtext matchar | oförändrad |
| 20175 | `component::easyenergy::exceptions::invalid_config_entry::message` | saknar källväg; tidigare rapporterad | oförändrad |
| 20176 | `component::easyenergy::exceptions::unloaded_config_entry::message` | saknar källväg; tidigare rapporterad | oförändrad |
| 20177 | `component::easyenergy::services::get_energy_return_prices::fields::config_entry::description` | referensmål verifierat | oförändrad |
| 20178 | `component::easyenergy::services::get_energy_return_prices::fields::config_entry::name` | referensmål verifierat | oförändrad |
| 20179 | `component::easyenergy::services::get_energy_usage_prices::fields::config_entry::description` | referensmål verifierat | oförändrad |
| 20180 | `component::easyenergy::services::get_energy_usage_prices::fields::config_entry::name` | referensmål verifierat | oförändrad |
| 20181 | `component::easyenergy::services::get_gas_prices::fields::config_entry::description` | aktuell källtext matchar | oförändrad |
| 20182 | `component::easyenergy::services::get_gas_prices::fields::config_entry::name` | aktuell källtext matchar | oförändrad |
| 20183 | `component::persistent_notification::title` | aktuell källtext matchar | ändrad |
| 20184 | `component::trend::config::step::settings::data::attribute` | aktuell källtext matchar | oförändrad |
| 20185 | `component::trend::config::step::settings::data::invert` | aktuell källtext matchar | oförändrad |
| 20186 | `component::trend::config::step::user::data::entity_id` | aktuell källtext matchar | oförändrad |
| 20187 | `component::trend::config::step::user::data::name` | referensmål verifierat | oförändrad |
| 20188 | `component::trend::config::step::user::description` | aktuell källtext matchar | ändrad |
| 20189 | `component::trend::config::step::user::title` | aktuell källtext matchar | ändrad |
| 20190 | `component::trend::options::step::init::data::attribute` | referensmål verifierat | oförändrad |
| 20191 | `component::trend::options::step::init::data::invert` | referensmål verifierat | oförändrad |
| 20192 | `component::trend::options::step::init::data::max_samples` | aktuell källtext matchar | oförändrad |
| 20193 | `component::trend::options::step::init::data::min_gradient` | aktuell källtext matchar | ändrad |
| 20194 | `component::trend::options::step::init::data::min_samples` | aktuell källtext matchar | oförändrad |
| 20195 | `component::trend::options::step::init::data::sample_duration` | aktuell källtext matchar | ändrad |
| 20196 | `component::trend::options::step::init::data_description::max_samples` | aktuell källtext matchar | ändrad |
| 20197 | `component::trend::options::step::init::data_description::min_gradient` | aktuell källtext matchar | ändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 20127 | `component::modbus::issues::deprecated_retries::description` | Please remove the `{config_key}` key from the {integration} entry in your configuration.yaml file and restart Home Assistant to fix this issue.

The maximum number of retries is now fixed to 3. |
| 20128 | `component::modbus::issues::deprecated_retries::title` | {config_key} configuration key is being removed |
| 20135 | `component::systemmonitor::config::abort::already_configured` | Service is already configured |
| 20175 | `component::easyenergy::exceptions::invalid_config_entry::message` | Invalid config entry provided. Got {config_entry} |
| 20176 | `component::easyenergy::exceptions::unloaded_config_entry::message` | Invalid config entry provided. {config_entry} is not loaded. |

Nästa granskning: position 20198. Core-omfattningen är fortsatt pågående.
