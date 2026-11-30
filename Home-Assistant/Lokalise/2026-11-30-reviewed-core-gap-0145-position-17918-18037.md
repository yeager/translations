# Home Assistant Core: radgranskning 17918–18037

Alla 120 positioner hämtades från Lokalise och granskades mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Manifestet täcker varje nyckel; rättelser sparades och återlästes via API.

## Täckning och verifiering

- 81 poster matchar källtext; 36 är referenser, alla kontrollerade mot sina ägare.
- Tre saknar källtext i aktuell snapshot: Vodafone Station uptime, IDÅsen in progress och Ecoforest unknown alarm. Alla var tidigare rapporterade.
- 31 rättelser sparades och lästes tillbaka. Platshållare 120/120, tomma 0 och pluraler 0.
- Hunspell saknade inga ord; `svlang` skrivregler och anglicismkontroll gav inga fynd.
- TMX validerar med 57 544 enheter, 56 361 med Lokalise-ID; batchen ändrade/lade till 120 enheter.

## Sparade ändringar

### `component::vodafone_station::entity::sensor::active_connection::state::internet_key`

- Engelska: Internet key
- Före: Internetnyckel
- Efter: Internetnyckelanslutning
- Kommentar: Alternativet anger att WAN-anslutningen går via internetnyckel, inte en nyckel som objekt.

### `component::vodafone_station::entity::sensor::down_stream::name`

- Engelska: WAN download rate
- Före: WAN-nedladdningshastighet
- Efter: Nedlänkshastighet via WAN
- Kommentar: Sensorvärdet är datahastighet i kB/s och benämningen blir naturligare.

### `component::vodafone_station::entity::sensor::external_ip_key::name`

- Engelska: WAN internet key address
- Före: WAN-adress för internetnyckel
- Efter: WAN-IP-adress via internetnyckel
- Kommentar: Värdet är IP-adressen för internetnyckelns WAN-anslutning.

### `component::vodafone_station::entity::sensor::fw_version::name`

- Engelska: Firmware version
- Före: Firmware-version
- Efter: Version av fast programvara
- Kommentar: Använder svenska termen fast programvara.

### `component::vodafone_station::entity::sensor::up_stream::name`

- Engelska: WAN upload rate
- Före: WAN-uppladdningshastighet
- Efter: Upplänkshastighet via WAN
- Kommentar: Sensorvärdet är datahastighet i kB/s och benämningen blir naturligare.

### `component::hue::entity::sensor::zigbee_connectivity::state::unidirectional_incoming`

- Engelska: Unidirectional incoming
- Före: Enkelriktad inkommande
- Efter: Enkelriktad inkommande kommunikation
- Kommentar: Förtydligar vad den diagnostiska Zigbee-statusen beskriver.

### `component::nextbus::config::error::invalid_agency`

- Engelska: The agency value selected is not valid
- Före: Det valda kollektivtrafiksföretaget är inte giltigt
- Efter: Det valda trafikbolaget är ogiltigt
- Kommentar: NextBus agency avser trafikbolag; kortare och idiomatisk feltext.

### `component::nextbus::config::step::agency::data::agency`

- Engelska: Metro agency
- Före: Kollektivtrafikföretag
- Efter: Trafikbolag
- Kommentar: Kort och korrekt namn för vald NextBus-operatör.

### `component::nextbus::config::step::agency::title`

- Engelska: Select metro agency
- Före: Välj kollektivtrafikföretag
- Efter: Välj trafikbolag
- Kommentar: Kort och korrekt titel för val av NextBus-operatör.

### `component::nextbus::title`

- Engelska: NextBus predictions
- Före: NextBus-prognoser
- Efter: NextBus-avgångsprognoser
- Kommentar: Förtydligar att prognoserna gäller kollektivtrafikavgångar.

### `component::shelly::entity::event::input::state_attributes::event_type::state::btn_down`

- Engelska: Button down
- Före: Knapp ned
- Efter: Knapptryckning nedåt
- Kommentar: Detta är Shelly-enhetens knapphändelse, inte ett objekt eller en riktning.

### `component::shelly::entity::event::input::state_attributes::event_type::state::btn_up`

- Engelska: Button up
- Före: Knapp upp
- Efter: Knapptryckning uppåt
- Kommentar: Detta är Shelly-enhetens knapphändelse, inte ett objekt eller en riktning.

### `component::idasen_desk::config::abort::no_devices_found`

