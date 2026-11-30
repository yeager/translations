# Home Assistant Core: radgranskning 17798–17917

Granskningen omfattar hela intervallet 17798–17917 i Lokalise mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Alla nycklar finns i manifestet; ändringar har sparats och återlästs via API.

## Täckning och verifiering

- 97 poster matchar aktiv källtext; 20 är referenser och samtliga 20 matchar sina 16 ägare.
- Tre äldre Ruckus Unleashed-poster saknar källtext i aktuell Core-snapshot. Alla tre var redan rapporterade; ingen text har gissats fram.
- 55 rättelser sparades och lästes tillbaka. Platshållare 120/120, tomma mål 0, pluraler 0.
- Hunspell saknade inga ord i ändringarna. `svlang` skrivregler och anglicismkontroll gav inga fynd.
- TMX validerar med 57 427 enheter (56 244 Lokalise-ID); 120 enheter lades till/ersattes.

## Sparade ändringar

### `component::withings::entity::sensor::time_to_sleep::name`

- Engelska: Time to sleep
- Före: Tid till sömn
- Efter: Insomningstid
- Kommentar: Withings-sensorn mäter sömnlatens i sekunder; ”insomningstid” anger tiden det tar att somna.

### `component::withings::entity::sensor::wakeup_time::name`

- Engelska: Wakeup time
- Före: Tid för uppvaknande
- Efter: Uppvakningstid
- Kommentar: Etiketten gäller tidpunkten/varaktigheten för uppvaknande enligt sensorn; ”uppvakningstid” är idiomatisk.

### `component::roborock::entity::sensor::clean_percent::name`

- Engelska: Cleaning progress
- Före: Städstatus
- Efter: Städförlopp
- Kommentar: Värdet är en procentandel av rengöringsförloppet, inte en status.

### `component::roborock::entity::sensor::dock_error::state::dirty_tank_latch_open`

- Engelska: Dirty tank latch open
- Före: Luckan till smutsvattentank öppen
- Efter: Spärren till smutsvattentanken är öppen
- Kommentar: Återger ”latch” som spärr och gör felmeddelandet fullständigt.

### `component::roborock::entity::sensor::dock_error::state::duct_blockage`

- Engelska: Duct blockage
- Före: Kanal blockerad
- Efter: Luftkanalen är blockerad
- Kommentar: Roborock-dockans duct syftar på luftkanalen; gör felmeddelandet begripligt.

### `component::roborock::entity::sensor::dock_error::state::waste_water_tank_full`

- Engelska: Waste water tank full
- Före: Smutsvattentank full
- Efter: Smutsvattentanken är full
- Kommentar: Fullständig tillståndstext.

### `component::roborock::entity::sensor::dock_error::state::water_empty`

- Engelska: Water empty
- Före: Vattentank tom
- Efter: Vattentanken är tom
- Kommentar: Fullständig tillståndstext.

### `component::plugwise::entity::number::temperature_offset::name`

- Engelska: Temperature offset
- Före: Temperaturförskjutning
- Efter: Temperaturjustering
- Kommentar: Plugwise-parametern är en inställbar temperaturkorrigering, inte en geografisk eller tidsmässig förskjutning.

### `component::trafikverket_camera::entity::sensor::modified::name`

- Engelska: Modified
- Före: Modifierad
- Efter: Senast ändrad
- Kommentar: Kamerans modified-värde avser när bilden eller uppgiften senast ändrades.

### `component::trafikverket_camera::entity::sensor::photo_time::name`

- Engelska: Photo time
- Före: Tid för foto
- Efter: Fototid
- Kommentar: Kort naturlig benämning på tidpunkten då bilden togs.

### `component::renson::entity::number::filter_change::name`

- Engelska: Filter clean/replacement
- Före: Rengöring/byte av filter
- Efter: Filterrengöring/-byte
- Kommentar: Sammansättning och tydlig koppling till filtret.

### `component::weatherkit::config::error::unsupported_location`

- Engelska: Apple WeatherKit does not provide data for this location.
- Före: Apple WeatherKit tillhandahåller inte data för denna plats.
- Efter: Apple WeatherKit tillhandahåller inga data för den här platsen.
- Kommentar: Naturligare formulering för otillgängliga väderdata.

### `component::weatherkit::config::step::user::description`

