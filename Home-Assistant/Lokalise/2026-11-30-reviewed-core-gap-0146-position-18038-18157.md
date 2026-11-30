# Home Assistant Core: radgranskning 18038–18157

Alla 120 Lokalise-positioner granskades mot källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Manifestet omfattar varje position, inklusive historiska poster utan aktiv källtext. Ändringar har sparats och verifierats genom API-återläsning.

## Täckning och verifiering

- 74 poster matchar aktuell källtext, 22 är referenser och samtliga 22 referenser matchar sina 19 ägare.
- 24 nycklar saknar källväg i aktuell Core-snapshot; samtliga har tidigare rapporterats.
- 15 ändringar sparades och lästes tillbaka. Platshållare 120/120, tomma mål 0 och pluralnycklar 0.
- Hunspell standard och utökad: inga okända ord i ändringarna. `svlang` skrivregler och anglicismkontroll: inga fynd.
- TMX validerar med 57 658 enheter (56 475 Lokalise-ID); 120 enheter uppdaterade/lades till.

## Sparade ändringar

### `component::wallbox::entity::sensor::state_of_charge::name`

- Engelska: State of charge
- Före: Laddningsstatus
- Efter: Laddningsnivå
- Kommentar: State of charge är batteriets laddningsgrad i procent, inte ett tillstånd som laddar/inte laddar.

### `component::hydrawise::entity::sensor::next_cycle::name`

- Engelska: Next cycle
- Före: Nästa cykel
- Efter: Nästa bevattningsstart
- Kommentar: Källkoden visar att sensorn anger starttiden för nästa schemalagda bevattningskörning.

### `component::medcom_ble::entity::sensor::cpm::name`

- Engelska: Counts per minute
- Före: Antal per minut
- Efter: Pulser per minut
- Kommentar: Medcom-integrationen är en strålningsmätare; CPM betyder counts/pulser per minut.

### `component::vodafone_station::entity::button::internet_key_reconnect::name`

- Engelska: Internet key reconnect
- Före: Internetnyckel återanslut
- Efter: Återanslut internetnyckeln
- Kommentar: Rättar ordföljden för knappåtgärden.

### `component::yardian::services::start_irrigation::description`

- Engelska: Start a zone with a duration.
- Före: Starta en zon med en varaktighet.
- Efter: Starta bevattning i en zon under angiven tid.
- Kommentar: Yardian-tjänsten startar bevattning i en switch-zon med varaktighet i minuter.

### `component::yardian::services::start_irrigation::fields::duration::description`

- Engelska: Duration for the target to be turned on.
- Före: Hur länge den ska vara påslagen.
- Efter: Hur länge bevattningen ska pågå.
- Kommentar: Beskrivningen avser bevattningens varaktighet.

### `component::weatherflow::config::error::cannot_connect`

- Engelska: UDP discovery error.
- Före: Fel vid UDP-identifiering.
- Efter: Fel vid sökning efter enheter via UDP.
- Kommentar: Förtydligar att UDP används för att hitta enheter; identifiering blir annars vagt.

### `component::weatherflow::entity::sensor::feels_like::name`

- Engelska: Feels like
- Före: Känns som
- Efter: Upplevd temperatur
- Kommentar: Källkoden visar ett temperaturvärde i °C, motsvarande vädertermen feels-like temperature.

### `component::weatherflow::entity::sensor::lightning_average_distance::name`

- Engelska: Lightning average distance
- Före: Genomsnittligt avstånd till blixtar
- Efter: Medelavstånd till blixtnedslag
- Kommentar: Sensorn mäter kilometer till blixtnedslag; kortare och mer precist namn.

### `component::weatherflow::entity::sensor::wind_lull::name`

- Engelska: Wind lull
- Före: Vindstilla
- Efter: Lägsta vindhastighet
- Kommentar: WeatherFlow wind lull är lägsta vindhastigheten, inte noll vind.

### `component::homeassistant_green::options::step::hardware_settings::data::activity_led`

