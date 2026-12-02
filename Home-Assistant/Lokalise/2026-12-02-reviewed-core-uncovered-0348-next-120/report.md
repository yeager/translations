# Home Assistant Core – radgranskning, batch 0348

Datum: 2026-12-02. Källrevision: `00db2678f915838201aa13d5d2df879b032e4dbb`. Omfattning: 120 första aktuella Core-nycklarna utan tidigare granskningstrace efter strikt täckningskontroll.

**Utfall:** 120/120 poster hämtade live och granskade: 24 direkta källrader och 96 referensalias jämförda med 63 ägarnycklar. Alla alias matchar både engelsk källtext och svensk måltext. Inga textändringar behövdes; Lokalise-översättningarna bevarades. Inga tomma mål, pluralrader, ID-/nyckelnamnsavvikelser eller platshållarmismatchar. Lokalise tillåter inte att denna API-token ändrar granskningsstatus (403, behörighet saknas), vilket anges separat från översättningarnas faktiska innehåll.

## Radgranskning

| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Förslag/resultat | Kommentar |
|---|---|---|---|
| `component::binary_sensor::entity_component::smoke::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::sound::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::sound::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::vibration::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::vibration::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::window::state::off` | Closed | Stängd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::window::state::on` | Open | Öppen | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::bluesound::config::step::reconfigure::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::bluesound::config::step::reconfigure::data_description::host` | Hostname or IP address of your Bluesound player | Värdnamn eller IP-adress för din Bluesound-spelare | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::bosch_shc::config::step::reauth_confirm::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::braviatv::config::step::pin::data::pin` | PIN code | PIN-kod | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::braviatv::config::step::pin::title` | Authorize Sony Bravia TV | Auktorisera Sony Bravia-tv:n | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::braviatv::config::step::psk::title` | Authorize Sony Bravia TV | Auktorisera Sony Bravia-tv:n | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::broadlink::entity::sensor::light::name` | Illuminance | Belysningsstyrka | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::bsblan::config::step::user::data::passkey` | Passkey string | Nyckelsträng | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::bsblan::entity::sensor::outside_temperature::name` | Outside temperature | Utetemperatur | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::buienradar::entity::sensor::barometerfcnamenl::name` | Barometer | Barometer | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::buienradar::entity::sensor::condition::state::cloudy` | Cloudy | Molnigt | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::buienradar::entity::sensor::condition::state::fog` | Fog | Dimma | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::buienradar::entity::sensor::condition::state::lightning` | Lightning | Åska | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::buienradar::entity::sensor::condition::state::rainy` | Rainy | Regn | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::busybar::entity::button::off::name` | Off | Av | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::busybar::entity::button::ok::name` | OK | OK | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::busybar::entity::button::settings::name` | Settings | Inställningar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::busybar::entity::button::start::name` | Start/Pause | Starta/Pausa | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::busybar::entity::button::up::name` | Up | Upp | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::button::entity_component::_::name` | Button | Knapp | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::button::entity_component::restart::name` | Restart | Starta om | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::calendar::entity_component::_::name` | Calendar | Kalender | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::calendar::entity_component::_::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::calendar::entity_component::_::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::calendar::entity_component::_::state_attributes::all_day::state::false` | No | Nej | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::calendar::entity_component::_::state_attributes::all_day::state::true` | Yes | Ja | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cambridge_audio::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cambridge_audio::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cambridge_audio::config::error::cannot_connect` | Failed to connect to Cambridge Audio device. Please make sure the device is powered up and connected to the network. Try power-cycling the device if it does not connect. | Det gick inte att ansluta till Cambridge Audio-enheten. Kontrollera att den är påslagen och ansluten till nätverket. Om den ändå inte ansluter kan du stänga av och slå på den igen. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::cambridge_audio::config::flow_title` | {name} | {name} | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::cambridge_audio::config::step::discovery_confirm::description` | Do you want to set up {name}? | Vill du konfigurera {name}? | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::cambridge_audio::config::step::user::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cambridge_audio::config::step::user::data_description::host` | The hostname or IP address of the Cambridge Audio Streamer. | Värdnamnet eller IP-adressen till nätverksspelaren från Cambridge Audio. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::cambridge_audio::config::step::user::description` | Set up your Cambridge Audio Streamer to integrate with Home Assistant. | Konfigurera nätverksspelaren från Cambridge Audio för användning med Home Assistant. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::camera::entity_component::_::name` | Camera | Kamera | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::camera::entity_component::_::state::idle` | Idle | Inaktiv | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::camera::entity_component::_::state_attributes::model_name::name` | Model | Modell | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state::auto` | Auto | Auto | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::auto` | Auto | Auto | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::medium` | Medium | Medel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::fan_mode::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::hvac_action::state::idle` | Idle | Inaktiv | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::hvac_action::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::preset_mode::state::away` | Away | Borta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::preset_mode::state::home` | Home | Hemma | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::swing_mode::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::entity_component::_::state_attributes::swing_mode::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::climate::title` | Climate | Klimat | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::co2signal::config::step::reauth_confirm::data::api_key` | API key | API-nyckel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::counter::entity_component::_::name` | Counter | Räknare | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::counter::entity_component::_::state_attributes::editable::name` | Managed via UI | Hanteras via användargränssnittet | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::counter::entity_component::_::state_attributes::editable::state::false` | No | Nej | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::counter::entity_component::_::state_attributes::editable::state::true` | Yes | Ja | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::name` | Cover | Jalusi | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::state::closed` | Closed | Stängd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::state::closing` | Closing | Stänger | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::state::open` | Open | Öppen | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::state::opening` | Opening | Öppnar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::cover::entity_component::_::state::stopped` | Stopped | Stoppad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::account::name` | Account | Konto | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::apps::name` | Apps | Appar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::back::name` | Back | Tillbaka | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::down::name` | Down | Ner | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::exit::name` | Exit | Avsluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::fast_forward::name` | Fast forward | Snabbspolning | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::free_hotkey::name` | Free hotkey | Ledig snabbknapp | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::guide::name` | Guide | Guide | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::home::name` | Home | Hem | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::info::name` | Info | Info | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::left::name` | Left | Vänster | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::menu::name` | Menu | Meny | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::ok::name` | OK | OK | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::power::name` | Power | På/Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::rewind::name` | Rewind | Spola tillbaka | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::right::name` | Right | Höger | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::settings::name` | Settings | Inställningar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::subtitles::name` | Subtitles | Undertexter | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::croma_infrared::entity::button::up::name` | Up | Upp | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::croma_infrared::entity::button::voice::name` | Voice | Röst | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::date::entity_component::_::name` | Date | Datum | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::datetime::entity_component::_::name` | Date/Time | Datum/tid | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::deluge::entity::sensor::status::state::idle` | Idle | Inaktiv | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::demo::entity::climate::ubercool::state_attributes::swing_mode::state::auto` | Auto | Auto | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::demo::entity::climate::ubercool::state_attributes::swing_mode::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::demo::entity::sensor::thermostat_mode::state::away` | Away | Borta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::device_tracker::entity_component::_::name` | Device tracker | Enhetsspårare | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::device_tracker::entity_component::_::state::home` | Home | Hemma | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::device_tracker::entity_component::_::state::not_home` | Away | Borta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::confirm_discovery::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::confirm_discovery::data::use_legacy_protocol` | Use legacy protocol | Använd äldre protokoll | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::confirm_discovery::data::username` | Username | Användarnamn | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::user::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::user::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dlink::config::step::user::data::username` | Username | Användarnamn | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dnsip::options::abort::already_configured` | Service is already configured | Tjänsten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::abort::no_devices_found` | No devices found on the network | Inga enheter hittades i nätverket | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::abort::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::step::bluetooth_confirm::description` | Do you want to set up {name}? | Vill du konfigurera {name}? | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::step::user::data::address` | Device | Enhet | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dormakaba_dkey::config::step::user::description` | Choose a device to set up | Välj en enhet att konfigurera | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::dremel_3d_printer::entity::button::cancel_job::name` | Cancel job | Avbryt utskrift | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::dremel_3d_printer::entity::button::pause_job::name` | Pause job | Pausa utskrift | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::dremel_3d_printer::entity::button::resume_job::name` | Resume job | Återuppta utskrift | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::dremel_3d_printer::entity::sensor::host::name` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |

## Kontroll

- 120/120 key-namn och Lokalise-ID:n stämmer; 27 är utanför äldre cachad nyckelordning men verifierade live.
- 96/96 alias matchar sina livehämtade ägare; inga ägare saknas och ingen textskillnad hittades.
- Alla batchöversättningar är ifyllda, icke-plurala och platshållare matchar.
- Ingen ändring skickades eftersom granskningen inte motiverade en textändring. Statusflaggor kan inte sättas med tillgänglig API-token (403 `No permission to update translation status`).
