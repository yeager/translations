# Home Assistant Core – radgranskning position 20438–20557

Batch 166: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 80 aktuella källmatchningar och 23 referensanvändningar granskades; alla 23 referenskanter matchar sina mål.
- 17 nycklar saknar direkt aktuell Core-källväg; alla 17 fanns redan i tidigare rapporter och dokumenteras för uppföljning.
- 27 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; Lutron-, YoLink-, Life360-, Roborock-, SpeakerHub- och containertermer lades till.
- TMX uppdateras med alla 103 aktuella käll- och referensposter; svenska mål skrivs över med de verifierade Lokalise-värdena.

- `is_reviewed`-flaggan är inte satt via API; behörighetsfelet HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 20439 | `component::glances::entity::sensor::swap_free::name` | Swap free | Swap ledigt | Ledigt växlingsutrymme | Översätter swap som virtuellt växlingsutrymme i systemövervakning. |
| 20440 | `component::glances::entity::sensor::swap_usage::name` | Swap usage | Virtuell minnesanvändning | Användning av växlingsutrymme | Särskiljer växlingsutrymmet från fysiskt minne. |
| 20441 | `component::glances::entity::sensor::swap_use::name` | Swap use | Swap används | Använt växlingsutrymme | Översätter swap som virtuellt växlingsutrymme i systemövervakning. |
| 20442 | `component::glances::entity::sensor::temperature::name` | {sensor_label} temperature | {sensor_label} temperatur | Temperatur för {sensor_label} | Gör etiketten naturlig och bevarar platshållaren. |
| 20469 | `component::lamarzocco::entity::switch::steam_boiler::name` | Steam boiler | Ångkokare | Ångpanna | Använder etablerad benämning för espressomaskinens steam boiler. |
| 20472 | `component::lamarzocco::config::step::reauth_confirm::description` | Re-authentication required. Please enter your password again. | Ny autentisering krävs. Ange ditt lösenord igen. | Autentisering krävs igen. Ange ditt lösenord på nytt. | Gör instruktionen idiomatisk. |
| 20477 | `component::roborock::exceptions::home_data_fail::message` | Failed to get Roborock home data | Det gick inte att få Roborocks hemdata | Det gick inte att hämta Roborock-data för hemmet. | Översätter home data begripligt i integrationens sammanhang. |
| 20479 | `component::roborock::exceptions::map_failure::message` | Something went wrong creating the map | Något gick fel när kartan skapades | Ett fel uppstod när kartan skapades. | Gör felmeddelandet naturligt och direkt. |
| 20480 | `component::roborock::exceptions::no_coordinators::message` | No devices were able to successfully setup | Inga enheter kunde konfigureras | Det gick inte att konfigurera någon enhet. | Rättar den ofullständiga meningen. |
| 20483 | `component::systemmonitor::entity::sensor::disk_use_percent::name` | Disk usage {mount_point} | Diskanvändning {mount_point} | Diskutrymmesanvändning {mount_point} | Gör sensorens procentuella mätvärde begripligt och bevarar platshållaren. |
| 20493 | `component::systemmonitor::entity::sensor::network_in::name` | Network in {interface} | Nätverk in {interface} | Inkommande nätverkstrafik {interface} | Översätter in som inkommande trafik och bevarar nätverksgränssnittet. |
| 20494 | `component::systemmonitor::entity::sensor::network_out::name` | Network out {interface} | Nätverk ut {interface} | Utgående nätverkstrafik {interface} | Översätter out som utgående trafik och bevarar nätverksgränssnittet. |
| 20495 | `component::systemmonitor::entity::sensor::packets_in::name` | Packets in {interface} | Paket in {interface} | Inkommande paket {interface} | Gör riktningen tydlig och bevarar nätverksgränssnittet. |
| 20496 | `component::systemmonitor::entity::sensor::packets_out::name` | Packets out {interface} | Paket ut {interface} | Utgående paket {interface} | Gör riktningen tydlig och bevarar nätverksgränssnittet. |
| 20503 | `component::systemmonitor::entity::sensor::throughput_network_in::name` | Network throughput in {interface} | Nätverksgenomströmning in {interface} | Inkommande nätverksgenomströmning {interface} | Rättar in och bevarar mätningens riktning och gränssnitt. |
| 20504 | `component::systemmonitor::entity::sensor::throughput_network_out::name` | Network throughput out {interface} | Nätverksgenomströmning ut {interface} | Utgående nätverksgenomströmning {interface} | Rättar ut och bevarar mätningens riktning och gränssnitt. |
| 20505 | `component::tessie::entity::sensor::drive_state_active_route_energy_at_arrival::name` | State of charge at arrival | Laddningsstatus vid ankomst | Laddningsnivå vid ankomst | Återger state of charge som batteriets laddningsnivå. |
| 20521 | `component::technove::entity::sensor::energy_total::name` | Total energy usage | Total energianvändning | Total energiförbrukning | Använder den idiomatiska svenska sammansättningen. |
| 20522 | `component::technove::entity::sensor::max_station_current::name` | Max station current | Max stationsström | Maximal ström för laddstationen | Rättar den svårtolkta sammansättningen stationsström. |
| 20525 | `component::technove::entity::sensor::status::state::plugged_charging` | Plugged, charging | Ansluten, laddar | Ansluten och laddar | Gör statusfrasen naturlig. |
| 20526 | `component::technove::entity::sensor::status::state::plugged_waiting` | Plugged, waiting | Ansluten, väntar | Ansluten och väntar | Gör statusfrasen naturlig. |
| 20530 | `component::lamarzocco::entity::binary_sensor::brew_active::name` | Brewing active | Bryggning aktiv | Aktiv bryggning | Använder naturlig ordföljd för binär sensor. |
| 20531 | `component::lamarzocco::entity::binary_sensor::water_tank::name` | Water tank empty | Vattentanken tom | Vattentanken är tom | Gör tillståndsetiketten fullständig. |
| 20533 | `component::trafikverket_camera::config::step::multiple_cameras::description` | Result came back with multiple cameras | Resultatet kom tillbaka med flera kameror | Flera kameror hittades i resultatet. | Rättar den engelskpåverkade formuleringen. |
| 20548 | `component::ibeacon::options::error::invalid_uuid_format` | UUIDs should contain 32 hex characters grouped as XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX | UUID:er ska innehålla 32 hexadecimala tecken grupperade enligt XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX | UUID:er ska bestå av 32 hexadecimala tecken, grupperade enligt formatet XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX. | Gör formatinstruktionen idiomatisk och behåller det exakta UUID-mönstret. |
| 20550 | `component::ibeacon::options::step::init::data::new_uuid` | Enter a new allowed UUID | Ange ett nytt tillåtet UUID | Ange ett nytt UUID som ska tillåtas. | Gör instruktionen mer direkt. |
| 20534 | `component::lamarzocco::entity::select::prebrew_infusion_select::name` | Prebrew/-infusion mode | Förbryggnings-/förinfusionsläge | Läge för förbryggning/förinfusion | Gör etiketten lättare att läsa än den staplade snedstrecksformen. |

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 20438 | `component::glances::entity::sensor::raid_used::name` | aktuell källtext matchar | oförändrad |
| 20439 | `component::glances::entity::sensor::swap_free::name` | aktuell källtext matchar | ändrad |
| 20440 | `component::glances::entity::sensor::swap_usage::name` | aktuell källtext matchar | ändrad |
| 20441 | `component::glances::entity::sensor::swap_use::name` | aktuell källtext matchar | ändrad |
| 20442 | `component::glances::entity::sensor::temperature::name` | aktuell källtext matchar | ändrad |
| 20443 | `component::epion::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20444 | `component::epion::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20445 | `component::epion::config::error::invalid_auth` | referensmål verifierat | oförändrad |
| 20446 | `component::epion::config::step::user::data::api_key` | referensmål verifierat | oförändrad |
| 20447 | `component::ecovacs::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20448 | `component::ecovacs::config::error::invalid_auth` | referensmål verifierat | oförändrad |
| 20449 | `component::ecovacs::config::error::unknown` | referensmål verifierat | oförändrad |
| 20450 | `component::plugwise::entity::select::gateway_mode::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20451 | `component::plugwise::entity::select::gateway_mode::state::away` | saknar källväg; tidigare rapporterad | oförändrad |
| 20452 | `component::plugwise::entity::select::gateway_mode::state::full` | saknar källväg; tidigare rapporterad | oförändrad |
| 20453 | `component::plugwise::entity::select::gateway_mode::state::vacation` | saknar källväg; tidigare rapporterad | oförändrad |
| 20454 | `component::lamarzocco::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20455 | `component::lamarzocco::config::abort::reauth_successful` | saknar källväg; tidigare rapporterad | oförändrad |
| 20456 | `component::lamarzocco::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20457 | `component::lamarzocco::config::error::invalid_auth` | referensmål verifierat | oförändrad |
| 20458 | `component::lamarzocco::config::error::machine_not_found` | aktuell källtext matchar | oförändrad |
| 20459 | `component::lamarzocco::config::error::no_machines` | aktuell källtext matchar | oförändrad |
| 20460 | `component::lamarzocco::config::step::machine_selection::data::host` | saknar källväg; tidigare rapporterad | oförändrad |
| 20461 | `component::lamarzocco::config::step::machine_selection::data::machine` | aktuell källtext matchar | oförändrad |
| 20462 | `component::lamarzocco::config::step::machine_selection::data_description::host` | saknar källväg; tidigare rapporterad | oförändrad |
| 20463 | `component::lamarzocco::config::step::machine_selection::description` | aktuell källtext matchar | oförändrad |
| 20464 | `component::lamarzocco::config::step::user::data::password` | referensmål verifierat | oförändrad |
| 20465 | `component::lamarzocco::config::step::user::data::username` | referensmål verifierat | oförändrad |
| 20466 | `component::lamarzocco::config::step::user::data_description::password` | aktuell källtext matchar | oförändrad |
| 20467 | `component::lamarzocco::config::step::user::data_description::username` | aktuell källtext matchar | oförändrad |
| 20468 | `component::lamarzocco::entity::switch::auto_on_off::name` | aktuell källtext matchar | oförändrad |
| 20469 | `component::lamarzocco::entity::switch::steam_boiler::name` | aktuell källtext matchar | ändrad |
| 20470 | `component::lamarzocco::config::step::reauth_confirm::data::password` | referensmål verifierat | oförändrad |
| 20471 | `component::lamarzocco::config::step::reauth_confirm::data_description::password` | referensmål verifierat | oförändrad |
| 20472 | `component::lamarzocco::config::step::reauth_confirm::description` | aktuell källtext matchar | ändrad |
| 20473 | `component::govee_light_local::config::abort::no_devices_found` | saknar källväg; tidigare rapporterad | oförändrad |
| 20474 | `component::govee_light_local::config::abort::single_instance_allowed` | saknar källväg; tidigare rapporterad | oförändrad |
| 20475 | `component::govee_light_local::config::step::confirm::description` | referensmål verifierat | oförändrad |
| 20476 | `component::roborock::exceptions::command_failed::message` | aktuell källtext matchar | oförändrad |
| 20477 | `component::roborock::exceptions::home_data_fail::message` | aktuell källtext matchar | ändrad |
| 20478 | `component::roborock::exceptions::invalid_credentials::message` | aktuell källtext matchar | oförändrad |
| 20479 | `component::roborock::exceptions::map_failure::message` | aktuell källtext matchar | ändrad |
| 20480 | `component::roborock::exceptions::no_coordinators::message` | aktuell källtext matchar | ändrad |
| 20481 | `component::systemmonitor::entity::sensor::disk_free::name` | aktuell källtext matchar | oförändrad |
| 20482 | `component::systemmonitor::entity::sensor::disk_use::name` | aktuell källtext matchar | oförändrad |
| 20483 | `component::systemmonitor::entity::sensor::disk_use_percent::name` | aktuell källtext matchar | ändrad |
| 20484 | `component::systemmonitor::entity::sensor::ipv4_address::name` | aktuell källtext matchar | oförändrad |
| 20485 | `component::systemmonitor::entity::sensor::ipv6_address::name` | aktuell källtext matchar | oförändrad |
| 20486 | `component::systemmonitor::entity::sensor::last_boot::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20487 | `component::systemmonitor::entity::sensor::load_15m::name` | aktuell källtext matchar | oförändrad |
| 20488 | `component::systemmonitor::entity::sensor::load_1m::name` | aktuell källtext matchar | oförändrad |
| 20489 | `component::systemmonitor::entity::sensor::load_5m::name` | aktuell källtext matchar | oförändrad |
| 20490 | `component::systemmonitor::entity::sensor::memory_free::name` | aktuell källtext matchar | oförändrad |
| 20491 | `component::systemmonitor::entity::sensor::memory_use::name` | aktuell källtext matchar | oförändrad |
| 20492 | `component::systemmonitor::entity::sensor::memory_use_percent::name` | aktuell källtext matchar | oförändrad |
| 20493 | `component::systemmonitor::entity::sensor::network_in::name` | aktuell källtext matchar | ändrad |
| 20494 | `component::systemmonitor::entity::sensor::network_out::name` | aktuell källtext matchar | ändrad |
| 20495 | `component::systemmonitor::entity::sensor::packets_in::name` | aktuell källtext matchar | ändrad |
| 20496 | `component::systemmonitor::entity::sensor::packets_out::name` | aktuell källtext matchar | ändrad |
| 20497 | `component::systemmonitor::entity::sensor::process::name` | aktuell källtext matchar | oförändrad |
| 20498 | `component::systemmonitor::entity::sensor::processor_temperature::name` | aktuell källtext matchar | oförändrad |
| 20499 | `component::systemmonitor::entity::sensor::processor_use::name` | aktuell källtext matchar | oförändrad |
| 20500 | `component::systemmonitor::entity::sensor::swap_free::name` | aktuell källtext matchar | oförändrad |
| 20501 | `component::systemmonitor::entity::sensor::swap_use::name` | aktuell källtext matchar | oförändrad |
| 20502 | `component::systemmonitor::entity::sensor::swap_use_percent::name` | aktuell källtext matchar | oförändrad |
| 20503 | `component::systemmonitor::entity::sensor::throughput_network_in::name` | aktuell källtext matchar | ändrad |
| 20504 | `component::systemmonitor::entity::sensor::throughput_network_out::name` | aktuell källtext matchar | ändrad |
| 20505 | `component::tessie::entity::sensor::drive_state_active_route_energy_at_arrival::name` | aktuell källtext matchar | ändrad |
| 20506 | `component::tessie::entity::sensor::drive_state_active_route_miles_to_arrival::name` | aktuell källtext matchar | oförändrad |
| 20507 | `component::tessie::entity::sensor::drive_state_active_route_traffic_minutes_delay::name` | aktuell källtext matchar | oförändrad |
| 20508 | `component::lamarzocco::entity::sensor::current_temp_coffee::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20509 | `component::lamarzocco::entity::sensor::current_temp_steam::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20510 | `component::lamarzocco::entity::sensor::drink_stats_coffee::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20511 | `component::lamarzocco::entity::sensor::drink_stats_flushing::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20512 | `component::lamarzocco::entity::sensor::shot_timer::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20513 | `component::technove::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20514 | `component::technove::config::abort::cannot_connect` | referensmål verifierat | oförändrad |
| 20515 | `component::technove::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20516 | `component::technove::config::flow_title` | aktuell källtext matchar | oförändrad |
| 20517 | `component::technove::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20518 | `component::technove::config::step::user::data_description::host` | aktuell källtext matchar | oförändrad |
| 20519 | `component::technove::config::step::user::description` | aktuell källtext matchar | oförändrad |
| 20520 | `component::technove::entity::sensor::energy_session::name` | aktuell källtext matchar | oförändrad |
| 20521 | `component::technove::entity::sensor::energy_total::name` | aktuell källtext matchar | ändrad |
| 20522 | `component::technove::entity::sensor::max_station_current::name` | aktuell källtext matchar | ändrad |
| 20523 | `component::technove::entity::sensor::ssid::name` | aktuell källtext matchar | oförändrad |
| 20524 | `component::technove::entity::sensor::status::name` | aktuell källtext matchar | oförändrad |
| 20525 | `component::technove::entity::sensor::status::state::plugged_charging` | aktuell källtext matchar | ändrad |
| 20526 | `component::technove::entity::sensor::status::state::plugged_waiting` | aktuell källtext matchar | ändrad |
| 20527 | `component::technove::entity::sensor::status::state::unplugged` | aktuell källtext matchar | oförändrad |
| 20528 | `component::technove::entity::sensor::voltage_in::name` | aktuell källtext matchar | oförändrad |
| 20529 | `component::technove::entity::sensor::voltage_out::name` | aktuell källtext matchar | oförändrad |
| 20530 | `component::lamarzocco::entity::binary_sensor::brew_active::name` | aktuell källtext matchar | ändrad |
| 20531 | `component::lamarzocco::entity::binary_sensor::water_tank::name` | aktuell källtext matchar | ändrad |
| 20532 | `component::trafikverket_camera::config::step::multiple_cameras::data::id` | aktuell källtext matchar | oförändrad |
| 20533 | `component::trafikverket_camera::config::step::multiple_cameras::description` | aktuell källtext matchar | ändrad |
| 20534 | `component::lamarzocco::entity::select::prebrew_infusion_select::name` | aktuell källtext matchar | ändrad |
| 20535 | `component::lamarzocco::entity::select::prebrew_infusion_select::state::disabled` | referensmål verifierat | oförändrad |
| 20536 | `component::lamarzocco::entity::select::prebrew_infusion_select::state::prebrew` | aktuell källtext matchar | oförändrad |
| 20537 | `component::lamarzocco::entity::select::prebrew_infusion_select::state::preinfusion` | aktuell källtext matchar | oförändrad |
| 20538 | `component::lamarzocco::entity::select::steam_temp_select::name` | aktuell källtext matchar | oförändrad |
| 20539 | `component::lamarzocco::entity::select::steam_temp_select::state::1` | aktuell källtext matchar | oförändrad |
| 20540 | `component::lamarzocco::entity::select::steam_temp_select::state::2` | aktuell källtext matchar | oförändrad |
| 20541 | `component::lamarzocco::entity::select::steam_temp_select::state::3` | aktuell källtext matchar | oförändrad |
| 20542 | `component::lamarzocco::entity::number::coffee_temp::name` | aktuell källtext matchar | oförändrad |
| 20543 | `component::lamarzocco::entity::number::steam_temp::name` | aktuell källtext matchar | oförändrad |
| 20544 | `component::lamarzocco::entity::number::tea_water_duration::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20545 | `component::lamarzocco::entity::update::gateway_firmware::name` | aktuell källtext matchar | oförändrad |
| 20546 | `component::lamarzocco::entity::update::machine_firmware::name` | aktuell källtext matchar | oförändrad |
| 20547 | `component::lamarzocco::entity::button::start_backflush::name` | aktuell källtext matchar | oförändrad |
| 20548 | `component::ibeacon::options::error::invalid_uuid_format` | aktuell källtext matchar | ändrad |
| 20549 | `component::ibeacon::options::step::init::data::allow_nameless_uuids` | aktuell källtext matchar | oförändrad |
| 20550 | `component::ibeacon::options::step::init::data::new_uuid` | aktuell källtext matchar | ändrad |
| 20551 | `component::google_travel_time::config::error::timeout_connect` | referensmål verifierat | oförändrad |
| 20552 | `component::motionmount::entity::binary_sensor::motionmount_is_moving::name` | saknar källväg; tidigare rapporterad | oförändrad |
| 20553 | `component::ecovacs::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20554 | `component::ecovacs::entity::vacuum::vacuum::state_attributes::fan_speed::state::max` | aktuell källtext matchar | oförändrad |
| 20555 | `component::ecovacs::entity::vacuum::vacuum::state_attributes::fan_speed::state::max_plus` | aktuell källtext matchar | oförändrad |
| 20556 | `component::ecovacs::entity::vacuum::vacuum::state_attributes::fan_speed::state::normal` | referensmål verifierat | oförändrad |
| 20557 | `component::ecovacs::entity::vacuum::vacuum::state_attributes::fan_speed::state::quiet` | aktuell källtext matchar | oförändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 20450 | `component::plugwise::entity::select::gateway_mode::name` | Gateway mode |
| 20451 | `component::plugwise::entity::select::gateway_mode::state::away` | Pause |
| 20452 | `component::plugwise::entity::select::gateway_mode::state::full` | Normal |
| 20453 | `component::plugwise::entity::select::gateway_mode::state::vacation` | Vacation |
| 20455 | `component::lamarzocco::config::abort::reauth_successful` | Re-authentication was successful |
| 20460 | `component::lamarzocco::config::step::machine_selection::data::host` | IP address |
| 20462 | `component::lamarzocco::config::step::machine_selection::data_description::host` | Local IP address of the machine |
| 20473 | `component::govee_light_local::config::abort::no_devices_found` | No devices found on the network |
| 20474 | `component::govee_light_local::config::abort::single_instance_allowed` | Already configured. Only a single configuration is possible. |
| 20486 | `component::systemmonitor::entity::sensor::last_boot::name` | Last boot |
| 20508 | `component::lamarzocco::entity::sensor::current_temp_coffee::name` | Current coffee temperature |
| 20509 | `component::lamarzocco::entity::sensor::current_temp_steam::name` | Current steam temperature |
| 20510 | `component::lamarzocco::entity::sensor::drink_stats_coffee::name` | Total coffees made |
| 20511 | `component::lamarzocco::entity::sensor::drink_stats_flushing::name` | Total flushes made |
| 20512 | `component::lamarzocco::entity::sensor::shot_timer::name` | Shot timer |
| 20544 | `component::lamarzocco::entity::number::tea_water_duration::name` | Tea water duration |
| 20552 | `component::motionmount::entity::binary_sensor::motionmount_is_moving::name` | Moving |

Nästa granskning: position 20558. Core-omfattningen är fortsatt pågående.