- Engelska: No unconfigured devices found. Make sure that the desk is in Bluetooth pairing mode. Enter pairing mode by pressing the small button with the Bluetooth logo on the controller for about 3 seconds, until it starts blinking.
- Före: Inga okonfigurerade enheter hittades. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Gå till parkopplingsläge genom att trycka på den lilla knappen med Bluetooth-symbolen på styrenheten i ca 3 sekunder, tills den börjar blinka.
- Efter: Inga okonfigurerade enheter hittades. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Håll knappen med Bluetooth-symbolen på styrenheten intryckt i cirka tre sekunder tills den börjar blinka.
- Kommentar: Stramar upp instruktionen utan att ändra åtgärd eller tidsangivelse.

### `component::idasen_desk::config::error::cannot_connect`

- Engelska: Cannot connect. Make sure that the desk is in Bluetooth pairing mode. If not already, you can also use an ESPHome Bluetooth Proxy, as it provides a better connection.
- Före: Det går inte att ansluta. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Om du inte redan har gjort det kan du också använda en ESPHome Bluetooth-proxy, eftersom den ger en bättre anslutning.
- Efter: Det går inte att ansluta. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Du kan också använda en ESPHome Bluetooth-proxy för en stabilare anslutning.
- Kommentar: Gör rådet tydligare och mindre omständligt.

### `component::roborock::entity::binary_sensor::water_shortage::name`

- Engelska: Water shortage
- Före: Vattenbrist
- Efter: För lite vatten
- Kommentar: Sensorstatus anger att roboten saknar tillräckligt med vatten.

### `component::renson::entity::button::sync_time::name`

- Engelska: Sync time with device
- Före: Synkronisera tid med enhet
- Efter: Synkronisera tiden med enheten
- Kommentar: Bestämd form och naturlig svensk ordföljd.

### `component::ecoforest::entity::number::power_level::name`

- Engelska: Power level
- Före: Effekt
- Efter: Effektnivå
- Kommentar: Detta är ett justerbart heltalsvärde 1–9, inte en effektmätning.

### `component::ecoforest::entity::sensor::alarm::state::air_depression`

- Engelska: Air depression
- Före: Luftmängd
- Efter: Undertryck
- Kommentar: Sensorvärdet är tryck i pascal; översättningen ”luftmängd” avser fel storhet.

### `component::ecoforest::entity::sensor::alarm::state::cpu_overheating`

- Engelska: CPU overheating
- Före: Processor överhettar
- Efter: Processorn överhettas
- Kommentar: Rättar sammansättning och finit verbform.

### `component::ecoforest::entity::sensor::alarm::state::none`

- Engelska: None
- Före: Ingen
- Efter: Inget larm
- Kommentar: Anger uttryckligen att larm saknas.

### `component::ecoforest::entity::sensor::ntc_temperature::name`

- Engelska: NTC probe temperature
- Före: NTC-sondens temperatur
- Efter: Temperaturen på NTC-givaren
- Kommentar: Naturligare svensk term för temperature probe.

### `component::ecoforest::entity::sensor::status::state::shutting_down`

- Engelska: Shutting down
- Före: Avslutar
- Efter: Stängs av
- Kommentar: Tillståndet gäller enheten som håller på att stängas ned.

### `component::workday::issues::bad_country::fix_flow::step::country::description`

- Engelska: Select a country to use for your Workday sensor.
- Före: Välj ett land att använda för din Arbetsdag-sensor.
- Efter: Välj ett land för din arbetsdagssensor.
- Kommentar: ”Workday” är beskrivande och ska inte behandlas som egennamnet Arbetsdag.

### `component::workday::issues::bad_country::fix_flow::step::province::description`

- Engelska: Select a province in country {country} to use for your Workday sensor.
- Före: Välj en landsdel i landet {country} att använda för din Arbetsdag-sensor.
- Efter: Välj en delstat eller region i {country} för din arbetsdagssensor.
- Kommentar: Workday-sensorn och engelsk province blir tydligare på svenska.

### `component::workday::issues::bad_country::fix_flow::step::province::title`

- Engelska: Select province for {title}
- Före: Välj landsdel för {title}
- Efter: Välj delstat eller region för {title}
- Kommentar: Speglar att province kan vara delstat, territorium eller region.

### `component::workday::issues::bad_country::title`

