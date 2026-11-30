# Home Assistant Core – granskning av Lokalise-batch 0233

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 478–28 597.

## Omfattning och kontroller

- 120 poster granskades: 79 direkta strängar, 16 referenser och 0 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 31 poster hade tidigare rapportspår; de matchades via fullständig nyckel och granskades mot aktuell källa/livevärden.
- Alla 16 referenser verifierades live mot 12 unika ägare.
- 47 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::zha::entity::number::off_led_intensity::name` | Av LED-intensitet | LED-intensitet när den är av |
| `component::zha::entity::number::on_led_intensity::name` | På LED-intensitet | LED-intensitet när den är på |
| `component::zha::entity::select::off_led_color::name` | Av LED-färg | LED-färg när den är av |
| `component::zha::entity::select::on_led_color::name` | På LED-färg | LED-färg när den är på |
| `component::zha::entity::switch::double_up_full::name` | Dubbeltryck på – full | Dubbeltryck på – full ljusstyrka |
| `component::sabnzbd::exceptions::service_call_exception::message` | Det gick inte att skicka ett kommando till SABnzbd på grund av ett anslutningsfel, försök igen senare | Det gick inte att skicka kommandot till SABnzbd på grund av ett anslutningsfel. Försök igen senare. |
| `component::github::entity::sensor::forks_count::unit_of_measurement` | forks | förgreningar |
| `component::github::entity::sensor::pulls_count::unit_of_measurement` | pull-förfrågningar | pull-förfrågningar |
| `component::github::entity::sensor::subscribers_count::unit_of_measurement` | tittare | bevakare |
| `component::nordpool::exceptions::initial_update_failed::message` | Initial uppdatering misslyckades vid uppstart med fel {error} | Den första uppdateringen misslyckades vid start med felet {error}. |
| `component::sensor::device_automation::condition_type::is_area` | Nuvarande {entity_name} område | Aktuellt område för {entity_name} |
| `component::sensor::device_automation::trigger_type::area` | {entity_name} områdesändringar | Området för {entity_name} ändras |
| `component::knx::entity::sensor::telegram_count::unit_of_measurement` | telegram | telegram |
| `component::zha::config::abort::invalid_zeroconf_data` | Koordinatorn har ogiltig Zeroconf-tjänstinformation och kan inte identifieras av ZHA | Koordinatorns Zeroconf-tjänsteinformation är ogiltig och ZHA kan därför inte identifiera den. |
| `component::fully_kiosk::common::data_description_password` | Lösenordet för fjärradministratör från inställningarna för appen Fully Kiosk Browser. | Lösenordet för fjärradministration som finns i inställningarna för Fully Kiosk Browser-appen. |
| `component::tedee::exceptions::api_error::message` | Fel vid kommunikation med API:et | Fel vid kommunikation med API:et. |
| `component::tedee::exceptions::authentication_failed::message` | Autentiseringen misslyckades. Lokal åtkomsttoken är ogiltig | Autentiseringen misslyckades. Den lokala åtkomsttokenen är ogiltig. |
| `component::starline::entity::button::flex::name` | Flex logik {num} | Flexlogik {num} |
| `component::bsblan::exceptions::set_operation_mode_error::message` | Ett fel uppstod när driftläget ställdes in | Det gick inte att ställa in driftläget. |
| `component::bsblan::exceptions::set_temperature_error::message` | Ett fel uppstod vid inställning av temperaturen | Det gick inte att ställa in temperaturen. |
| `component::palazzetti::entity::sensor::air_outlet_temperature::name` | Luftutloppstemperatur | Temperatur på utgående luft |
| `component::palazzetti::entity::sensor::pellet_level::name` | Pelletsnivå | Pelletsnivå |
| `component::palazzetti::entity::sensor::pellet_quantity::name` | Pelletsmängd | Pelletsmängd |
| `component::palazzetti::entity::sensor::return_water_temperature::name` | Returvattentemperatur | Temperatur på returvattnet |
| `component::palazzetti::entity::sensor::t1_hydro::name` | Hydrotemperatur 1 | Hydrotemperatur 1 |
| `component::palazzetti::entity::sensor::t2_hydro::name` | Hydrotemperatur 2 | Hydrotemperatur 2 |
| `component::palazzetti::entity::sensor::tank_water_temperature::name` | Tankvattentemperatur | Temperatur på tankvattnet |
| `component::palazzetti::entity::sensor::wood_combustion_temperature::name` | Förbränningstemperatur för trä | Temperatur vid vedförbränning |
| `component::sabnzbd::config::step::user::data_description::api_key` | API-nyckeln för SABnzbd-servern. Den finns i webbgränssnittet för SABnzbd under kugghjulet (uppe till höger) > Allmänt > Inställningar. | API-nyckeln för SABnzbd-servern. Den finns i SABnzbd:s webbgränssnitt under kugghjulsmenyn (uppe till höger) > Allmänt > Säkerhet. |
| `component::mastodon::config::step::user::data_description::access_token` | Åtkomsttoken för applikationen som har skapats i ditt Mastodon-konto. | Åtkomsttoken för appen som skapades i ditt Mastodon-konto. |
| `component::mastodon::config::step::user::data_description::client_id` | Klientnyckeln för applikationen som har skapats i ditt Mastodon-konto. | Klientnyckeln för appen som skapades i ditt Mastodon-konto. |
| `component::mastodon::config::step::user::data_description::client_secret` | Klienthemligheten för den applikation som skapats i ditt Mastodon-konto. | Klienthemligheten för appen som skapades i ditt Mastodon-konto. |
| `component::renault::exceptions::no_config_entry_for_device::message` | Ingen inladdad konfigurationspost hittades för enheten med ID {device_id} | Det finns ingen inläst konfigurationspost för enheten med ID {device_id}. |
| `component::imap::config::step::user::data_description::event_message_data` | Observera att händelsestorleken är begränsad och att all meddelandetext kanske inte skickas med händelsen om meddelandet är för stort. | Observera att händelsens storlek är begränsad. Om meddelandet är för stort kanske inte all text skickas med händelsen. |
| `component::imap::config::step::user::data_description::folder` | I allmänhet är mappen inställd på `INBOX`, men t.ex. om det finns en undermapp med namnet `Test`, bör detta vara `INBOX.Test`. | Vanligtvis är mappen `INBOX`. En undermapp som heter `Test` anges till exempel som `INBOX.Test`. |
| `component::imap::config::step::user::data_description::port` | IMAP-port som stöder SSL, vanligtvis är detta 993. | IMAP-porten med SSL-stöd, vanligtvis 993. |
| `component::imap::config::step::user::data_description::search` | IMAP-sökningskommandot som är `UnSeen UnDeleted` som standard. | IMAP-sökkommandot. Standardvärdet är `UnSeen UnDeleted`. |
| `component::imap::options::step::init::data_description::enable_push` | Det rekommenderar att använda Push-IMAP. Pollning ökar svarstiden. | Push-IMAP rekommenderas. Avfrågning ökar svarstiden. |
| `component::imap::options::step::init::data_description::max_message_size` | Begränsa den maximala storleken på händelsen. I stället för att skicka (hela) textmeddelandet är det bättre att använda en mall. | Begränsa händelsens maximala storlek. Använd helst en mall i stället för att skicka hela textmeddelandet. |
| `component::tibber::exceptions::invalid_date::message` | Ogiltig datumtid angiven {date} | Det angivna datumet är ogiltigt: {date} |
| `component::alarm_control_panel::exceptions::code_arm_required::message` | Pålarmning kräver en kod men ingen angavs för {entity_id}. | Det krävs en kod för att aktivera larmet, men ingen kod angavs för {entity_id}. |
| `component::lg_thinq::config::error::exceeded_api_calls` | Antalet API-anrop har överskridits. | Gränsen för antal API-anrop har överskridits. |
| `component::lg_thinq::config::error::exceeded_user_api_calls` | Antalet API-anrop för användaren har överskridits. | Gränsen för användarens API-anrop har överskridits. |
| `component::lg_thinq::config::error::invalid_token` | Token är inte giltig. | Tokenen är ogiltig. |
| `component::lg_thinq::config::error::not_allowed_api_again` | Användaren har INTE behörighet för API-anropet. | Användaren saknar behörighet att göra API-anropet. |
| `component::homewizard::config::step::user::data_description::ip_address` | IP-adressen för din HomeWizard Energy-enhet. | IP-adressen till din HomeWizard-enhet. |
| `component::nextdns::entity::sensor::all_queries::unit_of_measurement` | frågor | förfrågningar |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`. De lämnas utanför verifierad TM i väntan på aktuell källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 95 aktuella poster och validerad med 62,338 enheter. SHA-256: `71922f98ce801e1c5e8679b0b7c9a186e38f54480a1fb2b9a3f63f3ea9dbf206`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **28 598**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
