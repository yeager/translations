# Home Assistant Core – granskning 26 318–26 437

Granskningen gjordes 2026-11-30 mot Home Assistant Core-revision `45570187c1096169efe67aad1dcf0890aef6f935`, Lokalise-projekt `130246255a974bd3b5e8a1.51616605` och indexversionen med 77 854 nycklar. Tidigare rapporter och aktuell Core-källtext kontrollerades före beslut.

## Resultat

- 120 positioner granskade: 89 direkta källmatchningar, 20 referensanvändningar och 11 historiska poster utan aktuell källväg.
- 84 direkta strängar saknade tidigare granskningsspår; de fem övriga direkta posterna fanns redan dokumenterade.
- 47 direkta översättningar korrigerades och lästes tillbaka från Lokalise API; 37 nya direkta poster granskades utan ändring.
- Alla 20 referenser matchar live på engelska och svenska, för 14 unika ägare.
- Alla 11 historiska rader fanns redan dokumenterade. Åtta har 29 live-verifierade exakta engelsk/svenska motsvarighetspar; tre saknar exakt aktuell motsvarighet och kräver uppföljning.
- Tomma svenska mål: 0. Pluralposter: 0. Platshållaravvikelser: 0. Källmismatchar: 0.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd. Hunspell flaggade endast produktnamn och kod-/URL-delar (`Cambridge Audio`, `GPIO`, `SABnzbd`, `Storm Watch` och platshållardelar).
- Reviewed-flaggan kan inte sättas med Lokalise-kontots nuvarande `review: 0`-behörighet; textvärdena sparades separat och API-lästes tillbaka.

## Ändringar

