# Home Assistant Core – radgranskning, batch 0347

Datum: 2026-12-02. Källrevision: `00db2678f915838201aa13d5d2df879b032e4dbb`. Omfattning: 120 första nycklarna utan granskningsspår efter att även äldre rapporter direkt under `Home-Assistant/` inkluderats.

**Utfall:** 120/120 poster hämtade live och granskade; 95 alias jämförda med 52 ägarnycklar (alla engelska/svenska värden matchade); 25 vanliga källrader granskade direkt. En översättning korrigerades och lästes tillbaka. Inga tomma mål eller pluralposter. En tidigare overifierad AnyList-rad har nu rätt text men API:t nekar uppdatering av statusflaggor (403: saknar behörighet att ändra översättningsstatus); den är dokumenterad som lokalt verifierad och kan inte markeras granskad i Lokalise med denna token. Ingen osparad översättning återstår.

## Radgranskning

| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Förslag/resultat | Kommentar |
|---|---|---|---|
| `common::config_flow::abort::webhook_not_internet_accessible` | Your Home Assistant instance needs to be accessible from the internet to receive webhook messages. | Din Home Assistant-instans måste vara tillgänglig från internet för att ta emot webhook-meddelanden. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::accuweather::entity::sensor::grass_pollen::state_attributes::level::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::grass_pollen::state_attributes::level::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::mold_pollen::state_attributes::level::name` | Level | Nivå | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::mold_pollen::state_attributes::level::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::mold_pollen::state_attributes::level::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::mold_pollen::state_attributes::level::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::ragweed_pollen::state_attributes::level::name` | Level | Nivå | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::ragweed_pollen::state_attributes::level::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::ragweed_pollen::state_attributes::level::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::ragweed_pollen::state_attributes::level::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::tree_pollen::state_attributes::level::name` | Level | Nivå | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::tree_pollen::state_attributes::level::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::tree_pollen::state_attributes::level::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::tree_pollen::state_attributes::level::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::uv_index::state_attributes::level::name` | Level | Nivå | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::uv_index::state_attributes::level::state::high` | High | Hög | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::uv_index::state_attributes::level::state::low` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::accuweather::entity::sensor::uv_index::state_attributes::level::state::moderate` | Moderate | Måttlig | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airly::config::abort::wrong_location` | No Airly measuring stations in this area. | Det finns inga Airly-mätstationer i det här området. | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airnow::entity::sensor::o3::name` | Ozone | Ozon | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::co` | Carbon monoxide | Kolmonoxid | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::n2` | Nitrogen dioxide | Kvävedioxid | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::o3` | Ozone | Ozon | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::p1` | PM10 | PM10 | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::p2` | PM2.5 | PM2,5 | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual::entity::sensor::pollutant_label::state::s2` | Sulphur dioxide | Svaveldioxid | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::step::reauth_confirm::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::step::reauth_confirm::description` | The password can be retrieved from the AirVisual Pro's UI. | Lösenordet finns i användargränssnittet för AirVisual Pro. | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::step::user::data::ip_address` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airvisual_pro::config::step::user::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::name` | Mode | Läge | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::airzone::entity::select::modes::state::cool` | Cool | Kyla | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::state::dry` | Dry | Avfukta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::state::fan` | Fan only | Endast fläkt | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::state::heat` | Heat | Värme | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::state::heat_cool` | Heat/Cool | Värme/Kyla | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::select::modes::state::stop` | Stop | Stopp | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::airzone::entity::select::sleep_times::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone::entity::sensor::outdoor_temperature::name` | Outdoor temperature | Utomhustemperatur | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::airzone::entity::sensor::return_temperature::name` | Return temperature | Returtemperatur | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::airzone_cloud::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone_cloud::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone_cloud::config::step::user::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::airzone_cloud::config::step::user::data::username` | Username | Användarnamn | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::alarm_control_panel::entity_component::_::name` | Alarm control panel | Larmkontrollpanel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::alert::entity_component::_::name` | Alert | Varning | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::alert::entity_component::_::state::idle` | Idle | Inaktiv | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::alert::entity_component::_::state::on` | Active | Aktiv | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::alpha_bidet_infrared::config::abort::no_infrared_emitters` | No infrared emitter entities found. Please set up an infrared device first. | Inga entiteter för infraröda sändare hittades. Konfigurera först en infraröd enhet. | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::step::pair::data::pin` | PIN code | PIN-kod | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::config::step::user::data::host` | Host | Värd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::androidtv_remote::selector::apps::options::add_new` | Add new | Lägg till ny | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::anova::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::anova::config::error::unknown` | Unexpected error | Oväntat fel | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::anova::config::step::confirm::description` | Do you want to start setup? | Vill du starta installationen? | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::anova::config::step::user::data::password` | Password | Lösenord | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::anova::config::step::user::data::username` | Email | E-post | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::anova::entity::sensor::mode::name` | Mode | Läge | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::any_list::config::step::reauth_confirm::description` | Enter your AnyList account email address and password. If the email address has changed from {email}, enter the new one. | Ange e-postadress och lösenord för ditt AnyList-konto. Om e-postadressen har ändrats från {email} anger du den nya. | Ange e-postadress och lösenord för ditt AnyList-konto. Om e-postadressen har ändrats från {email} anger du den nya. | Rättad: tidigare text utelämnade e-postadressen och använde {email} som lösenord. Ny text bevarar instruktionen och platshållaren. |
| `component::apcupsd::config::abort::wrong_apcupsd_daemon` | The reconfigured APC UPS Daemon is not the same as the one already configured. | Den omkonfigurerade APC UPS-demonen är inte samma som den som redan är konfigurerad. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::aquacell::config::step::user::data::brand` | Brand | Varumärke | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::entity_component::_::state::processing` | Processing | Bearbetar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::entity_component::_::state::responding` | Responding | Svarar | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::services::announce::description` | Lets an Assist satellite announce a message. | Låter en Assist-satellit spela upp ett meddelande. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::services::announce::fields::media_id::description` | The media ID to announce instead of using text-to-speech. | Det media-ID som ska spelas upp i stället för att använda text-till-tal. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::services::announce::fields::media_id::name` | Media ID | Media-ID | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::services::announce::fields::message::description` | The message to announce. | Det meddelande som ska spelas upp. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::assist_satellite::services::announce::fields::message::name` | Message | Meddelande | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::asuswrt::entity::sensor::cpu_usage::name` | CPU usage | Processoranvändning | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::asuswrt::entity::sensor::last_boot::name` | Last boot | Senaste uppstart | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::asuswrt::entity::sensor::memory_free::name` | Memory free | Ledigt minne | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::asuswrt::entity::sensor::memory_usage::name` | Memory usage | Minnesanvändning | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::asuswrt::entity::sensor::memory_used::name` | Memory used | Använt minne | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::august::issues::yale_brand_migration::description` | Add the [Yale integration]({migrate_url}), and remove the August integration as soon as possible to avoid an interruption in service. The Yale Home brand will stop working with the August integration soon and will be removed in a future release. | Lägg till [Yale-integrationen]({migrate_url}) och ta bort August-integrationen så snart som möjligt för att undvika avbrott i tjänsten. Yale Home slutar snart fungera med August-integrationen, som tas bort i en kommande version. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::august::issues::yale_brand_migration::title` | Yale Home has a new integration | Yale Home har fått en ny integration | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::aurora::config::abort::already_configured` | Service is already configured | Tjänsten är redan konfigurerad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::automation::entity_component::_::name` | Automation | Automatisering | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::automation::entity_component::_::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::automation::entity_component::_::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::axis::config::step::user::data_description::port` | Leave empty to use 80 for HTTP or 443 for HTTPS. | Lämna tomt för att använda 80 för HTTP eller 443 för HTTPS. | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::azure_devops::entity::sensor::work_item_count::name` | {item_type} {item_state} work items | {item_type} {item_state} arbetsuppgifter | — | Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls. |
| `component::baf::entity::sensor::ip_address::name` | IP address | IP-adress | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::_::name` | Binary sensor | Binärsensor | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::_::state::off` | Off | Av | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::_::state::on` | On | På | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::battery::state::off` | Normal | Normal | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::battery::state::on` | Low | Låg | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::battery_charging::state::on` | Charging | Laddar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::carbon_monoxide::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::carbon_monoxide::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::cold::state::off` | Normal | Normal | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::connectivity::state::off` | Disconnected | Frånkopplad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::connectivity::state::on` | Connected | Ansluten | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::door::state::off` | Closed | Stängd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::door::state::on` | Open | Öppen | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::garage_door::state::off` | Closed | Stängd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::garage_door::state::on` | Open | Öppen | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::heat::state::off` | Normal | Normal | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::lock::state::off` | Locked | Låst | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::lock::state::on` | Unlocked | Olåst | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::motion::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::motion::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::occupancy::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::occupancy::state::on` | Detected | Detekterad | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::opening::state::off` | Closed | Stängd | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::opening::state::on` | Open | Öppen | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::presence::state::off` | Away | Borta | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::presence::state::on` | Home | Hemma | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |
| `component::binary_sensor::entity_component::smoke::state::off` | Clear | Klar | — | Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer. |

## API-verifiering

- Samtliga 120 nycklar och språkposter finns i Lokalise; nyckelnamn och ID:n matchar.
- Den enda ändringen sparades via PUT och lästes tillbaka via GET; `{email}` finns kvar exakt.
- Samtliga 95 referensalias matchar sina 52 live-hämtade ägare på engelska och svenska.
- `is_reviewed`/`is_unverified` kunde inte ändras: API:t svarade 403 `No permission to update translation status`. Själva textuppdatering fungerar.
- Fyra poster saknades i den gamla lokala nyckelordningen men identifierades med live-API; ingen nyckel hoppades över.