- Engelska: Enter your location details and WeatherKit authentication credentials below.
- Före: Ange din platsinformation och autentiseringsuppgifter för WeatherKit nedan.
- Efter: Ange platsuppgifterna och autentiseringsuppgifterna för WeatherKit nedan.
- Kommentar: Rättar den felaktiga samordningen där en bestämd singular blandas med plural.

### `component::zwave_js::issues::device_config_file_changed::fix_flow::abort::cannot_connect`

- Engelska: Cannot connect to {device_name}. Please try again later after confirming that your Z-Wave network is up and connected to Home Assistant.
- Före: Kan inte ansluta till {device_name}. Försök igen senare när du har bekräftat att ditt Z-Wave-nätverk är uppkopplat och anslutet till Home Assistant.
- Efter: Det går inte att ansluta till {device_name}. Kontrollera att Z-Wave-nätverket är igång och anslutet till Home Assistant och försök igen senare.
- Kommentar: Naturligare felsökningsinstruktion; platshållaren och alla villkor bevaras.

### `component::todoist::config::step::user::description`

- Engelska: Please enter your API token from your [Todoist Settings page]({settings_url})
- Före: Ange din API-token från [inställningssidan för Todoist]({settings_url}).
- Efter: Ange din API-token från [Todoists inställningar]({settings_url}).
- Kommentar: Kortare och idiomatisk länketikett, platshållaren bevaras.

### `component::bosch_shc::config::step::credentials::data_description::password`

- Engelska: Password of the Smart Home Controller
- Före: Lösenord för Smart Home Controller
- Efter: Lösenordet till Smart Home Controller
- Kommentar: Bestämd form och idiomatisk preposition.

### `component::wled::entity::light::main::name`

- Engelska: Main
- Före: Huvudsaklig
- Efter: Huvudljus
- Kommentar: WLED:s entity `light.main` representerar den huvudsakliga ljusentiteten; etiketten ”Huvudsaklig” ensam är ofullständig.

### `component::wled::entity::sensor::estimated_current::name`

- Engelska: Estimated current
- Före: Beräknad ström
- Efter: Uppskattad strömstyrka
- Kommentar: Sensorvärdet är milliampere; ”strömstyrka” skiljer mätstorheten från elektrisk ström som begrepp.

### `component::wled::entity::sensor::info_leds_max_power::name`

- Engelska: Max current
- Före: Max ström
- Efter: Maximal strömstyrka
- Kommentar: Sensorvärdet är milliampere och etiketten blir tydligare och grammatiskt fullständig.

### `component::roborock::entity::time::off_peak_end::name`

- Engelska: Off-peak end
- Före: Sluttid för laddning under lågtrafik
- Efter: Sluttid för laddning under lågprisperiod
- Kommentar: Off-peak syftar här på en period med lägre elpris, inte låg trafik.

### `component::roborock::entity::time::off_peak_start::name`

- Engelska: Off-peak start
- Före: Starttid för laddning under lågtrafik
- Efter: Starttid för laddning under lågprisperiod
- Kommentar: Off-peak syftar här på en period med lägre elpris, inte låg trafik.

### `component::netgear::entity::sensor::access_point_mac::name`

- Engelska: Access point MAC
- Före: Accesspunkt MAC
- Efter: Accesspunktens MAC-adress
- Kommentar: Tydlig svensk genitiv och utskriven adressbeteckning.

### `component::netgear::entity::sensor::downlink_bandwidth::name`

- Engelska: Downlink bandwidth
- Före: Bandbredd ner
- Efter: Nedlänkshastighet
- Kommentar: Enheten är Mbit/s och avser datahastighet för nedlänken, inte bandbredd som kapacitet.

### `component::netgear::entity::sensor::download_last_month::name`

- Engelska: Download last month
- Före: Nedladdat förra månaden
- Efter: Nedladdning förra månaden
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::download_last_month_average::name`

- Engelska: Download last month average
- Före: Nedladdat förra månaden, medelvärde
- Efter: Genomsnittlig nedladdning förra månaden
- Kommentar: Naturlig svensk ordföljd för månadsgenomsnittet.

### `component::netgear::entity::sensor::download_month::name`

- Engelska: Download this month
- Före: Nedladdat denna månad
- Efter: Nedladdning denna månad
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::download_month_average::name`

- Engelska: Download this month average
- Före: Nedladdat denna månad, medelvärde
- Efter: Genomsnittlig nedladdning denna månad
- Kommentar: Naturlig svensk ordföljd för månadsgenomsnittet.