| Position | Fullständig nyckel | Befintlig text | Sparad svensk text | Skäl |
|---:|---|---|---|---|
| 26318 | `component::squeezebox::entity::sensor::info_total_duration::name` | Total varaktighet | Total speltid | Sensorn summerar katalogens speltid; ”speltid” är en naturlig svensk term för ljudinnehållets längd. |
| 26322 | `component::squeezebox::entity::sensor::other_player_count::name` | Antal spelare utanför tjänst | Antal spelare utanför tjänsten | Home Assistant beskriver detta som antalet spelare som inte finns på den aktuella LMS-tjänsten; lägger till den saknade bestämda formen. |
| 26327 | `component::cambridge_audio::config::error::cannot_connect` | Misslyckades med att ansluta till Cambridge Audio-enheten. Kontrollera att enheten är påslagen och ansluten till nätverket. Försök att starta om enheten om den inte ansluter. | Det gick inte att ansluta till Cambridge Audio-enheten. Kontrollera att den är påslagen och ansluten till nätverket. Om den ändå inte ansluter kan du stänga av och slå på den igen. | Rättar direktöversättningen ”Misslyckades med att ansluta” och gör återställningsinstruktionen tydlig. |
| 26331 | `component::cambridge_audio::config::step::user::data_description::host` | Värdnamnet eller IP-adressen för Cambridge Audio Streamer. | Värdnamnet eller IP-adressen till nätverksspelaren från Cambridge Audio. | Översätter enhetstypen streamer med den etablerade svenska termen nätverksspelare och undviker en svårgenitiverad produktbenämning. |
| 26332 | `component::cambridge_audio::config::step::user::description` | Ställ in din Cambridge Audio Streamer så att den integreras med Home Assistant. | Konfigurera nätverksspelaren från Cambridge Audio för användning med Home Assistant. | Översätter enhetstypen streamer och undviker en svårgenitiverad produktbenämning. |
| 26333 | `component::opentherm_gw::entity::select::gpio_mode_n::name` | GPIO {gpio_id} läge | GPIO-läge {gpio_id} | Rättar ordföljden och sammansätter gränssnittsnamnet med läge. |
| 26343 | `component::sabnzbd::config::step::user::data_description::url` | Den fullständiga URL-adressen, inklusive port, för SABnzbd-servern. Exempel: `{sabnzbd_full_url_local}` eller `{sabnzbd_full_url_addon}` om du använder appen för Home Assistant. | Den fullständiga webbadressen, inklusive portnumret, till SABnzbd-servern. Exempel: `{sabnzbd_full_url_local}` eller `{sabnzbd_full_url_addon}` om du använder SABnzbd-appen för Home Assistant. | Tar bort redundansen i URL-adressen och återger adressens port tydligare. |
| 26344 | `component::opentherm_gw::entity::select::led_mode_n::name` | Lysdiod {led_id} läge | LED-läge {led_id} | Rättar ordföljden och bevarar den etablerade beteckningen LED. |
| 26345 | `component::opentherm_gw::entity::select::led_mode_n::state::boiler_maintenance_required` | Underhåll av värmepannan krävs | Underhåll av pannan krävs | Använder den kortare och naturligare termen panna. |
| 26346 | `component::opentherm_gw::entity::select::led_mode_n::state::boiler_traffic` | Trafik på värmepannans gränssnitt | Kommunikation via pannans gränssnitt | Trafik avser här meddelanden på gränssnittet, inte vägtrafik. |
| 26347 | `component::opentherm_gw::entity::select::led_mode_n::state::central_heating_on` | Centralvärme är på | Centralvärmen är på | Lägger till bestämd form för den naturliga svenska statusfrasen. |
| 26348 | `component::opentherm_gw::entity::select::led_mode_n::state::comfort_mode_on` | Komfortläge är på | Komfortläget är aktiverat | Gör tillståndet idiomatiskt och tydligt. |
| 26349 | `component::opentherm_gw::entity::select::led_mode_n::state::flame_on` | Värmepannans låga är tänd | Pannans låga är tänd | Rättar bestämd form och gör statusen naturlig. |
| 26350 | `component::opentherm_gw::entity::select::led_mode_n::state::hot_water_on` | Varmvatten är på | Varmvattnet är på | Lägger till bestämd form i statusfrasen. |
| 26352 | `component::opentherm_gw::entity::select::led_mode_n::state::receive_any` | Mottagning på alla gränssnitt | Mottagning på valfritt gränssnitt | Återger any som valfritt; ”alla” betyder all interfaces och ändrar innebörden. |
| 26353 | `component::opentherm_gw::entity::select::led_mode_n::state::setpoint_override_active` | Åsidosättande av börvärdet är aktivt | Börvärdet åsidosätts | Ersätter det tunga substantivet åsidosättande med en tydlig statusfras. |
| 26355 | `component::opentherm_gw::entity::select::led_mode_n::state::transmit_any` | Sändning på alla gränssnitt | Sändning på valfritt gränssnitt | Återger any som valfritt; ”alla” betyder all interfaces och ändrar innebörden. |
| 26356 | `component::opentherm_gw::entity::select::led_mode_n::state::transmit_error_detected` | Sändningsfel upptäckt | Sändningsfel har upptäckts | Gör statusen till en idiomatisk svensk passivfras. |
| 26360 | `component::linkplay::services::play_preset::fields::preset_number::name` | Preset-nummer | Förinställningsnummer | Översätter preset till svenska och använder sammansättning utan engelsk bindestrecksform. |
| 26361 | `component::linkplay::services::play_preset::name` | Spela preset | Spela upp förinställning | Översätter preset till svenska och behåller tjänstens imperativ. |
| 26375 | `component::monarch_money::config::error::bad_mfa` | Din kod var ogiltig, försök igen eller använd en återställningstoken. | Koden är ogiltig. Försök igen eller använd en återställningstoken. | Delar upp den kommaseparerade meningen och gör instruktionen idiomatisk. |
| 26382 | `component::monarch_money::config::step::user::description` | Ange din e-post och ditt lösenord för Monarch Money, om så krävs kommer du också att bli ombedd att ange din MFA-kod. | Ange e-postadressen och lösenordet för Monarch Money. Om multifaktorautentisering krävs blir du också ombedd att ange din MFA-kod. | Rättar satsfogningen och gör MFA-villkoret tydligt. |
| 26383 | `component::monarch_money::entity::sensor::age::name` | Ålder på data | Dataålder | Gör sensorens ålder av mätvärdena till en kort svensk etikett. |
| 26384 | `component::monarch_money::entity::sensor::balance::name` | Balans | Saldo | Använder den etablerade ekonomiska termen i stället för det vaga balans. |
| 26385 | `component::monarch_money::entity::sensor::savings::name` | Besparingar hittills i år | Sparande hittills i år | Gör den ekonomiska sensoretiketten naturlig. |
| 26386 | `component::monarch_money::entity::sensor::savings_rate::name` | Besparingsgrad | Sparkvot | Använder den etablerade svenska termen för savings rate. |
| 26387 | `component::monarch_money::entity::sensor::sum_expense::name` | Kostnader hittills i år | Utgifter hittills i år | Utgifter är den naturliga beteckningen för ackumulerade expenses. |
| 26388 | `component::monarch_money::entity::sensor::sum_income::name` | Intäkter hittills i år | Inkomster hittills i år | Använder den etablerade svenska pluralformen för intäkter under perioden. |
| 26390 | `component::totalconnect::exceptions::invalid_pin::message` | Felaktig kod inmatad | Fel kod har angetts. | Översätter hela felhändelsen till en idiomatisk svensk mening. |
| 26396 | `component::lg_thinq::entity::binary_sensor::one_touch_filter::name` | Friskluftfilter | Friskluftsfilter | Rättar den svenska sammansättningen. |
| 26398 | `component::lg_thinq::entity::binary_sensor::signal_level::name` | Ljud från klocka | Dörrklocksljud | Återger chime som dörrklocka, inte en allmän klocka. |
| 26406 | `component::smlight::entity::sensor::firmware_channel::name` | Firmware-kanal | Uppdateringskanal | Använder en begriplig svensk etikett för kanal för fast programvara. |
| 26407 | `component::smlight::entity::sensor::firmware_channel::state::dev` | Utveckling | Utvecklingsversion | Beskriver den valda programvarukanalen som en version. |
| 26408 | `component::smlight::entity::sensor::firmware_channel::state::release` | Stabil | Stabil version | Beskriver den valda stabila programvarukanalen tydligt. |
| 26416 | `component::tesla_fleet::entity::switch::climate_state_auto_seat_climate_left::name` | Automatisk sätesklimat vänster | Automatisk klimatisering av vänster säte | Rättar ordföljden och klargör vilket säte som avses. |
| 26417 | `component::tesla_fleet::entity::switch::climate_state_auto_seat_climate_right::name` | Automatisk sätesklimat höger | Automatisk klimatisering av höger säte | Rättar ordföljden och klargör vilket säte som avses. |
| 26418 | `component::tesla_fleet::entity::switch::climate_state_auto_steering_wheel_heat::name` | Automatisk rattvärmare | Automatisk rattvärme | Översätter heater som uppvärmning, inte som en separat värmare. |
| 26421 | `component::tesla_fleet::entity::switch::user_settings_storm_mode_enabled::name` | Stormvakt | Storm Watch | Bevarar Teslas officiella namn på Powerwall-funktionen. |
| 26423 | `component::tesla_fleet::entity::switch::vehicle_state_valet_mode::name` | Läge för betjänt | Betjäningsläge | Ersätter den onaturliga frasen Läge för betjänt med svensk fordons- och parkeringsservice-terminologi. |
| 26424 | `component::tesla_fleet::exceptions::missing_scope_energy_cmds::message` | Omfattning saknas för energikommandon. | Behörighet för energikommandon saknas. | OAuth-scope är här en behörighet, inte en geografisk eller ämnesmässig omfattning. |
| 26425 | `component::tesla_fleet::exceptions::missing_scope_vehicle_charging_cmds::message` | Omfattning saknas för fordonsladdningskommandon. | Behörighet för fordonsladdningskommandon saknas. | OAuth-scope är här en behörighet; rättar även den svenska ordföljden. |
| 26426 | `component::tesla_fleet::exceptions::missing_scope_vehicle_cmds::message` | Omfattning för fordonskommandon saknas. | Behörighet för fordonskommandon saknas. | OAuth-scope är här en behörighet, inte en omfattning. |
| 26431 | `component::template::config::step::alarm_control_panel::data::arm_away` | Åtgärder vid pålarmning av bortaläge | Åtgärder när larmläget Borta aktiveras | Gör villkoret begripligt och bevarar namnet på larmets läge. |
| 26432 | `component::template::config::step::alarm_control_panel::data::arm_custom_bypass` | Åtgärder vid pålarmning med anpassad förbikoppling | Åtgärder när ett anpassat larm med förbikoppling aktiveras | Återger arm som aktivering och gör bypass-läget begripligt. |
| 26433 | `component::template::config::step::alarm_control_panel::data::arm_home` | Åtgärder vid pålarmning av hemmaläge | Åtgärder när larmläget Hemma aktiveras | Gör villkoret begripligt och bevarar namnet på larmets läge. |
| 26434 | `component::template::config::step::alarm_control_panel::data::arm_night` | Åtgärder vid pålarmning av nattläge | Åtgärder när larmläget Natt aktiveras | Gör villkoret begripligt och bevarar namnet på larmets läge. |
| 26435 | `component::template::config::step::alarm_control_panel::data::arm_vacation` | Åtgärder vid pålarmning av semesterläge | Åtgärder när semesterläget aktiveras | Gör villkoret begripligt utan den tunga substantivbildningen pålarmning. |