- Engelska: Green: activity LED
- Före: Grön: LED för aktivitet
- Efter: Grön: aktivitetslysdiod
- Kommentar: Översätter LED till den svenska termen lysdiod och bildar en naturlig sammansättning.

### `component::homeassistant_green::options::step::hardware_settings::data::power_led`

- Engelska: White: power LED
- Före: Vit: LED för ström
- Efter: Vit: strömlysdiod
- Kommentar: Översätter LED till lysdiod och gör funktionen tydlig.

### `component::homeassistant_green::options::step::hardware_settings::data::system_health_led`

- Engelska: Yellow: system health LED
- Före: Gul: LED för systemhälsa
- Efter: Gul: systemstatuslysdiod
- Kommentar: Naturligare svensk benämning för lysdioden som visar systemhälsa.

### `component::weatherkit::entity::sensor::pressure_trend::state::steady`

- Engelska: Steady
- Före: Stadig
- Efter: Stabil
- Kommentar: Steady är den stabila kategorin i trycktrenden.

### `component::withings::entity::sensor::minimum_heart_rate::name`

- Engelska: Minimum heart rate
- Före: Minsta puls
- Efter: Lägsta puls
- Kommentar: Idiomatisk benämning på lägsta uppmätta hjärtfrekvens.

## Källfrånvarande uppföljningar

- `component::medcom_ble::config::abort::already_in_progress` — befintlig översättning: Konfigurationen pågår redan. Slutför den innan du startar en ny.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::twitch::config::abort::reauth_successful` — befintlig översättning: Återautentisering lyckades; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::weatherflow::config::abort::single_instance_allowed` — befintlig översättning: Redan konfigurerad. Endast en konfiguration kan göras.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::weatherflow::entity::sensor::wind_direction::name` — befintlig översättning: Vindriktning; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::config::step::map::data::location` — befintlig översättning: Plats; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::config::step::map::description` — befintlig översättning: Välj en plats för att hitta den närmaste mätstationen.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::config::step::station_number::data::station_number` — befintlig översättning: Mätstationsnummer; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::config::step::user::data::method` — befintlig översättning: Hur vill du välja en mätstation?; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::selector::method::options::map` — befintlig översättning: Välj närmaste mätstation från en punkt på kartan; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::waqi::selector::method::options::station_number` — befintlig översättning: Ange ett stationsnummer; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::already_configured` — befintlig översättning: Kontot är redan konfigurerat; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::already_in_progress` — befintlig översättning: Konfigurationen pågår redan. Slutför den innan du startar en ny.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::cannot_connect` — befintlig översättning: Det gick inte att ansluta; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::invalid_access_token` — befintlig översättning: Ogiltig åtkomsttoken; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::missing_configuration` — befintlig översättning: Komponenten har inte konfigurerats. Följ dokumentationen.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::oauth_error` — befintlig översättning: Ogiltiga data för åtkomsttoken mottogs.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::unknown` — befintlig översättning: Oväntat fel; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::create_entry::default` — befintlig översättning: Autentisering lyckades; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::step::auth::title` — befintlig översättning: Länka Fitbit; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::step::pick_implementation::title` — befintlig översättning: Välj autentiseringsmetod; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::reauth_successful` — befintlig översättning: Återautentisering lyckades; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::abort::wrong_account` — befintlig översättning: De användaruppgifter som anges stämmer inte överens med detta Fitbit-konto.; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::step::reauth_confirm::description` — befintlig översättning: Fitbit-integrationen behöver autentisera ditt konto på nytt; tidigare rapporterad och saknar aktiv källa i snapshoten.
- `component::fitbit::config::step::reauth_confirm::title` — befintlig översättning: Autentiseringen har upphört att gälla för {name}; tidigare rapporterad och saknar aktiv källa i snapshoten.

## Källproblem och osäkerhet

- Wallbox-strängen `component::wallbox::entity::sensor::max_available_power::name` har källtexten “Max available power”, men sensorbeskrivningen i Core anger enheten ampere och device class current. Nuvarande svenska mål är “Max tillgänglig effekt”. Källtext och måttenhet motsäger varandra; måltexten ändrades inte utan uppföljning av upstream-definitionen.
- `component::wallbox::entity::sensor::current_mode::name` översattes i föregående batch till “Strömläge”; enumvärden saknas fortfarande för full semantisk bekräftelse.

