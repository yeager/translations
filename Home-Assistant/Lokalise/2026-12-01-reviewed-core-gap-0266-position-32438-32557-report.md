# Home Assistant Core – granskning 0266 (position 32 438–32 557)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster hämtade från Lokalise och jämförda med Core-källan `45570187c1096169efe67aad1dcf0890aef6f935`, historiska rapporter och svensk text. 100 direkta aktiva källmatchningar, 11 referenser och 9 äldre nycklar utan aktuell källväg.
- Alla 11 referenser matchar sina 9 liveägare på engelska och svenska.
- Alla poster fanns i tidigare rapporter. 30 svenska mål skiljde sig från historiska snapshots och granskades på nytt; textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 111 aktiva poster markerade verifierade i Lokalise (`is_unverified=false`) och kontrollästa via API. Nio utan källväg lämnades omarkerade.
- svlang: fem representativa texter 10/10. Hunspell flaggor: `Avfrågningsintervall`, `entity`, `name`, `settings`, `säkerhetskopieringsplatser.`, `v3.0.`. `Avfrågningsintervall` är belagt i svensk teknisk dokumentation och lades till som godkänd fackterm i hunspell-sv; 22/22 tester passerar. Övriga flaggor är nyckelord, platshållare eller tekniska format.
- TMX innehåller 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` får endast TMX-data; rapporten och evidensfilerna finns här i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes i spannet. Samtliga 111 aktiva texter verifierades och lästes tillbaka.

## 11 referenser kontrollerade mot ägare

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::sonarr::entity::sensor::upcoming::unit_of_measurement` | `component::sonarr::entity::sensor::queue::unit_of_measurement` | avsnitt | Match |
| `component::sonarr::entity::sensor::wanted::unit_of_measurement` | `component::sonarr::entity::sensor::queue::unit_of_measurement` | avsnitt | Match |
| `component::habitica::services::update_reward::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Match |
| `component::habitica::services::update_reward::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Match |
| `component::onkyo::config::error::empty_listening_mode_list` | `component::onkyo::options::error::empty_listening_mode_list` | Listan över lyssningslägen får inte vara tom | Match |
| `component::onkyo::config::step::configure_receiver::data::listening_modes` | `component::onkyo::options::step::init::data::listening_modes` | Lyssningslägen | Match |
| `component::onkyo::config::step::configure_receiver::data_description::listening_modes` | `component::onkyo::options::step::init::data_description::listening_modes` | Lista över lyssningslägen som stöds av receivern. | Match |
| `component::twinkly::entity::select::mode::state::off` | `common::state::off` | Av | Match |
| `component::smartthings::config::abort::already_configured` | `common::config_flow::abort::already_configured_account` | Kontot är redan konfigurerat | Match |
| `component::smartthings::config::abort::missing_configuration` | `common::config_flow::abort::oauth2_missing_configuration` | Komponenten har inte konfigurerats. Följ dokumentationen. | Match |
| `component::smartthings::config::error::already_configured` | `common::config_flow::abort::already_configured_account` | Kontot är redan konfigurerat | Match |

## 30 mål som ändrats sedan tidigare snapshots