## Referenser

- `component::cambridge_audio::config::abort::already_configured` → `common::config_flow::abort::already_configured_device`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::cambridge_audio::config::abort::cannot_connect` → `common::config_flow::error::cannot_connect`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::cambridge_audio::config::step::user::data::host` → `common::config_flow::data::host`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::opentherm_gw::entity::select::gpio_mode_n::state::away` → `common::state::not_home`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::opentherm_gw::entity::select::gpio_mode_n::state::home` → `common::state::home`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::template::config::step::number::data::unit_of_measurement` → `component::template::common::unit_of_measurement`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::triggercmd::config::abort::already_configured` → `common::config_flow::abort::already_configured_device`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::triggercmd::config::error::cannot_connect` → `common::config_flow::error::cannot_connect`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::triggercmd::config::error::invalid_auth` → `common::config_flow::error::invalid_auth`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::triggercmd::config::error::unknown` → `common::config_flow::error::unknown`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::triggercmd::config::step::user::data::token` → `common::config_flow::data::access_token`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::monarch_money::config::abort::already_configured` → `common::config_flow::abort::already_configured_device`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::monarch_money::config::error::invalid_auth` → `common::config_flow::error::invalid_auth`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::monarch_money::config::step::user::data::email` → `common::config_flow::data::email`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::monarch_money::config::step::user::data::password` → `common::config_flow::data::password`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::lg_thinq::entity::binary_sensor::operation_mode::name` → `component::binary_sensor::entity_component::power::name`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::nice_go::config::step::reauth_confirm::data::email` → `common::config_flow::data::email`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::nice_go::config::step::reauth_confirm::data::password` → `common::config_flow::data::password`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::nice_go::config::step::reauth_confirm::title` → `common::config_flow::title::reauth`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.
- `component::template::config::step::alarm_control_panel::data::code_format` → `component::template::common::code_format`: EN/SV överensstämmer enligt live-hämtning från Lokalise API.

