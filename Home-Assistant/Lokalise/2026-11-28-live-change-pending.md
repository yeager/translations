# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** liveposter matchar **2 783** tidigare granskningar utan efterföljande ändring. **419** poster har följdgranskats; **107** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning. Senaste batchen verifierade 24 tidigare granskade poster mot QA, aktuell API och TMX. Nästa aktiva nyckel-ID: **954271034**.

## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 954271034 | `component::spotify::exceptions::invalid_url::message` | Invalid Spotify URL specified | Den angivna Spotify-URL:en är ogiltig. | Ogiltig Spotify-URL har angetts. |
| 954271035 | `component::spotify::exceptions::media_not_found::message` | Spotify media not found: {media_content_type} / {media_content_id} | Spotify-innehållet hittades inte: {media_content_type} / {media_content_id} | Spotify-media hittades inte: {media_content_type} / {media_content_id} |
| 954271036 | `component::spotify::exceptions::missing_scopes::message` | The Spotify access token is missing required permissions. Please reauthenticate | Spotify-åtkomsttokenen saknar nödvändiga behörigheter. Autentisera på nytt. | Spotify-åtkomsttoken saknar nödvändiga behörigheter. Autentisera på nytt. |
| 954271037 | `component::spotify::exceptions::token_refresh_failed::message` | An error occurred while refreshing the Spotify access token: {error} | Ett fel uppstod när Spotify-åtkomsttokenen förnyades: {error} | Ett fel uppstod vid förnyelse av Spotify-åtkomsttoken: {error} |
| 954271038 | `component::spotify::exceptions::update_failed::message` | An error occurred while communicating with Spotify: {error} | Ett fel uppstod i kommunikationen med Spotify: {error} | Ett fel uppstod vid kommunikation med Spotify: {error} |
| 954271049 | `component::text::exceptions::value_too_long::message` | Value {value} for {entity_id} is too long (maximum length {max}). | Värdet {value} för {entity_id} är för långt (maximal längd: {max}). | Värdet {value} för {entity_id} är för långt, högsta längd är {max}. |
| 954271050 | `component::text::exceptions::value_too_short::message` | Value {value} for {entity_id} is too short (minimum length {min}). | Värdet {value} för {entity_id} är för kort (minsta längd: {min}). | Värdet {value} för {entity_id} är för kort, minsta längd är {min}. |
| 954271063 | `component::ai_task::exceptions::generate_data_not_supported::message` | AI Task entity {entity_id} does not support generating data. | AI-uppgiftsentiteten {entity_id} stöder inte datagenerering. | AI-uppgiftsentiteten {entity_id} stöder inte att generera data. |
| 954271064 | `component::ai_task::exceptions::generate_image_not_supported::message` | AI Task entity {entity_id} does not support generating images. | AI-uppgiftsentiteten {entity_id} stöder inte bildgenerering. | AI-uppgiftsentiteten {entity_id} stöder inte att generera bilder. |
| 954271066 | `component::ai_task::exceptions::no_entity::message` | No entity_id provided and no preferred entity set. | Inget entity_id har angetts och ingen föredragen entitet har konfigurerats. | Inget entity_id har angetts och ingen prioriterad entitet har angetts. |
| 954271078 | `component::tts::exceptions::no_tts_audio::message` | No text-to-speech audio from {engine} for "{message}". | Motorn {engine} genererade inget talat ljud för ”{message}”. | Inget ljud för text till tal från {engine} för ”{message}”. |
| 954356648 | `component::zonneplan::entity::sensor::battery_state::state::backup_power_active` | Backup power active | Reservkraft aktiv | Reservström aktiv |
| 954356661 | `component::zonneplan::entity::sensor::inverter_state::state::backup_power_active` | Backup power active | Reservkraft aktiv | Reservström aktiv |
| 954623911 | `component::smartyplants::config::step::reauth_confirm::data_description::api_key` | Create this in the SmartyPlants app, under Settings. It identifies your account to Home Assistant. | Skapa API-nyckeln i SmartyPlants-appen under Inställningar. Den identifierar ditt konto för Home Assistant. | Skapa den i SmartyPlants-appen under Inställningar. Den identifierar ditt konto för Home Assistant. |
| 954911577 | `component::snoo::config::step::reauth_confirm::data_description::password` | Your Snoo password | Ditt Snoo-lösenord. | Ditt lösenord till Snoo |
| 956810109 | `component::lg_infrared::config::step::reconfigure::data_description::infrared_entity_id` | The infrared emitter entity to use for sending commands. | Entiteten för den infraröda sändaren som ska användas för att skicka kommandon. | Sändarentiteten som ska användas för att skicka infraröda kommandon. |
| 956810110 | `component::lg_infrared::config::step::reconfigure::data_description::infrared_receiver_entity_id` | The infrared receiver entity to use for receiving signals. | Entiteten för den infraröda mottagaren som ska användas för att ta emot signaler. | Mottagarentiteten som ska användas för att ta emot infraröda signaler. |
| 958350144 | `component::haven_iaq::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. |
| 958450440 | `component::open_meteo::config::step::reconfigure::data_description::zone` | The zone to get the weather forecast for. | Zonen som väderprognosen ska hämtas för. | Zonen att hämta väderprognosen för. |
| 983506601 | `component::music_assistant::exceptions::offset_needs_limit::message` | An offset requires a limit greater than 0. | Förskjutning kräver en gräns större än 0. | Offset kräver en gräns större än 0. |
| 984001358 | `component::tile_ble::config::abort::no_tiles` | No Tiles were found in this Tile account. | Inga Tile-enheter hittades i Tile-kontot. | Inga Tile-enheter hittades på det här Tile-kontot. |
| 984458727 | `component::hotspring::entity::sensor::heater_current::name` | Heater current | Värmarens strömstyrka | Värmarens ström |
| 984458729 | `component::hotspring::entity::sensor::jet1_jet2_blower_current::name` | Jets 1, 2, and blower current | Strömstyrka för jet 1, jet 2 och fläkt | Ström för jet 1, 2 och fläkt |
| 984458731 | `component::hotspring::entity::sensor::jet3_current::name` | Jet 3 current | Strömstyrka för jet 3 | Ström för jet 3 |

Aktiv granskning återstår för **107** delta-poster; **2 783** matchar tidigare granskningar och **419** har följdgranskats.