### `component::netgear::entity::sensor::download_today::name`

- Engelska: Download today
- Före: Nedladdat i dag
- Efter: Nedladdning i dag
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::download_week::name`

- Engelska: Download this week
- Före: Nedladdat denna vecka
- Efter: Nedladdning denna vecka
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::download_week_average::name`

- Engelska: Download this week average
- Före: Nedladdat denna vecka, medelvärde
- Efter: Genomsnittlig nedladdning denna vecka
- Kommentar: Naturlig svensk ordföljd för veckogenomsnittet.

### `component::netgear::entity::sensor::download_yesterday::name`

- Engelska: Download yesterday
- Före: Nedladdat i går
- Efter: Nedladdning i går
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::ethernet_link_status::name`

- Engelska: Ethernet link status
- Före: Ethernetanslutningsstatus
- Efter: Ethernetlänkstatus
- Kommentar: Kort och korrekt sammansatt teknisk etikett.

### `component::netgear::entity::sensor::link_rate::name`

- Engelska: Link rate
- Före: Länkhastighet
- Efter: Överföringshastighet
- Kommentar: Netgear-värdet är datahastighet i Mbit/s, inte en allmän länkfrekvens.

### `component::netgear::entity::sensor::link_type::name`

- Engelska: Link type
- Före: Länk
- Efter: Länktyp
- Kommentar: Sensorvärdet anger länktypen; nuvarande översättning utelämnar typ.

### `component::netgear::entity::sensor::memory_utilization::name`

- Engelska: Memory utilization
- Före: Minnesanvändning
- Efter: Minnesanvändning (%)
- Kommentar: Värdet är procentuell minnesanvändning; tillägget skiljer det från mängd minne.

### `component::netgear::entity::sensor::uplink_bandwidth::name`

- Engelska: Uplink bandwidth
- Före: Bandbredd upp
- Efter: Upplänkhastighet
- Kommentar: Enheten är Mbit/s och avser datahastighet för upplänken.

### `component::netgear::entity::sensor::upload_last_month::name`

- Engelska: Upload last month
- Före: Uppladdat förra månaden
- Efter: Uppladdning förra månaden
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::upload_last_month_average::name`

- Engelska: Upload last month average
- Före: Uppladdat förra månaden, medelvärde
- Efter: Genomsnittlig uppladdning förra månaden
- Kommentar: Naturlig svensk ordföljd för månadsgenomsnittet.

### `component::netgear::entity::sensor::upload_month::name`

- Engelska: Upload this month
- Före: Uppladdat denna månad
- Efter: Uppladdning denna månad
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::upload_month_average::name`

- Engelska: Upload this month average
- Före: Uppladdat denna månad, medelvärde
- Efter: Genomsnittlig uppladdning denna månad
- Kommentar: Naturlig svensk ordföljd för månadsgenomsnittet.

### `component::netgear::entity::sensor::upload_today::name`

- Engelska: Upload today
- Före: Uppladdat i dag
- Efter: Uppladdning i dag
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::upload_week::name`

