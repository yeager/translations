# Home Assistant Core – radgranskning, batch 0350

Datum: 2026-12-02. Källrevision: `00db2678f915838201aa13d5d2df879b032e4dbb`. Omfattning: 120 första aktuella Core-nycklarna utan tidigare granskningsspår efter strikt täckningskontroll.

**Utfall:** 120/120 poster hämtade live och granskade: 59 direkta källrader och 61 referensalias jämförda med 27 ägarnycklar. Alla alias matchar engelsk källtext och svensk måltext. En felaktig FireServiceRota-etikett ändrades från `Incidenthantering` till `Svar på larm`; omkopplaren skickar svaren bekräfta/avböj. Ändringen sparades och lästes tillbaka. Inga tomma mål, pluralrader, ID-/namnavvikelser eller platshållarmismatchar.

## Radgranskning

| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Förslag/resultat | Kommentar |
|---|---|---|---|
| `component::fan::entity_component::_::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fan::entity_component::_::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fan::entity_component::_::state_attributes::oscillating::state::false` | No | Nej | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fan::entity_component::_::state_attributes::oscillating::state::true` | Yes | Ja | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fireservicerota::entity::binary_sensor::duty::name` | Duty | Tjänstgöring | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fireservicerota::entity::sensor::incidents::name` | Incidents | Incidenter | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fireservicerota::entity::switch::incident_response::name` | Incident response | Incidenthantering | Svar på larm | The switch sends an acknowledge response when turned on and a reject response when turned off. |
| `component::fivem::entity::binary_sensor::status::name` | Status | Status | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fivem::entity::sensor::max_players::name` | Players max | Max antal spelare | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fivem::entity::sensor::online_players::name` | Players online | Spelare online | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fivem::entity::sensor::resources::name` | Resources | Resurser | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::binary_sensor::pending_system_alerts::name` | Pending system alerts | Väntande systemvarningar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::binary_sensor::water_detected::name` | Water detected | Vatten upptäckt | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::sensor::current_flow_rate::name` | Water flow rate | Vattenflöde | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::sensor::current_system_mode::name` | Current system mode | Aktuellt systemläge | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::sensor::daily_consumption::name` | Today's water usage | Dagens vattenförbrukning | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::sensor::water_pressure::name` | Water pressure | Vattentryck | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::sensor::water_temperature::name` | Water temperature | Vattentemperatur | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flo::entity::switch::shutoff_valve::name` | Shutoff valve | Avstängningsventil | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flow_it::entity::binary_sensor::service::name` | Service required | Underhåll krävs | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::binary_sensor::flow::name` | High flow | Högt flöde | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::binary_sensor::leak::name` | Leak detected | Läckage upptäckt | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::sensor::last_24_hrs::name` | 24 hours | 24 timmar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::sensor::last_30_days::name` | 30 days | 30 dagar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::sensor::last_60_min::name` | 60 minutes | 60 minuter | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::sensor::today::name` | Current day | I dag | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::flume::entity::sensor::week_to_date::name` | Current week | Denna vecka | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fressnapf_tracker::config::step::sms::data::phone_number` | Phone number | Telefonnummer | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fressnapf_tracker::config::step::sms::data_description::phone_number` | Enter your phone number in international format (e.g., +4917612345678). | Ange ditt telefonnummer i internationellt format (t.ex. +46701234567). | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fritz::config::step::confirm::data::ssl` | Uses an SSL certificate | Använder ett SSL-certifikat | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fritz::entity::sensor::connection_type::name` | WAN access type | Typ av WAN-anslutning | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fronius::entity::sensor::temperature_cell::name` | Temperature | Temperatur | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::abort::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::abort::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::step::device_config::data::pin` | PIN code | PIN-kod | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::step::user::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::frontier_silicon::config::step::user::data::port` | Port | Port | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::step::reauth_confirm::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::step::reauth_confirm::description` | Please re-enter the password for {username}: | Ange lösenordet för {username} igen: | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fujitsu_fglair::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::step::user::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::step::user::data::username` | Username | Användarnamn | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fujitsu_fglair::config::step::user::title` | Enter your FGLair credentials | Ange inloggningsuppgifter för FGLair | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::config::step::discovery_confirm::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::fully_kiosk::entity::sensor::ram_free_memory::name` | Free memory | Ledigt minne | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::sensor::ram_total_memory::name` | Total memory | Totalt minne | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::sensor::screen_orientation::name` | Screen orientation | Skärmorientering | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::switch::kiosk::name` | Kiosk lock | Kiosklås | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::switch::maintenance::name` | Maintenance mode | Underhållsläge | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::switch::motion_detection::name` | Motion detection | Rörelsedetektering | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::switch::screen_on::name` | Screen | Skärm | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::fully_kiosk::entity::switch::screensaver::name` | Screensaver | Skärmsläckare | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::generic::title` | Generic Camera | Generisk kamera | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::geocaching::entity::sensor::awarded_favorite_points::name` | Awarded favorite points | Tilldelade favoritpoäng | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::geocaching::entity::sensor::favorite_points::name` | Favorite points | Favoritpoäng | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::geocaching::entity::sensor::find_count::name` | Total finds | Totalt antal hittade cacher | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::geocaching::entity::sensor::hide_count::name` | Total hides | Totalt antal gömda cacher | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::geocaching::entity::sensor::souvenir_count::name` | Total souvenirs | Souvenirer totalt | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::gios::entity::sensor::aqi::name` | Air quality index | Luftkvalitetsindex | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::bad` | Bad | Dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::good` | Good | Bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::sufficient` | Sufficient | Tillräcklig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::very_bad` | Very bad | Mycket dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::no2_index::state::very_good` | Very good | Mycket bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::bad` | Bad | Dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::good` | Good | Bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::sufficient` | Sufficient | Tillräcklig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::very_bad` | Very bad | Mycket dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::o3_index::state::very_good` | Very good | Mycket bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::bad` | Bad | Dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::good` | Good | Bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::sufficient` | Sufficient | Tillräcklig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::very_bad` | Very bad | Mycket dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm10_index::state::very_good` | Very good | Mycket bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::bad` | Bad | Dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::good` | Good | Bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::sufficient` | Sufficient | Tillräcklig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::very_bad` | Very bad | Mycket dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::pm25_index::state::very_good` | Very good | Mycket bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::bad` | Bad | Dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::good` | Good | Bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::sufficient` | Sufficient | Tillräcklig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::very_bad` | Very bad | Mycket dålig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::gios::entity::sensor::so2_index::state::very_good` | Very good | Mycket bra | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::github::entity::sensor::discussions_count::name` | Discussions | Diskussioner | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::forks_count::name` | Forks | Förgreningar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::issues_count::name` | Issues | Ärenden | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_commit::name` | Latest commit | Senaste incheckningen | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_discussion::name` | Latest discussion | Senaste diskussionen | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_issue::name` | Latest issue | Senaste ärendet | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_pull_request::name` | Latest pull request | Senaste pull-begäran | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_release::name` | Latest release | Senaste versionen | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::latest_tag::name` | Latest tag | Senaste taggen | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::pulls_count::name` | Pull requests | Pull-begäranden | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::stargazers_count::name` | Stars | Stjärnor | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::github::entity::sensor::subscribers_count::name` | Watchers | Prenumeranter | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::google::exceptions::invalid_calendar_config::message` | Configuration error in {file} | Konfigurationsfel i {file} | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::google_assistant::exceptions::restart_required::message` | Changing `{option}` requires a restart of Home Assistant. | Om `{option}` ändras måste Home Assistant startas om. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::google_assistant::services::reload::description` | Reloads the Google Home configuration from YAML and asks Google to sync the devices. | Läser in Google Home-konfigurationen från YAML på nytt och ber Google att synkronisera enheterna. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::google_assistant_sdk::config::abort::already_configured` | Account is already configured | Kontot är redan konfigurerat | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::google_assistant_sdk::config::abort::missing_configuration` | The component is not configured. Please follow the documentation. | Komponenten har inte konfigurerats. Följ dokumentationen. | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::google_assistant_sdk::config::create_entry::default` | Successfully authenticated | Autentisering lyckades | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::google_assistant_sdk::config::step::pick_implementation::title` | Pick authentication method | Välj autentiseringsmetod | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::google_assistant_sdk::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::google_cloud::options::step::init::data::stt_model` | Speech-to-text model | Tal-till-text-modell | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::google_cloud::options::step::init::data::text_type` | Default text type | Förvald texttyp | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |

## Verktygsuppdatering

Hunspell-SV fick de saknade produkt-/nätverkstermerna `FGLair`, `WAN`, `WAN-anslutning` samt föregående batchers namn och `radaropacitet`. Båda ordböckerna accepterar regressionstesterna; 22/22 tester passerade. Ingen paketrelease gjordes.

## Kontroll

- 120/120 Lokalise-ID:n och nyckelnamn stämmer; poster som saknades i äldre lokal nyckelordning verifierades via API.
- 61/61 referensalias matchar sina livehämtade ägare; inga ägare saknas.
- Alla batchöversättningar är ifyllda, icke-plurala och platshållare matchar.
- En rättelse sparades och återlästes. Lokalise-statusflaggan kan inte ändras med denna token (403 `No permission to update translation status`).