- Engelska: Configured country for {title} does not exist
- Före: Konfigurerat land för {title} finns inte
- Efter: Det konfigurerade landet för {title} finns inte
- Kommentar: Kompletterar bestämd form och naturlig ordföljd.

### `component::workday::issues::bad_province::title`

- Engelska: Configured province in country {country} for {title} does not exist
- Före: Konfigurerad landsdel i landet {country} för {title} finns inte
- Efter: Den konfigurerade delstaten eller regionen i {country} för {title} finns inte
- Kommentar: Tydliggör det landsspecifika regionvalet och rättar meningsbyggnaden.

### `component::workday::config::error::add_holiday_range_error`

- Engelska: Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD)
- Före: Felaktigt format på datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- Efter: Felaktigt datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- Kommentar: Kortare feltext; det maskinformat som användaren ska ange bevaras.

### `component::workday::config::error::remove_holiday_range_error`

- Engelska: Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD)
- Före: Felaktigt format på datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- Efter: Felaktigt datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- Kommentar: Kortare feltext; det maskinformat som användaren ska ange bevaras.

### `component::wallbox::entity::sensor::added_range::name`

- Engelska: Added range
- Före: Tillförd räckvidd
- Efter: Ökad räckvidd
- Kommentar: Mätvärdet är kilometer som lagts till fordonets räckvidd.

### `component::wallbox::entity::sensor::current_mode::name`

- Engelska: Current mode
- Före: Aktuellt läge
- Efter: Strömläge
- Kommentar: Current mode i laddaren avser drift-/strömläge enligt Wallbox-data; kontrollera upstreamfältets exakta enum vid framtida ändringar.

## Källfrånvarande uppföljningar

- `component::vodafone_station::entity::sensor::sys_uptime::name` — befintlig svenska: Drifttid; saknar källa i aktuell snapshot och tidigare rapporterad.
- `component::idasen_desk::config::abort::already_in_progress` — befintlig svenska: Konfigurationen pågår redan. Slutför den innan du startar en ny.; saknar källa i aktuell snapshot och tidigare rapporterad.
- `component::ecoforest::entity::sensor::alarm::state::unkownn` — befintlig svenska: Okänt larm; saknar källa i aktuell snapshot och tidigare rapporterad.

## Osäkerhet

- ”Current mode” i Wallbox saknar enum-kontext i denna granskning; sparad svensk text är markerad för verifiering mot API:ts faktiska lägesvärden.
- ”Internet key” och ”Unidirectional incoming” är tolkade från integrationens anslutningsstatus och Hue Zigbee-status; om upstream dokumenterar exakta användarsynonymer bör de jämföras.

## Samtliga granskade nycklar