## Historiska nycklar utan aktuell källväg

- `component::duke_energy::config::abort::already_configured`: live-verifierade motsvarigheter: `common::config_flow::abort::already_configured_device`.
- `component::duke_energy::config::error::cannot_connect`: live-verifierade motsvarigheter: `common::config_flow::error::cannot_connect`.
- `component::duke_energy::config::error::invalid_auth`: live-verifierade motsvarigheter: `component::poolsense::exceptions::invalid_auth::message`, `component::wallbox::exceptions::invalid_auth::message`, `common::config_flow::error::invalid_auth`.
- `component::duke_energy::config::error::unknown`: live-verifierade motsvarigheter: `component::husqvarna_automower::entity::sensor::error::state::unexpected_error`, `component::earn_e_p1::config::abort::unknown`, `common::config_flow::error::unknown`.
- `component::duke_energy::config::step::user::data::password`: live-verifierade motsvarigheter: `component::switchbot::services::add_password::fields::password::name`, `component::telegram_bot::selector::media::fields::password`, `common::config_flow::data::password`.
- `component::duke_energy::config::step::user::data::username`: live-verifierade motsvarigheter: `component::mastodon::entity::sensor::username::name`, `component::telegram_bot::selector::media::fields::username`, `component::music_assistant::services::get_library::fields::username::name`, `component::music_assistant::services::play_media::fields::username::name`, `component::music_assistant::services::search::fields::username::name`, `common::config_flow::data::username`.
- `component::monarch_money::config::step::user::data::mfa_secret`: uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::flipr::issues::duplicate_config::description`: uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::flipr::issues::duplicate_config::title`: uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::bsblan::entity::sensor::current_temperature::name`: live-verifierade motsvarigheter: `component::hotspring::entity::sensor::current_temperature::name`, `component::vesync::entity::sensor::current_temp::name`, `component::knx::config_panel::entities::create::climate::knx::ga_temperature_current::label`, `component::whirlpool::entity::sensor::oven_current_temperature::name`, `component::climate::entity_component::_::state_attributes::current_temperature::name`, `component::tibber::entity::sensor::temp_current::name`, `component::tuya::entity::sensor::current_temperature::name`, `component::electrolux::entity::sensor::display_temperature::name`, `component::lg_thinq::entity::sensor::current_temperature::name`, `component::water_heater::entity_component::_::state_attributes::current_temperature::name`.
- `component::tesla_fleet::entity::switch::charge_state_user_charge_enable_request::name`: live-verifierade motsvarigheter: `component::besen::entity::switch::charging::name`, `component::peblar::entity::switch::charge::name`.

## Terminologi och uppföljning

- Squeezebox `other_player_count`: Home Assistants integrationsdokumentation beskriver värdet som antalet spelare som inte finns på tjänsten; översatt till ”Antal spelare utanför tjänsten”. [Home Assistant-dokumentationen](https://www.home-assistant.io/integrations/squeezebox/).
- Tesla `Storm Watch` behålls som officiellt egennamn på Powerwall-funktionen; Teslas API beskriver `storm_mode_enabled` som Storm Watch. [Tesla Fleet API](https://developer.tesla.com/docs/fleet-api/endpoints/energy).
- Kvarstående historiska nycklar listas ovan. Deras måltext har inte skrivits om utan en aktuell källnyckel eller exakt verifierad motsvarighet.

## TM och säkerhetskopia

- `2026-11-30-reviewed-core-gap-0215-position-26318-26437-tmx-manifest.json` innehåller 47 Lokalise-API-lästa EN/SV-par som ska läggas till eller ersätta tidigare felaktiga TM-poster.
- Fullständiga beslut finns i `2026-11-30-reviewed-core-gap-0215-position-26318-26437-review.json`; API-återläsning, referenser, historiska uppföljningar och språk-QA ligger i motsvarande underlagsfiler.

Efter batchen hämtades Lokalise-indexet på nytt. 26 nycklar tillkom sist; tidigare positioner är oförändrade. Senaste granskade position: 26 437 av 77 880. Nästa position: 26 438. Kvar enligt det uppdaterade indexet: 51 443. Granskningen fortsätter.
