# Home Assistant Core – granskning 0254-position-30998-31117

Datum 2026-12-01. Lokalise-råindexposition 30 998–31 117 (inte kvar-räkning).

## Omfattning och tidigare arbete

- 120 poster hämtades och jämfördes med källkod, livevärden och tidigare rapporter. 99 nycklar fanns i den radvisa granskningen 25 november (position 30 977–31 096); deras engelska källor har inte ändrats. 21 nycklar (positionerna 31 097–31 117) saknades i det äldre snapshotet och radgranskades nu.
- Två av de 99 tidigare posterna hade ändrad svensk text sedan föregående snapshot. De nya formuleringarna för OneDrive `already_in_progress` och `oauth_error` kontrollerades mot källtext och bedömdes korrekta; de lämnades orörda.
- 81 aktiva direkta strängar, 15 referenser, 24 äldre nycklar utan aktiv källnod. Alla 24 källsaknade poster var tidigare dokumenterade och uteslöts ur TM.
- 12 ändringar sparades i Lokalise och verifierades via API GET-readback. 0 tomma översättningar, 0 pluralposter, 0 platshållarmismatchar.
- Alla 15 referenskanter kontrollerades mot 14 ägare. En Nest-aliasavvikelse hittades och rättades genom att synkronisera aliaset med den aktuella live-ägaren; återkontrollen gav 0 mismatchar.
- `svlang natural`: stickprov 10/10. Hunspell expanded flaggade endast `Pub/Sub`-delsträngen `Sub` (protokollnamn); ingen ny ordlisteterm behövdes. FOSS-termbasen användes där relevanta termer fanns; inga verktygsfiler ändrades.
- TMX validerad som XML med unika translation-ID:n: 64256 poster, SHA-256 `5b748e33a1ba1f4004a8ac8ca7342fdff72dd10511575e72b75536112fbdb4bf`. Manifestbatchen innehåller 96 aktuella live-verifierade poster.

## Ändringar sparade i Lokalise

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| `component::zha::entity::binary_sensor::fault_alarm::name` | Felindikering | Fellarm | Befintlig formulering är vag; detta är en felalarmindikering. |
| `component::zha::entity::binary_sensor::silence_alarm::name` | Tysta larmet | Larm tystat | Namnet beskriver binär status, inte en uppmaning; rättar imperativformen. |
| `component::zha::entity::button::frost_lock_reset::name` | Återställning av frostlås | Återställ frostskyddet | Knappens namn uttrycks naturligt som en åtgärd; frost lock återges försiktigt som frostskydd. |
| `component::zha::entity::number::alarm_temperature_max::name` | Larmets högsta temperatur | Maximal larmtemperatur | Kompakt och idiomatisk svensk maxgräns för larmtemperatur. |
| `component::zha::entity::number::alarm_temperature_min::name` | Larmets lägsta temperatur | Minimal larmtemperatur | Kompakt och idiomatisk svensk mingräns för larmtemperatur. |
| `component::zha::entity::number::block_time::name` | Blocktid | Spärrtid | Block time i en konfigurerbar tidsparameter avser spärrtid; källan ger inte mer specifik funktion. |
| `component::zha::entity::number::breath_detection_max::name` | Andningsdetektering max | Övre gräns för andningsdetektering | Gör maxvärdet till en begriplig övre gräns; exakt mätstorhet saknar beskrivning i källan. |
| `component::zha::entity::number::breath_detection_min::name` | Andningsdetektering min | Nedre gräns för andningsdetektering | Gör minvärdet till en begriplig nedre gräns; exakt mätstorhet saknar beskrivning i källan. |
| `component::zha::entity::number::breath_sensitivity::name` | Andningskänslighet | Känslighet för andningsdetektering | Utvecklar sammansättningen så att det framgår vad känsligheten gäller. |
| `component::zha::entity::number::comfort_temperature_max::name` | Komforttemperatur, max | Maximal komforttemperatur | Rättar den engelsknära placeringen av max och bildar tydligt parameterbegrepp. |
| `component::zha::entity::number::comfort_temperature_min::name` | Komforttemperatur, min | Minimal komforttemperatur | Rättar den engelsknära placeringen av min och bildar tydligt parameterbegrepp. |
| `component::nest::config::abort::pubsub_api_error` | Okänt fel vid kommunikation med Cloud Pub/Sub. Se loggarna. | Okänt fel vid kommunikationen med Cloud Pub/Sub. Se loggarna för mer information. | Rättar referensaliaset så att det är identiskt med den aktuella svenska källägaren; den engelska källtexten matchar redan. |

## Nytillkomna nycklar granskade utan ändring