- 17918: `component::vodafone_station::entity::sensor::active_connection::state::fiber` — Fiber → Fiber
- 17919: `component::vodafone_station::entity::sensor::active_connection::state::internet_key` — Internet key → Internetnyckelanslutning
- 17920: `component::vodafone_station::entity::sensor::active_connection::state::unknown` — Unknown → Okänd
- 17921: `component::vodafone_station::entity::sensor::down_stream::name` — WAN download rate → Nedlänkshastighet via WAN
- 17922: `component::vodafone_station::entity::sensor::external_ip_key::name` — WAN internet key address → WAN-IP-adress via internetnyckel
- 17923: `component::vodafone_station::entity::sensor::external_ipv4::name` — WAN IPv4 address → WAN IPv4-adress
- 17924: `component::vodafone_station::entity::sensor::external_ipv6::name` — WAN IPv6 address → WAN IPv6-adress
- 17925: `component::vodafone_station::entity::sensor::fw_version::name` — Firmware version → Version av fast programvara
- 17926: `component::vodafone_station::entity::sensor::phone_num1::name` — Phone number (1) → Telefonnummer (1)
- 17927: `component::vodafone_station::entity::sensor::phone_num2::name` — Phone number (2) → Telefonnummer (2)
- 17928: `component::vodafone_station::entity::sensor::sys_cpu_usage::name` — CPU usage → Processoranvändning
- 17929: `component::vodafone_station::entity::sensor::sys_memory_usage::name` — Memory usage → Minnesanvändning
- 17930: `component::vodafone_station::entity::sensor::sys_reboot_cause::name` — Reboot cause → Orsak till omstart
- 17931: `component::vodafone_station::entity::sensor::sys_uptime::name` — Uptime → Drifttid
- 17932: `component::vodafone_station::entity::sensor::up_stream::name` — WAN upload rate → Upplänkshastighet via WAN
- 17933: `component::hue::entity::sensor::zigbee_connectivity::state::connected` — Connected → Ansluten
- 17934: `component::hue::entity::sensor::zigbee_connectivity::state::connectivity_issue` — Connectivity issue → Anslutningsproblem
- 17935: `component::hue::entity::sensor::zigbee_connectivity::state::disconnected` — Disconnected → Frånkopplad
- 17936: `component::hue::entity::sensor::zigbee_connectivity::state::unidirectional_incoming` — Unidirectional incoming → Enkelriktad inkommande kommunikation
- 17937: `component::nextbus::config::abort::already_configured` — Service is already configured → Tjänsten är redan konfigurerad
- 17938: `component::nextbus::config::error::invalid_agency` — The agency value selected is not valid → Det valda trafikbolaget är ogiltigt
- 17939: `component::nextbus::config::error::invalid_route` — The route value selected is not valid → Den valda rutten är inte giltig
- 17940: `component::nextbus::config::error::invalid_stop` — The stop value selected is not valid → Den valda hållplatsen är inte giltig
- 17941: `component::nextbus::config::step::agency::data::agency` — Metro agency → Trafikbolag
- 17942: `component::nextbus::config::step::agency::title` — Select metro agency → Välj trafikbolag
- 17943: `component::nextbus::config::step::route::data::route` — Route → Rutt
- 17944: `component::nextbus::config::step::route::title` — Select route → Välj rutt
- 17945: `component::nextbus::config::step::stop::data::stop` — Stop → Hållplats
- 17946: `component::nextbus::config::step::stop::title` — Select stop → Välj hållplats
- 17947: `component::nextbus::title` — NextBus predictions → NextBus-avgångsprognoser
- 17948: `component::shelly::entity::event::input::state_attributes::event_type::state::btn_down` — Button down → Knapptryckning nedåt
- 17949: `component::shelly::entity::event::input::state_attributes::event_type::state::btn_up` — Button up → Knapptryckning uppåt
- 17950: `component::shelly::entity::event::input::state_attributes::event_type::state::double_push` — Double push → Dubbeltryck
- 17951: `component::shelly::entity::event::input::state_attributes::event_type::state::long_push` — Long push → Långt tryck
- 17952: `component::shelly::entity::event::input::state_attributes::event_type::state::single_push` — Single push → Enkeltryck
- 17953: `component::shelly::entity::event::input::state_attributes::event_type::state::triple_push` — Triple push → Trippeltryck
- 17954: `component::idasen_desk::config::abort::already_configured` — Device is already configured → Enheten är redan konfigurerad
- 17955: `component::idasen_desk::config::abort::already_in_progress` — This is already being configured. Finish the existing configuration before starting again. → Konfigurationen pågår redan. Slutför den innan du startar en ny.
- 17956: `component::idasen_desk::config::abort::no_devices_found` — No unconfigured devices found. Make sure that the desk is in Bluetooth pairing mode. Enter pairing mode by pressing the small button with the Bluetooth logo on the controller for about 3 seconds, until it starts blinking. → Inga okonfigurerade enheter hittades. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Håll knappen med Bluetooth-symbolen på styrenheten intryckt i cirka tre sekunder tills den börjar blinka.
- 17957: `component::idasen_desk::config::abort::not_supported` — Device not supported → Enheten stöds inte
- 17958: `component::idasen_desk::config::error::cannot_connect` — Cannot connect. Make sure that the desk is in Bluetooth pairing mode. If not already, you can also use an ESPHome Bluetooth Proxy, as it provides a better connection. → Det går inte att ansluta. Kontrollera att skrivbordet är i Bluetooth-parkopplingsläge. Du kan också använda en ESPHome Bluetooth-proxy för en stabilare anslutning.
- 17959: `component::idasen_desk::config::error::unknown` — Unexpected error → Oväntat fel
- 17960: `component::idasen_desk::config::flow_title` — {name} → {name}
- 17961: `component::idasen_desk::config::step::user::data::address` — Device → Enhet
- 17962: `component::ecoforest::config::abort::already_configured` — Device is already configured → Enheten är redan konfigurerad
- 17963: `component::ecoforest::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 17964: `component::ecoforest::config::error::invalid_auth` — Invalid authentication → Ogiltig autentisering
- 17965: `component::ecoforest::config::error::unknown` — Unexpected error → Oväntat fel
- 17966: `component::ecoforest::config::step::user::data::host` — Host → Värd
- 17967: `component::ecoforest::config::step::user::data::password` — Password → Lösenord
- 17968: `component::ecoforest::config::step::user::data::username` — Username → Användarnamn
- 17969: `component::roborock::entity::binary_sensor::water_shortage::name` — Water shortage → För lite vatten
- 17970: `component::roborock::entity::sensor::last_clean_end::name` — Last clean end → Sluttid för senaste städningen
- 17971: `component::roborock::entity::sensor::last_clean_start::name` — Last clean begin → Starttid för senaste städningen
- 17972: `component::renson::entity::button::sync_time::name` — Sync time with device → Synkronisera tiden med enheten
- 17973: `component::ecoforest::entity::number::power_level::name` — Power level → Effektnivå
- 17974: `component::ecoforest::entity::sensor::alarm::name` — Alarm → Larm
- 17975: `component::ecoforest::entity::sensor::alarm::state::air_depression` — Air depression → Undertryck
- 17976: `component::ecoforest::entity::sensor::alarm::state::cpu_overheating` — CPU overheating → Processorn överhettas
- 17977: `component::ecoforest::entity::sensor::alarm::state::none` — None → Inget larm
- 17978: `component::ecoforest::entity::sensor::alarm::state::pellets` — Pellets → Pellets
- 17979: `component::ecoforest::entity::sensor::alarm::state::unkownn` — Unknown alarm → Okänt larm
- 17980: `component::ecoforest::entity::sensor::cpu_temperature::name` — CPU temperature → Processortemperatur
- 17981: `component::ecoforest::entity::sensor::gas_temperature::name` — Gas temperature → Gastemperatur
- 17982: `component::ecoforest::entity::sensor::ntc_temperature::name` — NTC probe temperature → Temperaturen på NTC-givaren
- 17983: `component::ecoforest::entity::sensor::status::name` — Status → Status
- 17984: `component::ecoforest::entity::sensor::status::state::alarm` — Alarm → Larm
- 17985: `component::ecoforest::entity::sensor::status::state::off` — Off → Av
- 17986: `component::ecoforest::entity::sensor::status::state::on` — On → På
- 17987: `component::ecoforest::entity::sensor::status::state::pre_heating` — Pre-heating → Förvärmning
- 17988: `component::ecoforest::entity::sensor::status::state::shutting_down` — Shutting down → Stängs av
- 17989: `component::ecoforest::entity::sensor::status::state::stand_by` — Standby → Viloläge
- 17990: `component::ecoforest::entity::sensor::status::state::starting` — Starting → Startar
- 17991: `component::shelly::entity::event::input::state_attributes::event_type::state::double` — Double push → Dubbeltryck
- 17992: `component::shelly::entity::event::input::state_attributes::event_type::state::long` — Long push → Långt tryck
- 17993: `component::shelly::entity::event::input::state_attributes::event_type::state::long_single` — Long push and then short push → Långt tryck och sedan kort tryck
- 17994: `component::shelly::entity::event::input::state_attributes::event_type::state::single` — Single push → Enkeltryck
- 17995: `component::shelly::entity::event::input::state_attributes::event_type::state::single_long` — Short push and then long push → Kort tryck och sedan långt tryck
- 17996: `component::shelly::entity::event::input::state_attributes::event_type::state::triple` — Triple push → Trippeltryck
- 17997: `component::sensibo::entity::climate::climate_device::state_attributes::fan_mode::state::strong` — Strong → Stark
- 17998: `component::sensibo::entity::sensor::climate_react_high::state_attributes::fanlevel::state::strong` — Strong → Stark
- 17999: `component::sensibo::entity::sensor::climate_react_low::state_attributes::fanlevel::state::strong` — Strong → Stark
- 18000: `component::hydrawise::config::abort::already_configured` — Service is already configured → Tjänsten är redan konfigurerad
- 18001: `component::hydrawise::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 18002: `component::hydrawise::config::error::timeout_connect` — Timeout while establishing a connection → Tidsgränsen överskreds när anslutningen upprättades.
- 18003: `component::hydrawise::config::error::unknown` — Unexpected error → Oväntat fel
- 18004: `component::private_ble_device::entity::sensor::estimated_broadcast_interval::name` — Estimated broadcast interval → Beräknat sändningsintervall
- 18005: `component::workday::issues::bad_country::fix_flow::step::country::data::country` — Country → Land
- 18006: `component::workday::issues::bad_country::fix_flow::step::country::description` — Select a country to use for your Workday sensor. → Välj ett land för din arbetsdagssensor.
- 18007: `component::workday::issues::bad_country::fix_flow::step::country::title` — Select country for {title} → Välj land för {title}
- 18008: `component::workday::issues::bad_country::fix_flow::step::province::data::province` — Subdivision of country → Administrativ region
- 18009: `component::workday::issues::bad_country::fix_flow::step::province::data_description::province` — State, territory, province or region of country → Delstat, territorium, provins eller region i landet.
- 18010: `component::workday::issues::bad_country::fix_flow::step::province::description` — Select a province in country {country} to use for your Workday sensor. → Välj en delstat eller region i {country} för din arbetsdagssensor.
- 18011: `component::workday::issues::bad_country::fix_flow::step::province::title` — Select province for {title} → Välj delstat eller region för {title}
- 18012: `component::workday::issues::bad_country::title` — Configured country for {title} does not exist → Det konfigurerade landet för {title} finns inte
- 18013: `component::workday::issues::bad_province::fix_flow::step::province::data::province` — Subdivision of country → Administrativ region
- 18014: `component::workday::issues::bad_province::fix_flow::step::province::data_description::province` — State, territory, province or region of country → Delstat, territorium, provins eller region i landet.
- 18015: `component::workday::issues::bad_province::fix_flow::step::province::description` — Select a province in country {country} to use for your Workday sensor. → Välj en landsdel i landet {country} att använda för din Arbetsdag-sensor.
- 18016: `component::workday::issues::bad_province::fix_flow::step::province::title` — Select province for {title} → Välj landsdel för {title}
- 18017: `component::workday::issues::bad_province::title` — Configured province in country {country} for {title} does not exist → Den konfigurerade delstaten eller regionen i {country} för {title} finns inte
- 18018: `component::duotecno::entity::climate::duotecno::state_attributes::preset_mode::state::half_moon` — Half moon → Halvmåne
- 18019: `component::duotecno::entity::climate::duotecno::state_attributes::preset_mode::state::half_sun` — Half sun → Halv sol
- 18020: `component::duotecno::entity::climate::duotecno::state_attributes::preset_mode::state::moon` — Moon → Måne
- 18021: `component::duotecno::entity::climate::duotecno::state_attributes::preset_mode::state::sun` — Sun → Sol
- 18022: `component::homekit_controller::entity::select::temperature_display_units::state::celsius` — Celsius → Celsius
- 18023: `component::homekit_controller::entity::select::temperature_display_units::state::fahrenheit` — Fahrenheit → Fahrenheit
- 18024: `component::minecraft_server::config::step::user::data::address` — Server address → Serveradress
- 18025: `component::workday::config::error::add_holiday_range_error` — Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD) → Felaktigt datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- 18026: `component::workday::config::error::remove_holiday_range_error` — Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD) → Felaktigt datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- 18027: `component::workday::options::error::add_holiday_range_error` — Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD) → Felaktigt format på datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- 18028: `component::workday::options::error::remove_holiday_range_error` — Incorrect format on date range (YYYY-MM-DD,YYYY-MM-DD) → Felaktigt format på datumintervall (ÅÅÅÅ-MM-DD,ÅÅÅÅ-MM-DD)
- 18029: `component::wallbox::entity::lock::lock::name` — Lock → Lås
- 18030: `component::wallbox::entity::number::maximum_charging_current::name` — Maximum charging current → Maximal laddningsström
- 18031: `component::wallbox::entity::sensor::added_discharged_energy::name` — Discharged energy → Urladdad energi
- 18032: `component::wallbox::entity::sensor::added_energy::name` — Added energy → Tillförd energi
- 18033: `component::wallbox::entity::sensor::added_range::name` — Added range → Ökad räckvidd
- 18034: `component::wallbox::entity::sensor::charging_power::name` — Charging power → Laddningseffekt
- 18035: `component::wallbox::entity::sensor::charging_speed::name` — Charging speed → Laddningshastighet
- 18036: `component::wallbox::entity::sensor::cost::name` — Cost → Kostnad
- 18037: `component::wallbox::entity::sensor::current_mode::name` — Current mode → Strömläge