- Engelska: Upload this week
- Före: Uppladdat denna vecka
- Efter: Uppladdning denna vecka
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::sensor::upload_week_average::name`

- Engelska: Upload this week average
- Före: Uppladdat denna vecka, medelvärde
- Efter: Genomsnittlig uppladdning denna vecka
- Kommentar: Naturlig svensk ordföljd för veckogenomsnittet.

### `component::netgear::entity::sensor::upload_yesterday::name`

- Engelska: Upload yesterday
- Före: Uppladdat i går
- Efter: Uppladdning i går
- Kommentar: Etiketten avser mängd data; substantivform fungerar för en sensor.

### `component::netgear::entity::switch::2g_guest_wifi::name`

- Engelska: 2.4GHz guest Wi-Fi
- Före: 2,4GHz gäst-wifi
- Efter: 2,4 GHz-gäst-Wi-Fi
- Kommentar: Svensk enhetssättning och etablerad skrivning av produkttekniken.

### `component::netgear::entity::switch::5g_guest_wifi::name`

- Engelska: 5GHz guest Wi-Fi
- Före: 5GHz gäst-wifi
- Efter: 5 GHz-gäst-Wi-Fi
- Kommentar: Svensk enhetssättning och etablerad skrivning av produkttekniken.

### `component::netgear::entity::switch::quality_of_service::name`

- Engelska: Quality of service
- Före: Kvalitetsmätning (QoS)
- Efter: Tjänstekvalitet (QoS)
- Kommentar: QoS betyder Quality of Service, inte kvalitetsmätning.

### `component::netgear::entity::switch::smart_connect::name`

- Engelska: Smart connect
- Före: Smart anslutning
- Efter: Smart Connect
- Kommentar: Netgear-funktionen är ett produkt-/funktionsnamn och styr bandstyrning; behåll dess namn.

### `component::netgear::entity::switch::traffic_meter::name`

- Engelska: Traffic meter
- Före: Sensor för datatrafik
- Efter: Trafikmätare
- Kommentar: Netgear kallar funktionen Traffic Meter; en kort svensk benämning.

### `component::timer::services::reload::description`

- Engelska: Reloads timers from the YAML-configuration.
- Före: Laddar om timers från YAML-konfigurationen.
- Efter: Laddar om tidtagarna från YAML-konfigurationen.
- Kommentar: Översätter den generiska engelska pluralformen; YAML-termen bevaras.

### `component::timer::services::reload::name`

- Engelska: Reload timers
- Före: Ladda om timers
- Efter: Ladda om tidtagarna
- Kommentar: Översätter den generiska engelska pluralformen.

### `component::conversation::services::reload::description`

- Engelska: Reloads the intent configuration of conversation agents.
- Före: Laddar om avsiktskonfigurationen för konversationsagenter.
- Efter: Laddar om avsiktsinställningarna för konversationsagenter.
- Kommentar: ”Intent configuration” avser inställningar för avsikter; svensk sammansättning blir naturligare.

### `component::conversation::services::reload::fields::agent_id::description`

- Engelska: Conversation agent to reload.
- Före: Konversationsagent att ladda om.
- Efter: Konversationsagenten som ska laddas om.
- Kommentar: Grammatiskt fullständig instruktion.

### `component::conversation::services::reload::fields::language::description`

- Engelska: Language to clear cached intents for. Defaults to server language.
- Före: Språk att rensa cachelagrade avsikter för. Standardvärdet är serverns språk.
- Efter: Språket vars cachelagrade avsikter ska rensas. Standardvärdet är serverns språk.
- Kommentar: Rättar hängande preposition och gör instruktionen naturlig.

### `component::conversation::services::reload::name`

- Engelska: Reload conversation agents
- Före: Ladda om konversationsagenter
- Efter: Ladda om konversationsagenterna
- Kommentar: Bestämd form passar åtgärden för konfigurerade agenter.

## Saknad källtext / uppföljning

- `component::ruckus_unleashed::config::abort::reauth_successful` — befintligt mål: Återautentisering lyckades. Källan saknas i aktuell snapshot och nyckeln har rapporterats tidigare.
- `component::ruckus_unleashed::config::error::invalid_host` — befintligt mål: Värdadressen är ogiltig.. Källan saknas i aktuell snapshot och nyckeln har rapporterats tidigare.
- `component::wled::entity::sensor::uptime::name` — befintligt mål: Drifttid. Källan saknas i aktuell snapshot och nyckeln har rapporterats tidigare.

## Samtliga granskade nycklar

- 17798: `component::withings::entity::sensor::time_to_sleep::name` — Time to sleep → Insomningstid
- 17799: `component::withings::entity::sensor::time_to_wakeup::name` — Time to wakeup → Tid till uppvaknande
- 17800: `component::withings::entity::sensor::wakeup_count::name` — Wakeup count → Antal uppvakningar
- 17801: `component::withings::entity::sensor::wakeup_time::name` — Wakeup time → Uppvakningstid
- 17802: `component::roborock::entity::sensor::clean_percent::name` — Cleaning progress → Städförlopp
- 17803: `component::roborock::entity::sensor::dock_error::name` — Dock error → Dockningsfel
- 17804: `component::roborock::entity::sensor::dock_error::state::dirty_tank_latch_open` — Dirty tank latch open → Spärren till smutsvattentanken är öppen
- 17805: `component::roborock::entity::sensor::dock_error::state::duct_blockage` — Duct blockage → Luftkanalen är blockerad
- 17806: `component::roborock::entity::sensor::dock_error::state::no_dustbin` — No dustbin → Ingen dammbehållare
- 17807: `component::roborock::entity::sensor::dock_error::state::ok` — Ok → Ok
- 17808: `component::roborock::entity::sensor::dock_error::state::waste_water_tank_full` — Waste water tank full → Smutsvattentanken är full
- 17809: `component::roborock::entity::sensor::dock_error::state::water_empty` — Water empty → Vattentanken är tom
- 17810: `component::roborock::entity::sensor::mop_drying_remaining_time::name` — Mop drying remaining time → Återstående tid för mopptorkning
- 17811: `component::plugwise::entity::number::temperature_offset::name` — Temperature offset → Temperaturjustering
- 17812: `component::ruckus_unleashed::config::abort::reauth_successful` — Re-authentication was successful → Återautentisering lyckades
- 17813: `component::ruckus_unleashed::config::error::invalid_host` — Invalid hostname or IP address → Värdadressen är ogiltig.
- 17814: `component::trafikverket_camera::entity::sensor::camera_type::name` — Camera type → Kameratyp
- 17815: `component::trafikverket_camera::entity::sensor::direction::name` — Direction → Riktning
- 17816: `component::trafikverket_camera::entity::sensor::modified::name` — Modified → Senast ändrad
- 17817: `component::trafikverket_camera::entity::sensor::photo_time::name` — Photo time → Fototid
- 17818: `component::trafikverket_camera::entity::sensor::photo_url::name` — Photo URL → Foto-URL
- 17819: `component::trafikverket_camera::entity::sensor::status::name` — Status → Status
- 17820: `component::trafikverket_camera::entity::binary_sensor::active::name` — Active → Aktiv
- 17821: `component::renson::entity::number::filter_change::name` — Filter clean/replacement → Filterrengöring/-byte
- 17822: `component::weatherkit::config::error::already_configured` — Location is already configured → Platsen är redan konfigurerad
- 17823: `component::weatherkit::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 17824: `component::weatherkit::config::error::invalid_auth` — Invalid authentication → Ogiltig autentisering
- 17825: `component::weatherkit::config::error::unknown` — Unexpected error → Oväntat fel
- 17826: `component::weatherkit::config::error::unsupported_location` — Apple WeatherKit does not provide data for this location. → Apple WeatherKit tillhandahåller inga data för den här platsen.
- 17827: `component::weatherkit::config::step::user::data::key_id` — Key ID → Nyckel-ID
- 17828: `component::weatherkit::config::step::user::data::key_pem` — Private key (.p8) → Privat nyckel (.p8)
- 17829: `component::weatherkit::config::step::user::data::location` — Location → Plats
- 17830: `component::weatherkit::config::step::user::data::name` — Name → Namn
- 17831: `component::weatherkit::config::step::user::data::service_id` — Service ID → Service-ID
- 17832: `component::weatherkit::config::step::user::data::team_id` — Apple team ID → Apple team-ID
- 17833: `component::weatherkit::config::step::user::description` — Enter your location details and WeatherKit authentication credentials below. → Ange platsuppgifterna och autentiseringsuppgifterna för WeatherKit nedan.
- 17834: `component::weatherkit::config::step::user::title` — WeatherKit setup → Konfiguration av WeatherKit
- 17835: `component::zwave_js::issues::device_config_file_changed::fix_flow::abort::cannot_connect` — Cannot connect to {device_name}. Please try again later after confirming that your Z-Wave network is up and connected to Home Assistant. → Det går inte att ansluta till {device_name}. Kontrollera att Z-Wave-nätverket är igång och anslutet till Home Assistant och försök igen senare.
- 17836: `component::todoist::config::create_entry::default` — Successfully authenticated → Autentisering lyckades
- 17837: `component::todoist::config::error::invalid_api_key` — Invalid API key → Ogiltig API-nyckel
- 17838: `component::todoist::config::step::user::data::token` — API token → API-token
- 17839: `component::todoist::config::step::user::description` — Please enter your API token from your [Todoist Settings page]({settings_url}) → Ange din API-token från [Todoists inställningar]({settings_url}).
- 17840: `component::bosch_shc::config::step::credentials::data_description::password` — Password of the Smart Home Controller → Lösenordet till Smart Home Controller
- 17841: `component::dlink::config::step::confirm_discovery::data_description::password` — Default: PIN code on the back. → Standard: PIN-kod på baksidan.
- 17842: `component::dlink::config::step::user::data_description::password` — Default: PIN code on the back. → Standard: PIN-kod på baksidan.
- 17843: `component::plugwise::config::step::user::data_description::host` — The hostname or IP address of your Smile. You can find it in your router or the Plugwise app. → Värdnamnet eller IP-adressen för din Smile. Du hittar det i din router eller i Plugwise-appen.
- 17844: `component::wled::entity::light::main::name` — Main → Huvudljus
- 17845: `component::wled::entity::select::live_override::name` — Live override → Överstyrning i realtid
- 17846: `component::wled::entity::select::playlist::name` — Playlist → Spellista
- 17847: `component::wled::entity::select::preset::name` — Preset → Förinställning
- 17848: `component::wled::entity::sensor::estimated_current::name` — Estimated current → Uppskattad strömstyrka
- 17849: `component::wled::entity::sensor::free_heap::name` — Free memory → Ledigt minne
- 17850: `component::wled::entity::sensor::info_leds_count::name` — LED count → Antal lysdioder
- 17851: `component::wled::entity::sensor::info_leds_max_power::name` — Max current → Maximal strömstyrka
- 17852: `component::wled::entity::sensor::ip::name` — IP → IP
- 17853: `component::wled::entity::sensor::uptime::name` — Uptime → Drifttid
- 17854: `component::wled::entity::sensor::wifi_bssid::name` — Wi-Fi BSSID → Wi-Fi BSSID
- 17855: `component::wled::entity::sensor::wifi_channel::name` — Wi-Fi channel → Wi-Fi-kanal
- 17856: `component::wled::entity::sensor::wifi_rssi::name` — Wi-Fi RSSI → Wi-Fi-RSSI
- 17857: `component::wled::entity::sensor::wifi_signal::name` — Wi-Fi signal → Wi-Fi-signal
- 17858: `component::wled::entity::switch::nightlight::name` — Nightlight → Nattbelysning
- 17859: `component::wled::entity::switch::sync_receive::name` — Sync receive → Ta emot synkronisering
- 17860: `component::wled::entity::switch::sync_send::name` — Sync send → Skicka synkronisering
- 17861: `component::roborock::entity::time::off_peak_end::name` — Off-peak end → Sluttid för laddning under lågprisperiod
- 17862: `component::roborock::entity::time::off_peak_start::name` — Off-peak start → Starttid för laddning under lågprisperiod
- 17863: `component::netgear::config::error::info` — Failed to get info from router → Det gick inte att hämta information från routern
- 17864: `component::homeassistant::services::set_location::fields::elevation::description` — Elevation of your location above sea level. → Höjd över havet för din plats.
- 17865: `component::homeassistant::services::set_location::fields::elevation::name` — Elevation → Höjd över havet
- 17866: `component::netgear::entity::sensor::access_point_mac::name` — Access point MAC → Accesspunktens MAC-adress
- 17867: `component::netgear::entity::sensor::average_ping::name` — Average ping → Genomsnittlig ping
- 17868: `component::netgear::entity::sensor::cpu_utilization::name` — CPU utilization → Processoranvändning
- 17869: `component::netgear::entity::sensor::downlink_bandwidth::name` — Downlink bandwidth → Nedlänkshastighet
- 17870: `component::netgear::entity::sensor::download_last_month::name` — Download last month → Nedladdning förra månaden
- 17871: `component::netgear::entity::sensor::download_last_month_average::name` — Download last month average → Genomsnittlig nedladdning förra månaden
- 17872: `component::netgear::entity::sensor::download_month::name` — Download this month → Nedladdning denna månad
- 17873: `component::netgear::entity::sensor::download_month_average::name` — Download this month average → Genomsnittlig nedladdning denna månad
- 17874: `component::netgear::entity::sensor::download_today::name` — Download today → Nedladdning i dag
- 17875: `component::netgear::entity::sensor::download_week::name` — Download this week → Nedladdning denna vecka
- 17876: `component::netgear::entity::sensor::download_week_average::name` — Download this week average → Genomsnittlig nedladdning denna vecka
- 17877: `component::netgear::entity::sensor::download_yesterday::name` — Download yesterday → Nedladdning i går
- 17878: `component::netgear::entity::sensor::ethernet_link_status::name` — Ethernet link status → Ethernetlänkstatus
- 17879: `component::netgear::entity::sensor::link_rate::name` — Link rate → Överföringshastighet
- 17880: `component::netgear::entity::sensor::link_type::name` — Link type → Länktyp
- 17881: `component::netgear::entity::sensor::memory_utilization::name` — Memory utilization → Minnesanvändning (%)
- 17882: `component::netgear::entity::sensor::signal_strength::name` — Signal strength → Signalstyrka
- 17883: `component::netgear::entity::sensor::ssid::name` — SSID → SSID
- 17884: `component::netgear::entity::sensor::uplink_bandwidth::name` — Uplink bandwidth → Upplänkhastighet
- 17885: `component::netgear::entity::sensor::upload_last_month::name` — Upload last month → Uppladdning förra månaden
- 17886: `component::netgear::entity::sensor::upload_last_month_average::name` — Upload last month average → Genomsnittlig uppladdning förra månaden
- 17887: `component::netgear::entity::sensor::upload_month::name` — Upload this month → Uppladdning denna månad
- 17888: `component::netgear::entity::sensor::upload_month_average::name` — Upload this month average → Genomsnittlig uppladdning denna månad
- 17889: `component::netgear::entity::sensor::upload_today::name` — Upload today → Uppladdning i dag
- 17890: `component::netgear::entity::sensor::upload_week::name` — Upload this week → Uppladdning denna vecka
- 17891: `component::netgear::entity::sensor::upload_week_average::name` — Upload this week average → Genomsnittlig uppladdning denna vecka
- 17892: `component::netgear::entity::sensor::upload_yesterday::name` — Upload yesterday → Uppladdning i går
- 17893: `component::netgear::entity::switch::2g_guest_wifi::name` — 2.4GHz guest Wi-Fi → 2,4 GHz-gäst-Wi-Fi
- 17894: `component::netgear::entity::switch::5g_guest_wifi::name` — 5GHz guest Wi-Fi → 5 GHz-gäst-Wi-Fi
- 17895: `component::netgear::entity::switch::access_control::name` — Access control → Åtkomstkontroll
- 17896: `component::netgear::entity::switch::allowed_on_network::name` — Allowed on network → Tillåtet i nätverk
- 17897: `component::netgear::entity::switch::parental_control::name` — Parental control → Föräldrakontroll
- 17898: `component::netgear::entity::switch::quality_of_service::name` — Quality of service → Tjänstekvalitet (QoS)
- 17899: `component::netgear::entity::switch::smart_connect::name` — Smart connect → Smart Connect
- 17900: `component::netgear::entity::switch::traffic_meter::name` — Traffic meter → Trafikmätare
- 17901: `component::reolink::entity::select::floodlight_mode::state::onatnight` — On at night → På nattetid
- 17902: `component::timer::services::reload::description` — Reloads timers from the YAML-configuration. → Laddar om tidtagarna från YAML-konfigurationen.
- 17903: `component::timer::services::reload::name` — Reload timers → Ladda om tidtagarna
- 17904: `component::switchbot_cloud::config::abort::already_configured` — Device is already configured → Enheten är redan konfigurerad
- 17905: `component::switchbot_cloud::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 17906: `component::switchbot_cloud::config::error::invalid_auth` — Invalid authentication → Ogiltig autentisering
- 17907: `component::switchbot_cloud::config::error::unknown` — Unexpected error → Oväntat fel
- 17908: `component::switchbot_cloud::config::step::user::data::api_key` — API key → API-nyckel
- 17909: `component::switchbot_cloud::config::step::user::data::api_token` — API token → API-token
- 17910: `component::conversation::services::reload::description` — Reloads the intent configuration of conversation agents. → Laddar om avsiktsinställningarna för konversationsagenter.
- 17911: `component::conversation::services::reload::fields::agent_id::description` — Conversation agent to reload. → Konversationsagenten som ska laddas om.
- 17912: `component::conversation::services::reload::fields::agent_id::name` — Agent → Agent
- 17913: `component::conversation::services::reload::fields::language::description` — Language to clear cached intents for. Defaults to server language. → Språket vars cachelagrade avsikter ska rensas. Standardvärdet är serverns språk.
- 17914: `component::conversation::services::reload::fields::language::name` — Language → Språk
- 17915: `component::conversation::services::reload::name` — Reload conversation agents → Ladda om konversationsagenterna
- 17916: `component::vodafone_station::entity::sensor::active_connection::name` — Active connection → Aktiv anslutning
- 17917: `component::vodafone_station::entity::sensor::active_connection::state::dsl` — xDSL → xDSL