| Fullständig nyckel | Äldre måltext(er) | Nuvarande granskad text | Kommentar |
|---|---|---|---|
| `component::homee::entity::number::down_slat_position::name` | Lamellernas nedre position / Nedre lamellläge | Lamellernas nedre position | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::motion_alarm_cancelation_delay::name` | Fördröjning av rörelselarm / Fördröjning för rörelselarm | Fördröjning för rörelselarm | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::open_window_detection_sensibility::name` | Känslighet för att upptäcka ett öppet fönster / Känslighet för öppet fönster | Känslighet för att upptäcka ett öppet fönster | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::polling_interval::name` | Avfrågningsintervall / Intervall för pollning | Avfrågningsintervall | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::shutter_slat_time::name` | Tid för lamellvridning / Varaktighet för lamellrotation | Tid för lamellvridning | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::slat_steps::name` | Antal lamellsteg / Lamellsteg | Antal lamellsteg | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::homee::entity::number::temperature_offset::name` | Temperaturförskjutning / Temperaturjustering | Temperaturjustering | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::openweathermap::exceptions::service_minute_forecast_mode::message` | Minutprognosen är bara tillgänglig om läget {name} är inställt på v3.0. / Minutprognosen är endast tillgänglig när {name}-läge är inställt på v3.0 | Minutprognosen är bara tillgänglig om läget {name} är inställt på v3.0. | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::openweathermap::services::get_minute_forecast::description` | Hämtar en minut-för-minutprognos för en timme. / Hämtar en väderprognos för varje minut under en timme. | Hämtar en väderprognos för varje minut under en timme. | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::backup::issues::automatic_backup_agents_unavailable::description` | Säkerhetskopieringsplatsen `{agent_id}` är inte tillgänglig men är fortfarande konfigurerad för automatiska säkerhetskopieringar.<br><br>Besök [konfigurationssidan för automatisk säkerhetskopiering]({backup_settings}) för att granska och uppdatera dina platser för säkerhetskopiering. Säkerhetskopior kommer inte att laddas upp till valda platser som inte är tillgängliga. / Säkerhetskopieringsplatsen `{agent_id}` är inte tillgänglig men är fortfarande konfigurerad för automatiska säkerhetskopior.<br><br>Besök [sidan för konfiguration av automatiska säkerhetskopior]({backup_settings}) för att granska och uppdatera dina säkerhetskopieringsplatser. Säkerhetskopior laddas inte upp till valda platser som inte är tillgängliga. | Säkerhetskopieringsplatsen `{agent_id}` är inte tillgänglig men är fortfarande konfigurerad för automatiska säkerhetskopior.<br><br>Besök [sidan för konfiguration av automatiska säkerhetskopior]({backup_settings}) för att granska och uppdatera dina säkerhetskopieringsplatser. Säkerhetskopior laddas inte upp till valda platser som inte är tillgängliga. | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::backup::issues::automatic_backup_agents_unavailable::title` | Platsen för säkerhetskopiering {agent_id} är inte tillgänglig / Säkerhetskopieringsplatsen {agent_id} är inte tillgänglig | Säkerhetskopieringsplatsen {agent_id} är inte tillgänglig | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::onkyo::exceptions::invalid_sound_mode::message` | Det går inte att välja ljudinställningen ”{invalid_sound_mode}” på enheten {entity_id}. / Det går inte att välja ljudläget ”{invalid_sound_mode}” för enheten {entity_id}. | Det går inte att välja ljudläget ”{invalid_sound_mode}” för enheten {entity_id}. | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::antifrost_temperature::name` | Antifrost temperatur / Frostskyddstemperatur | Frostskyddstemperatur | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::down_movement::name` | Nedåtrörelse / Rörelse nedåt | Rörelse nedåt | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::eco_temperature::name` | Temperatur eco-läge / Temperatur i eco-läge | Temperatur i eco-läge | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::medium_motion_detection_distance::name` | Detekteringsavstånd för medelstora rörelser / Medelavstånd för rörelsedetektering | Detekteringsavstånd för medelstora rörelser | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::medium_motion_detection_sensitivity::name` | Känslighet för medelstora rörelser / Medelhög känslighet för rörelsedetektering | Känslighet för medelstora rörelser | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::small_motion_detection_distance::name` | Detekteringsavstånd för små rörelser / Litet avstånd för rörelsedetektering | Detekteringsavstånd för små rörelser | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::small_motion_detection_sensitivity::name` | Känslighet för små rörelser / Liten känslighet för rörelsedetektering | Känslighet för små rörelser | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::static_detection_distance::name` | Avstånd för statisk detektering / Statiskt detekteringsavstånd | Avstånd för statisk detektering | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::static_detection_sensitivity::name` | Känslighet för statisk detektering / Statisk detekteringskänslighet | Känslighet för statisk detektering | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::up_movement::name` | Rörelse uppåt / Uppåtrörelse | Rörelse uppåt | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::number::valve_state_auto_shutdown::name` | Automatisk avstängning av ventilen / Ventiltillstånd auto-avstängning | Automatisk avstängning av ventilen | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::select::display_brightness::name` | Display ljusstyrka / Skärmens ljusstyrka | Skärmens ljusstyrka | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::sensor::average_light_intensity_20mins::name` | Genomsnittlig ljusintensitet de senaste 20 minuterna / Genomsnittlig ljusintensitet senaste 20 min | Genomsnittlig ljusintensitet de senaste 20 minuterna | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::sensor::last_watering_duration::name` | Senaste bevattningens varaktighet / Varaktighet för senaste bevattning | Senaste bevattningens varaktighet | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::switch::auto_clean::name` | Auto-rengöring / Automatisk rengöring | Automatisk rengöring | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::switch::boost_heating::name` | Boosta uppvärmningen / Forcerad uppvärmning | Forcerad uppvärmning | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::zha::entity::switch::touch_control::name` | Pekstyrning / Touch-kontroll | Pekstyrning | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |
| `component::smartthings::config::abort::oauth_error` | Ogiltiga tokendata mottogs. | Ogiltiga data för åtkomsttoken mottogs. | Kontrollerad mot aktuell engelska källa och integrationens sammanhang; behålls. |

## 9 äldre nycklar utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::govee_light_local::entity::light::govee_light::state_attributes::effect::state::snowflake` | Snowflake | Snöflinga | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::home_connect::entity::sensor::current_cavity_temperature::name` | Current cavity temperature | Aktuell temperatur i hålrummet | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::authorize_url_timeout` | Timeout while generating an authorization URL. | Tidsgränsen överskreds vid generering av en auktoriserings-URL. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::no_url_available` | No URL available. For information about this error, [check the help section]({docs_url}) | Ingen webbadress är tillgänglig. [Se hjälpavsnittet]({docs_url}) för information om det här felet. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::oauth_error` | Received invalid token data. | Ogiltiga data för åtkomsttoken mottogs. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::oauth_failed` | Error while obtaining access token. | Fel vid hämtning av åtkomsttoken. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::oauth_timeout` | Timeout while resolving the OAuth token. | Tidsgränsen överskreds när OAuth-token hämtades. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::oauth_unauthorized` | OAuth authorization error while obtaining access token. | OAuth-auktoriseringsfel vid hämtning av åtkomsttoken. | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |
| `component::smartthings::config::step::pick_implementation::title` | Pick authentication method | Välj autentiseringsmetod | Ingen aktiv källväg i aktuell Core-revision; tidigare dokumenterad, lämnas utanför verifierad TM. |

## Fortsättning

Nästa råposition: **32 558**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