| Fullständig nyckel | Engelsk källa | Svensk text |
|---|---|---|
| `component::bluetooth::options::abort::local_adapters_no_passive_support` | Local Bluetooth adapters that do not support passive scanning cannot be configured. | Lokala Bluetooth-adaptrar som inte stöder passiv skanning kan inte konfigureras. |
| `component::zha::entity::binary_sensor::error_or_battery_low::name` | Error or battery low | Fel eller låg batterinivå |
| `component::zha::entity::binary_sensor::flow_switch::name` | Flow switch | Flödesbrytare |
| `component::zha::entity::binary_sensor::led_indicator::name` | LED indicator | LED-indikator |
| `component::zha::entity::binary_sensor::preheat_active::name` | Preheat active | Förvärmning aktiv |
| `component::zha::entity::number::alarm_duration::name` | Alarm duration | Larmets varaktighet |
| `component::zha::entity::number::alarm_humidity_max::name` | Alarm humidity max | Maximal luftfuktighet för larm |
| `component::zha::entity::number::alarm_humidity_min::name` | Alarm humidity min | Minimal luftfuktighet för larm |
| `component::zha::entity::number::comfort_humidity_max::name` | Comfort humidity max | Maximal luftfuktighet för komfort |
| `component::zha::entity::number::comfort_humidity_min::name` | Comfort humidity min | Minimal luftfuktighet för komfort |

## Ändrade måltexter sedan föregående snapshot

- `component::onedrive::config::abort::already_in_progress`: tidigare **Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen.**, nu **Konfigurationen pågår redan. Slutför den innan du startar en ny.**. Ny version verifierad mot källan och lämnad oförändrad.
- `component::onedrive::config::abort::oauth_error`: tidigare **Ogiltiga tokendata mottogs.**, nu **Ogiltiga data för åtkomsttoken mottogs.**. Ny version verifierad mot källan och lämnad oförändrad.

## Osäkra formuleringar

- `component::zha::entity::number::block_time::name`: **Spärrtid** är en neutral tolkning; strängkällan saknar information om vad som spärras.
- `component::zha::entity::number::breath_detection_max::name` och `...::breath_detection_min::name`: övre/nedre gräns återger max/min, men källan anger inte mätstorhet eller teknisk enhet.
- `component::zha::entity::button::frost_lock_reset::name`: ”frost lock” har återgetts som frostskydd; exakt enhetsfunktion behöver verifieras i produktens kluster-/quirk-kontext.

## Äldre nycklar utan aktiv källnod

- `component::heos::exceptions::sign_in_auth_error::message` — `Failed to sign in: Invalid username and/or password` → `Misslyckades med att logga in: Ogiltigt användarnamn och/eller lösenord`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::heos::exceptions::sign_in_error::message` — `Unable to sign in: {error}` → `Det går inte att logga in: {error}`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::heos::exceptions::sign_out_error::message` — `Unable to sign out: {error}` → `Det går inte att logga ut: {error}`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::already_in_progress` — `This is already being configured. Finish the existing configuration before starting again.` → `Konfigurationen pågår redan. Slutför den innan du startar en ny.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::authorize_url_timeout` — `Timeout while generating an authorization URL.` → `Tidsgränsen överskreds vid generering av en auktoriserings-URL.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::failed_to_create_folder` — `Failed to create backup folder` → `Misslyckades med att skapa mapp för säkerhetskopior`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::no_url_available` — `No URL available. For information about this error, [check the help section]({docs_url})` → `Ingen webbadress är tillgänglig. [Se hjälpavsnittet]({docs_url}) för information om det här felet.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::oauth_error` — `Received invalid token data.` → `Ogiltiga data för åtkomsttoken mottogs.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::oauth_failed` — `Error while obtaining access token.` → `Fel vid hämtning av åtkomsttoken.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::oauth_timeout` — `Timeout while resolving the OAuth token.` → `Tidsgränsen överskreds när OAuth-token hämtades.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::oauth_unauthorized` — `OAuth authorization error while obtaining access token.` → `OAuth-auktoriseringsfel vid hämtning av åtkomsttoken.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::config::abort::user_rejected_authorize` — `Account linking rejected: {error}` → `Kontolänkning avvisades: {error}`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::exceptions::backup_no_content::message` — `Backup has no content` → `Säkerhetskopian har inget innehåll`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::exceptions::backup_no_upload_session::message` — `Failed to start backup upload` → `Det gick inte att starta säkerhetskopiering`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::exceptions::backup_not_found::message` — `Backup not found` → `Säkerhetskopian hittades inte`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::onedrive::exceptions::failed_to_create_folder::message` — `Failed to create {folder} folder` → `Misslyckades med att skapa mappen {folder}`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::motionmount::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::vesync::entity::fan::vesync::state_attributes::preset_mode::state::advanced_sleep` — `Advanced sleep` → `Avancerad sömn`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::config::error::authorization_failed` — `Failed to authorize, make sure to press the button of the device within 30 seconds` → `Det gick inte att auktorisera, se till att trycka på enhetens knapp inom 30 sekunder`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::config::step::authorize::description` — `Press the button on the HomeWizard device for two seconds, then select the button below.` → `Tryck på knappen på HomeWizard Energy-enheten i två sekunder och välj sedan knappen nedan.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::issues::migrate_to_v2_api::fix_flow::error::authorization_failed` — `Failed to authorize, make sure to press the button of the device within 30 seconds` → `Det gick inte att auktorisera, se till att trycka på enhetens knapp inom 30 sekunder`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::issues::migrate_to_v2_api::fix_flow::error::unknown_error` — `Unexpected error` → `Oväntat fel`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::issues::migrate_to_v2_api::fix_flow::step::authorize::description` — `Press the button on the HomeWizard device for two seconds, then select the button below.` → `Tryck på knappen på HomeWizard Energy-enheten i två sekunder och välj sedan knappen nedan.`; historiskt rapporterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