## Samtliga granskade nycklar

- 18038: `component::wallbox::entity::sensor::depot_price::name` — Depot price → Depåpris
- 18039: `component::wallbox::entity::sensor::energy_price::name` — Energy price → Elpris
- 18040: `component::wallbox::entity::sensor::max_available_power::name` — Max available power → Max tillgänglig effekt
- 18041: `component::wallbox::entity::sensor::max_charging_current::name` — Max charging current → Max laddström
- 18042: `component::wallbox::entity::sensor::state_of_charge::name` — State of charge → Laddningsnivå
- 18043: `component::wallbox::entity::sensor::status_description::name` — Status description → Statusbeskrivning
- 18044: `component::wallbox::entity::switch::pause_resume::name` — Pause/resume → Pausa/återuppta
- 18045: `component::input_button::services::reload::description` — Reloads helpers from the YAML-configuration. → Laddar om hjälpare från YAML-konfigurationen.
- 18046: `component::input_button::services::reload::name` — Reload input buttons → Ladda om inmatningsknappar
- 18047: `component::hydrawise::entity::binary_sensor::watering::name` — Watering → Bevattning
- 18048: `component::hydrawise::entity::sensor::next_cycle::name` — Next cycle → Nästa bevattningsstart
- 18049: `component::hydrawise::entity::sensor::watering_time::name` — Remaining watering time → Återstående bevattningstid
- 18050: `component::hydrawise::entity::switch::auto_watering::name` — Automatic watering → Automatisk bevattning
- 18051: `component::hydrawise::entity::switch::manual_watering::name` — Manual watering → Manuell bevattning
- 18052: `component::srp_energy::entity::sensor::energy_usage::name` — Energy usage → Elförbrukning
- 18053: `component::glances::config::error::invalid_auth` — Invalid authentication → Ogiltig autentisering
- 18054: `component::glances::config::abort::reauth_successful` — Re-authentication was successful → Återautentisering lyckades
- 18055: `component::glances::config::step::reauth_confirm::data::password` — Password → Lösenord
- 18056: `component::glances::config::step::reauth_confirm::description` — The password for {username} is invalid. → Lösenordet för {username} är ogiltigt.
- 18057: `component::aftership::config::abort::already_configured` — Device is already configured → Enheten är redan konfigurerad
- 18058: `component::aftership::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 18059: `component::aftership::config::step::user::data::api_key` — API key → API-nyckel
- 18060: `component::aftership::issues::deprecated_yaml_import_issue_cannot_connect::description` — Configuring {integration_title} using YAML is being removed but there was a connection error importing your YAML configuration.

Ensure connection to {integration_title} works and restart Home Assistant to try again or remove the {integration_title} YAML configuration from your configuration.yaml file and continue to [set up the integration]({url}) manually. → Konfiguration av {integration_title} med YAML tas bort, men det uppstod ett anslutningsfel när YAML-konfigurationen importerades.

Kontrollera att anslutningen till {integration_title} fungerar och starta om Home Assistant för att försöka igen, eller ta bort YAML-konfigurationen för {integration_title} från filen configuration.yaml och fortsätt att [konfigurera integrationen]({url}) manuellt.
- 18061: `component::aftership::issues::deprecated_yaml_import_issue_cannot_connect::title` — The {integration_title} YAML configuration import failed → Importen av YAML-konfigurationen för {integration_title} misslyckades
- 18062: `component::vodafone_station::config::abort::already_logged` — User already logged-in, please try again later. → Användaren är redan inloggad, försök igen senare.
- 18063: `component::vodafone_station::config::abort::model_not_supported` — The device model is currently unsupported. → Enhetsmodellen stöds för närvarande inte.
- 18064: `component::vodafone_station::config::error::already_logged` — User already logged-in, please try again later. → Användaren är redan inloggad, försök igen senare.
- 18065: `component::vodafone_station::config::error::model_not_supported` — The device model is currently unsupported. → Enhetsmodellen stöds för närvarande inte.
- 18066: `component::medcom_ble::config::abort::already_configured` — Device is already configured → Enheten är redan konfigurerad
- 18067: `component::medcom_ble::config::abort::already_in_progress` — This is already being configured. Finish the existing configuration before starting again. → Konfigurationen pågår redan. Slutför den innan du startar en ny.
- 18068: `component::medcom_ble::config::abort::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 18069: `component::medcom_ble::config::abort::no_devices_found` — No devices found on the network → Inga enheter hittades i nätverket
- 18070: `component::medcom_ble::config::abort::unknown` — Unexpected error → Oväntat fel
- 18071: `component::medcom_ble::config::flow_title` — {name} → {name}
- 18072: `component::medcom_ble::config::step::bluetooth_confirm::description` — Do you want to set up {name}? → Vill du konfigurera {name}?
- 18073: `component::medcom_ble::config::step::user::data::address` — Device → Enhet
- 18074: `component::medcom_ble::config::step::user::description` — Choose a device to set up → Välj en enhet att konfigurera
- 18075: `component::medcom_ble::entity::sensor::cpm::name` — Counts per minute → Pulser per minut
- 18076: `component::vodafone_station::entity::button::dsl_reconnect::name` — DSL reconnect → Återanslut DSL
- 18077: `component::vodafone_station::entity::button::fiber_reconnect::name` — Fiber reconnect → Återanslut fiber
- 18078: `component::vodafone_station::entity::button::internet_key_reconnect::name` — Internet key reconnect → Återanslut internetnyckeln
- 18079: `component::yardian::services::start_irrigation::description` — Start a zone with a duration. → Starta bevattning i en zon under angiven tid.
- 18080: `component::yardian::services::start_irrigation::fields::duration::description` — Duration for the target to be turned on. → Hur länge bevattningen ska pågå.
- 18081: `component::yardian::services::start_irrigation::fields::duration::name` — Duration → Varaktighet
- 18082: `component::yardian::services::start_irrigation::name` — Start zone → Starta zon
- 18083: `component::color_extractor::config::step::user::description` — Do you want to start setup? → Vill du starta installationen?
- 18084: `component::twitch::config::abort::already_configured` — Account is already configured → Kontot är redan konfigurerat
- 18085: `component::twitch::config::abort::reauth_successful` — Re-authentication was successful → Återautentisering lyckades
- 18086: `component::twitch::config::abort::unknown` — Unexpected error → Oväntat fel
- 18087: `component::twitch::config::abort::wrong_account` — Wrong account: Please authenticate with {username}. → Fel konto: Logga in med {username}.
- 18088: `component::twitch::config::step::reauth_confirm::description` — The Twitch integration needs to re-authenticate your account → Twitch-integrationen behöver autentisera ditt konto på nytt
- 18089: `component::twitch::config::step::reauth_confirm::title` — Authentication expired for {name} → Autentiseringen har upphört att gälla för {name}
- 18090: `component::weatherflow::config::abort::single_instance_allowed` — Already configured. Only a single configuration is possible. → Redan konfigurerad. Endast en konfiguration kan göras.
- 18091: `component::weatherflow::config::error::address_in_use` — Unable to open local UDP port 50222. → Det går inte att öppna den lokala UDP-porten 50222.
- 18092: `component::weatherflow::config::error::cannot_connect` — UDP discovery error. → Fel vid sökning efter enheter via UDP.
- 18093: `component::weatherflow::config::step::user::data::host` — Host → Värd
- 18094: `component::weatherflow::config::step::user::description` — Unable to discover Tempest WeatherFlow devices. Select **Submit** to try again. → Det gick inte att upptäcka Tempest WeatherFlow-enheter. Välj **Bekräfta** för att försöka igen.
- 18095: `component::weatherflow::entity::sensor::air_density::name` — Air density → Luftdensitet
- 18096: `component::weatherflow::entity::sensor::battery_voltage::name` — Battery voltage → Batterispänning
- 18097: `component::weatherflow::entity::sensor::dew_point::name` — Dew point → Daggpunkt
- 18098: `component::weatherflow::entity::sensor::feels_like::name` — Feels like → Upplevd temperatur
- 18099: `component::weatherflow::entity::sensor::lightning_average_distance::name` — Lightning average distance → Medelavstånd till blixtnedslag
- 18100: `component::weatherflow::entity::sensor::lightning_count::name` — Lightning count → Antal blixtar
- 18101: `component::weatherflow::entity::sensor::precipitation_type::name` — Precipitation type → Nederbördstyp
- 18102: `component::weatherflow::entity::sensor::precipitation_type::state::hail` — Hail → Hagel
- 18103: `component::weatherflow::entity::sensor::precipitation_type::state::none` — None → Uppehåll
- 18104: `component::weatherflow::entity::sensor::precipitation_type::state::rain` — Rain → Regn
- 18105: `component::weatherflow::entity::sensor::precipitation_type::state::rain_hail` — Rain and hail → Regn och hagel
- 18106: `component::weatherflow::entity::sensor::station_pressure::name` — Air pressure → Lufttryck
- 18107: `component::weatherflow::entity::sensor::uptime::name` — Uptime → Drifttid
- 18108: `component::weatherflow::entity::sensor::uv_index::name` — UV index → UV-index
- 18109: `component::weatherflow::entity::sensor::vapor_pressure::name` — Vapor pressure → Ångtryck
- 18110: `component::weatherflow::entity::sensor::wet_bulb_temperature::name` — Wet bulb temperature → Våtkulbstemperatur
- 18111: `component::weatherflow::entity::sensor::wind_direction::name` — Wind direction → Vindriktning
- 18112: `component::weatherflow::entity::sensor::wind_direction_average::name` — Wind direction average → Genomsnittlig vindriktning
- 18113: `component::weatherflow::entity::sensor::wind_gust::name` — Wind gust → Vindby
- 18114: `component::weatherflow::entity::sensor::wind_lull::name` — Wind lull → Lägsta vindhastighet
- 18115: `component::weatherflow::entity::sensor::wind_speed_average::name` — Wind speed average → Genomsnittlig vindhastighet
- 18116: `component::ipma::entity::sensor::uv_index::name` — UV index → UV-index
- 18117: `component::homeassistant::services::reload_all::description` — Reloads all YAML configuration that can be reloaded without restarting Home Assistant. → Laddar om all YAML-konfiguration som kan laddas om utan att starta om Home Assistant.
- 18118: `component::homeassistant::services::reload_all::name` — Reload all Home Assistant configuration → Ladda om all Home Assistant-konfiguration
- 18119: `component::waqi::config::step::map::data::location` — Location → Plats
- 18120: `component::waqi::config::step::map::description` — Select a location to get the closest measuring station. → Välj en plats för att hitta den närmaste mätstationen.
- 18121: `component::waqi::config::step::station_number::data::station_number` — Measuring station number → Mätstationsnummer
- 18122: `component::waqi::config::step::user::data::method` — How do you want to select a measuring station? → Hur vill du välja en mätstation?
- 18123: `component::waqi::selector::method::options::map` — Select nearest from point on the map → Välj närmaste mätstation från en punkt på kartan
- 18124: `component::waqi::selector::method::options::station_number` — Enter a station number → Ange ett stationsnummer
- 18125: `component::homeassistant_green::options::abort::not_hassio` — The hardware options can only be configured on Home Assistant OS installations. → Hårdvarualternativen kan bara konfigureras på installationer av Home Assistant OS.
- 18126: `component::homeassistant_green::options::abort::read_hw_settings_error` — Failed to read hardware settings → Misslyckades med att läsa hårdvaruinställningarna
- 18127: `component::homeassistant_green::options::abort::write_hw_settings_error` — Failed to write hardware settings → Misslyckades med att skriva hårdvaruinställningar
- 18128: `component::homeassistant_green::options::step::hardware_settings::data::activity_led` — Green: activity LED → Grön: aktivitetslysdiod
- 18129: `component::homeassistant_green::options::step::hardware_settings::data::power_led` — White: power LED → Vit: strömlysdiod
- 18130: `component::homeassistant_green::options::step::hardware_settings::data::system_health_led` — Yellow: system health LED → Gul: systemstatuslysdiod
- 18131: `component::homeassistant_green::options::step::hardware_settings::title` — Configure hardware settings → Konfigurera hårdvaruinställningar
- 18132: `component::homeassistant_green::options::step::reboot_menu::description` — The settings have changed, but the new settings will not take effect until the system is rebooted → Inställningarna har ändrats, men de nya inställningarna kommer inte att träda i kraft förrän systemet har startat om
- 18133: `component::homeassistant_green::options::step::reboot_menu::menu_options::reboot_later` — Reboot manually later → Starta om manuellt senare
- 18134: `component::homeassistant_green::options::step::reboot_menu::menu_options::reboot_now` — Reboot now → Starta om nu
- 18135: `component::homeassistant_green::options::step::reboot_menu::title` — Reboot required → Omstart krävs
- 18136: `component::fitbit::config::abort::already_configured` — Account is already configured → Kontot är redan konfigurerat
- 18137: `component::fitbit::config::abort::already_in_progress` — This is already being configured. Finish the existing configuration before starting again. → Konfigurationen pågår redan. Slutför den innan du startar en ny.
- 18138: `component::fitbit::config::abort::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 18139: `component::fitbit::config::abort::invalid_access_token` — Invalid access token → Ogiltig åtkomsttoken
- 18140: `component::fitbit::config::abort::missing_configuration` — The component is not configured. Please follow the documentation. → Komponenten har inte konfigurerats. Följ dokumentationen.
- 18141: `component::fitbit::config::abort::oauth_error` — Received invalid token data. → Ogiltiga data för åtkomsttoken mottogs.
- 18142: `component::fitbit::config::abort::unknown` — Unexpected error → Oväntat fel
- 18143: `component::fitbit::config::create_entry::default` — Successfully authenticated → Autentisering lyckades
- 18144: `component::fitbit::config::step::auth::title` — Link Fitbit → Länka Fitbit
- 18145: `component::fitbit::config::step::pick_implementation::title` — Pick authentication method → Välj autentiseringsmetod
- 18146: `component::weatherkit::entity::sensor::pressure_trend::name` — Pressure trend → Trend för lufttryck
- 18147: `component::weatherkit::entity::sensor::pressure_trend::state::falling` — Falling → Fallande
- 18148: `component::weatherkit::entity::sensor::pressure_trend::state::rising` — Rising → Stigande
- 18149: `component::weatherkit::entity::sensor::pressure_trend::state::steady` — Steady → Stabil
- 18150: `component::fitbit::config::abort::reauth_successful` — Re-authentication was successful → Återautentisering lyckades
- 18151: `component::fitbit::config::abort::wrong_account` — The user credentials provided do not match this Fitbit account. → De användaruppgifter som anges stämmer inte överens med detta Fitbit-konto.
- 18152: `component::fitbit::config::step::reauth_confirm::description` — The Fitbit integration needs to re-authenticate your account → Fitbit-integrationen behöver autentisera ditt konto på nytt
- 18153: `component::fitbit::config::step::reauth_confirm::title` — Authentication expired for {name} → Autentiseringen har upphört att gälla för {name}
- 18154: `component::roborock::entity::select::mop_intensity::state::custom_water_flow` — Custom water flow → Anpassat vattenflöde
- 18155: `component::co2signal::entity::sensor::carbon_intensity::state_attributes::country_code::name` — Zone key → Zonkod
- 18156: `component::co2signal::entity::sensor::fossil_fuel_percentage::state_attributes::country_code::name` — Zone key → Zonkod
- 18157: `component::withings::entity::sensor::minimum_heart_rate::name` — Minimum heart rate → Lägsta puls
