# Kontroll av HA-källreferenser i legacy-mappningen

Datum: 2026-11-29

Svensk måltext för samtliga 63 nycklar, deras 33 unika referensägare och respektive äldre plattformsnyckel hämtades från Lokalise API. 62 aktuella mål matchar referensägarens svenska text exakt. En avvikelse gäller Wolflink `start`: aktuellt och äldre mål är `Start`, medan `common::action::start` är `Starta`. Rekommendation: använd referensägarens `Starta` så värdet följer uttrycklig källreferens. Förslaget är osparat; Lokalise PUT gav HTTP 403.

| Aktuell fullständig nyckel | Äldre ID/text | Referensägare | Ägarens svenska | Aktuell svenska | Match |
|---|---|---|---|---|---|
| `component::airvisual::entity::sensor::pollutant_label::state::co` | 101198315 / Kolmonoxid | `component::sensor::entity_component::carbon_monoxide::name` | Kolmonoxid | Kolmonoxid | Ja |
| `component::airvisual::entity::sensor::pollutant_label::state::n2` | 101198316 / Kvävedioxid | `component::sensor::entity_component::nitrogen_dioxide::name` | Kvävedioxid | Kvävedioxid | Ja |
| `component::airvisual::entity::sensor::pollutant_label::state::o3` | 101198317 / Ozon | `component::sensor::entity_component::ozone::name` | Ozon | Ozon | Ja |
| `component::airvisual::entity::sensor::pollutant_label::state::p1` | 101198318 / PM10 | `component::sensor::entity_component::pm10::name` | PM10 | PM10 | Ja |
| `component::airvisual::entity::sensor::pollutant_label::state::p2` | 101198319 / PM2,5 | `component::sensor::entity_component::pm25::name` | PM2,5 | PM2,5 | Ja |
| `component::airvisual::entity::sensor::pollutant_label::state::s2` | 101198320 / Svaveldioxid | `component::sensor::entity_component::sulphur_dioxide::name` | Svaveldioxid | Svaveldioxid | Ja |
| `component::homekit_controller::entity::select::ecobee_mode::state::away` | 144695346 / Borta | `common::state::not_home` | Borta | Borta | Ja |
| `component::homekit_controller::entity::select::ecobee_mode::state::home` | 144695347 / Hemma | `common::state::home` | Hemma | Hemma | Ja |
| `component::homekit_controller::entity::sensor::thread_status::state::disabled` | 202467327 / Inaktiverad | `common::state::disabled` | Inaktiverad | Inaktiverad | Ja |
| `component::lametric::entity::select::brightness_mode::state::auto` | 225770357 / Automatisk | `common::state::auto` | Auto | Auto | Ja |
| `component::lametric::entity::select::brightness_mode::state::manual` | 225770358 / Manuell | `common::state::manual` | Manuell | Manuell | Ja |
| `component::litterrobot::entity::sensor::status_code::state::off` | 174918224 / Av | `common::state::off` | Av | Av | Ja |
| `component::litterrobot::entity::sensor::status_code::state::p` | 174918227 / Pausad | `common::state::paused` | Pausad | Pausad | Ja |
| `component::overkiz::entity::select::open_closed_pedestrian::state::closed` | 140394097 / Stängd | `common::state::closed` | Stängd | Stängd | Ja |
| `component::overkiz::entity::select::open_closed_pedestrian::state::open` | 140394098 / Öppen | `common::state::open` | Öppen | Öppen | Ja |
| `component::overkiz::entity::sensor::battery::state::full` | 141641801 / Full | `common::state::full` | Full | Full | Ja |
| `component::overkiz::entity::sensor::battery::state::low` | 141641802 / Lågt | `common::state::low` | Låg | Låg | Ja |
| `component::overkiz::entity::sensor::battery::state::normal` | 141641803 / Normal | `common::state::normal` | Normal | Normal | Ja |
| `component::overkiz::entity::sensor::battery::state::verylow` | 141641804 / Väldigt lågt | `common::state::very_low` | Väldigt låg | Väldigt låg | Ja |
| `component::overkiz::entity::sensor::discrete_rssi_level::state::low` | 141641806 / Låg | `common::state::low` | Låg | Låg | Ja |
| `component::overkiz::entity::sensor::discrete_rssi_level::state::normal` | 141641807 / Normal | `common::state::normal` | Normal | Normal | Ja |
| `component::overkiz::entity::sensor::discrete_rssi_level::state::verylow` | 141641808 / Mycket låg | `common::state::very_low` | Väldigt låg | Väldigt låg | Ja |
| `component::overkiz::entity::sensor::three_way_handle_direction::state::closed` | 186990643 / Stängd | `common::state::closed` | Stängd | Stängd | Ja |
| `component::overkiz::entity::sensor::three_way_handle_direction::state::open` | 186990644 / Öppen | `common::state::open` | Öppen | Öppen | Ja |
| `component::prusalink::entity::sensor::printer_state::state::idle` | 210247665 / Inaktiv | `common::state::idle` | Inaktiv | Inaktiv | Ja |
| `component::prusalink::entity::sensor::printer_state::state::paused` | 210247666 / Pausad | `common::state::paused` | Pausad | Pausad | Ja |
| `component::sensibo::entity::sensor::sensitivity::state::n` | 182085271 / Normal | `common::state::normal` | Normal | Normal | Ja |
| `component::sensibo::entity::sensor::smart_type::state::feelslike` | 230425379 / Känns som | `component::sensibo::entity::switch::climate_react_switch::state_attributes::type::state::feelslike` | Känns som | Känns som | Ja |
| `component::sensibo::entity::sensor::smart_type::state::humidity` | 230425380 / Luftfuktighet | `component::sensor::entity_component::humidity::name` | Luftfuktighet | Luftfuktighet | Ja |
| `component::sensibo::entity::sensor::smart_type::state::temperature` | 230425381 / Temperatur | `component::sensor::entity_component::temperature::name` | Temperatur | Temperatur | Ja |
| `component::tolo::entity::select::lamp_mode::state::manual` | 130117187 / Manuell | `common::state::manual` | Manuell | Manuell | Ja |
| `component::tomorrowio::entity::sensor::pollen_index::state::high` | 159587278 / Högt | `common::state::high` | Hög | Hög | Ja |
| `component::tomorrowio::entity::sensor::pollen_index::state::low` | 159587279 / Lågt | `common::state::low` | Låg | Låg | Ja |
| `component::tomorrowio::entity::sensor::pollen_index::state::medium` | 159587280 / Medel | `common::state::medium` | Medel | Medel | Ja |
| `component::tomorrowio::entity::sensor::pollen_index::state::very_high` | 159587282 / Väldigt högt | `common::state::very_high` | Väldigt hög | Väldigt hög | Ja |
| `component::tomorrowio::entity::sensor::pollen_index::state::very_low` | 159587283 / Väldigt lågt | `common::state::very_low` | Väldigt låg | Väldigt låg | Ja |
| `component::tuya::entity::select::humidifier_spray_mode::state::auto` | 147382175 / Automatisk | `common::state::auto` | Auto | Auto | Ja |
| `component::tuya::entity::select::light_mode::state::none` | 120594597 / Av | `common::state::off` | Av | Av | Ja |
| `component::tuya::entity::select::vacuum_cistern::state::closed` | 139148274 / Stängd | `common::state::closed` | Stängd | Stängd | Ja |
| `component::tuya::entity::select::vacuum_cistern::state::high` | 139148275 / Högt | `common::state::high` | Hög | Hög | Ja |
| `component::tuya::entity::select::vacuum_cistern::state::low` | 139148276 / Lågt | `common::state::low` | Låg | Låg | Ja |
| `component::tuya::entity::select::vacuum_mode::state::standby` | 139148297 / Viloläge | `common::state::standby` | Viloläge | Viloläge | Ja |
| `component::uptimerobot::entity::sensor::monitor_status::state::pause` | 144199526 / Pausa | `common::action::pause` | Pausa | Pausa | Ja |
| `component::wolflink::entity::sensor::state::state::aus` | 51281800 / Inaktiverad | `common::state::off` | Av | Av | Ja |
| `component::wolflink::entity::sensor::state::state::auto` | 51281801 / Automatiskt | `common::state::auto` | Auto | Auto | Ja |
| `component::wolflink::entity::sensor::state::state::deaktiviert` | 51281809 / Inaktiv | `common::state::disabled` | Inaktiverad | Inaktiverad | Ja |
| `component::wolflink::entity::sensor::state::state::ein` | 51281812 / Aktiverad | `common::state::on` | På | På | Ja |
| `component::wolflink::entity::sensor::state::state::standby` | 51281857 / Viloläge | `common::state::standby` | Viloläge | Viloläge | Ja |
| `component::wolflink::entity::sensor::state::state::start` | 51281858 / Start | `common::action::start` | Starta | Start | Nej |
| `component::wolflink::entity::sensor::state::state::storung` | 51281859 / Fel | `common::state::fault` | Fel | Fel | Ja |
| `component::xiaomi_miio::entity::select::led_brightness::state::off` | 103871431 / Av | `common::state::off` | Av | Av | Ja |
| `component::xiaomi_miio::entity::select::ptc_level::state::high` | 206084999 / Hög | `common::state::high` | Hög | Hög | Ja |
| `component::xiaomi_miio::entity::select::ptc_level::state::low` | 206085000 / Låg | `common::state::low` | Låg | Låg | Ja |
| `component::xiaomi_miio::entity::select::ptc_level::state::medium` | 206085001 / Medel | `common::state::medium` | Medel | Medel | Ja |
| `component::yamaha_musiccast::entity::select::dimmer::state::auto` | 132414541 / Automatiskt | `common::state::auto` | Auto | Auto | Ja |
| `component::yamaha_musiccast::entity::select::zone_equalizer_mode::state::auto` | 132414542 / Automatiskt | `common::state::auto` | Auto | Auto | Ja |
| `component::yamaha_musiccast::entity::select::zone_equalizer_mode::state::bypass` | 132414543 / Förbikoppling | `component::yamaha_musiccast::entity::select::zone_tone_control_mode::state::bypass` | Förbikoppling | Förbikoppling | Ja |
| `component::yamaha_musiccast::entity::select::zone_equalizer_mode::state::manual` | 132414544 / Manuell | `common::state::manual` | Manuell | Manuell | Ja |
| `component::yamaha_musiccast::entity::select::zone_sleep::state::off` | 132414559 / Av | `common::state::off` | Av | Av | Ja |
| `component::yamaha_musiccast::entity::select::zone_surr_decoder_type::state::auto` | 132414560 / Automatiskt | `common::state::auto` | Auto | Auto | Ja |
| `component::yamaha_musiccast::entity::select::zone_surr_decoder_type::state::toggle` | 132414569 / Växla | `common::action::toggle` | Växla | Växla | Ja |
| `component::yamaha_musiccast::entity::select::zone_tone_control_mode::state::auto` | 132414570 / Automatiskt | `common::state::auto` | Auto | Auto | Ja |
| `component::yamaha_musiccast::entity::select::zone_tone_control_mode::state::manual` | 132414572 / Manuell | `common::state::manual` | Manuell | Manuell | Ja |
