# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 943573127 | `component::teslemetry::issues::gateway_not_found::fix_flow::abort::entry_not_loaded` | The Teslemetry account must be loaded before setting up local control. Try again once it has finished loading. | Teslemetry-kontot måste ha lästs in innan lokal styrning kan konfigureras. Försök igen när inläsningen är klar. | Teslemetry-kontot måste läsas in innan lokal styrning konfigureras. Försök igen när inläsningen är klar. |
| 943573130 | `component::teslemetry::issues::gateway_not_found::fix_flow::error::key_not_approved` | Your Powerwall system rejected Home Assistant's key because it has not been approved. Flick the On/Off switch on your primary Powerwall off and back on to approve it, then submit again. | Powerwall-systemet avvisade åtkomstnyckeln från Home Assistant eftersom den inte har godkänts. Slå av strömbrytaren på din primära Powerwall och slå sedan på den igen för att godkänna nyckeln. Skicka sedan in formuläret igen. | Ditt Powerwall-system avvisade Home Assistants nyckel eftersom den inte har godkänts. Stäng av strömbrytaren på din primära Powerwall och slå på den igen för att godkänna nyckeln. Välj sedan Skicka igen. |
| 944150226 | `component::osram_infrared::config::step::user::data_description::infrared_emitter_entity_id` | The infrared emitter entity to use for sending commands. | Entiteten för den infraröda sändaren som ska användas för att skicka kommandon. | Sändarentiteten som ska användas för att skicka infraröda kommandon. |
| 945050544 | `component::peblar::entity::select::smart_charging::state::custom_solar` | Custom solar | Anpassat solnätsmål | Anpassad solenergi |
| 945294534 | `component::portainer::entity::sensor::container_started_at::name` | Started | Starttid | Startad |
| 945295333 | `component::portainer::entity::binary_sensor::container_out_of_memory::name` | Out of memory | Minnesbrist | Slut på minne |
| 945366294 | `component::zha::entity::switch::extra_button_commands::name` | Extra button commands | Ytterligare knappkommandon | Extra knappkommandon |
| 945463168 | `component::collection_image::exceptions::invalid_media_type::message` | Selected media {id} has type {mime_type}, which is not an image, and cannot be shown by {entity}. | Det valda mediet {id} är av typen {mime_type}, som inte är ett bildformat och därför inte kan visas av {entity}. | Det valda mediet {id} har typen {mime_type}, som inte är en bild och inte kan visas av {entity}. |
| 945474635 | `component::bosch_shc::entity::number::bypass_timeout::name` | Break function timeout | Tidsgräns för förbikoppling | Tidsgräns för brytfunktion |
| 945723406 | `component::indi_allsky::entity::image::latest_keogram::name` | Latest keogram | Senaste keogram-bilden | Senaste keogram |
| 945725550 | `component::bosch_shc::entity::select::siren_sound_level::state::low` | Reduced | Sänkt | Reducerad |
| 945725552 | `component::bosch_shc::entity::switch::camera_ambientlight::name` | Ambient light | Omgivningsbelysning | Omgivningsljus |
| 945805662 | `component::bosch_shc::entity::switch::camera_frontlight::name` | Front light | Frontbelysning | Främre ljus |
| 945813902 | `component::peblar::entity::event::session_authorization::name` | Session authorization | Auktorisering av session | Sessionsauktorisering |
| 945813903 | `component::peblar::entity::event::session_authorization::state_attributes::event_type::state::session_authorized` | Session authorized | Sessionen auktoriserad | Session auktoriserad |
| 946087029 | `component::command_line::issues::shell_command_template_deprecation::description` | The `command_line` `{platform}` `{name}` runs a command (`{program}`) that uses a template. For security, commands that use a template will run without a shell in Home Assistant 2027.4, so shell features (pipes, redirects, globbing, etc.) anywhere in the command will no longer work.

Update the command to avoid shell features, or move the logic into a script the command calls. | `command_line` `{platform}` `{name}` kör ett kommando (`{program}`) som använder en mall. Av säkerhetsskäl körs kommandon som använder en mall utan skal i Home Assistant 2027.4. Därför fungerar funktioner i skalet, som rör, omdirigeringar, mönsterexpansion med jokertecken och liknande, inte längre någonstans i kommandot. | `command_line` `{platform}` `{name}` kör ett kommando (`{program}`) som använder en mall. Av säkerhetsskäl körs kommandon som använder en mall utan skal i Home Assistant 2027.4. Därför fungerar skalfunktioner som rör, omdirigeringar, globbning och liknande inte längre någonstans i kommandot.

Uppdatera kommandot så att det inte använder skalfunktioner eller flytta logiken till ett skript som kommandot anropar. |
| 946921673 | `component::marketplace::exceptions::repository_in_use::message` | {repository} is still set up, and without its files that setup would fail to load. Delete it under Settings > Devices & services before uninstalling it. | {repository} används fortfarande, och konfigurationen kan inte läsas in utan filerna. Ta bort konfigurationen under Inställningar > Enheter och tjänster innan du avinstallerar arkivet. | {repository} är fortfarande konfigurerat och konfigurationen kan inte läsas in utan dess filer. Ta bort det under Inställningar > Enheter och tjänster innan du avinstallerar det. |
| 946921698 | `component::marketplace::exceptions::warning_not_accepted::message` | Open the Marketplace and read the warning first, installing and updating work once it is accepted. | Öppna Marketplace och läs varningen först. Därefter kan du installera och uppdatera. | Öppna Marketplace och läs varningen först. Installation och uppdatering fungerar när du har godkänt den. |
| 946921701 | `component::marketplace::issues::critical_repository::fix_flow::step::confirm::description` | The Marketplace uninstalled {repository} and restarted Home Assistant, because the Marketplace catalog marks it as critical.

The reason given: {reason}

Check whether anything that depended on {repository} needs your attention. Select **Submit** once you have read this. | Marketplace avinstallerade {repository} och startade om Home Assistant eftersom katalogen markerar arkivet som kritiskt.

Angiven orsak: {reason}

Kontrollera om något som var beroende av {repository} behöver åtgärdas. Välj **Skicka** när du har läst detta. | Marketplace avinstallerade {repository} och startade om Home Assistant eftersom Marketplace-katalogen markerar det som kritiskt.

Angiven orsak: {reason}

Kontrollera om något som var beroende av {repository} behöver din uppmärksamhet. Välj **Skicka** när du har läst detta. |
| 946921708 | `component::marketplace::issues::removed::description` | `{name}` was removed from the catalog. It stays installed, but no longer gets updates.

The reason given: {reason}

Uninstall it from its [page in the Marketplace](/marketplace/repository/{repository_id}). | `{name}` har tagits bort från katalogen. Det är fortfarande installerat men får inte längre några uppdateringar.

Angiven orsak: {reason}

Avinstallera det från [dess sida i Marketplace](/marketplace/repository/{repository_id}). | `{name}` har tagits bort från katalogen. Det förblir installerat men får inte längre uppdateringar.

Angiven orsak: {reason}

Avinstallera det från dess [sida i Marketplace](/marketplace/repository/{repository_id}). |
| 946921710 | `component::marketplace::issues::removed_without_reason::description` | `{name}` was removed from the catalog. It stays installed, but no longer gets updates.

Uninstall it from its [page in the Marketplace](/marketplace/repository/{repository_id}). | `{name}` har tagits bort från katalogen. Det är fortfarande installerat men får inte längre några uppdateringar.

Avinstallera det från [dess sida i Marketplace](/marketplace/repository/{repository_id}). | `{name}` har tagits bort från katalogen. Det förblir installerat men får inte längre uppdateringar.

Avinstallera det från dess [sida i Marketplace](/marketplace/repository/{repository_id}). |
| 946921722 | `component::marketplace::system_health::info::github_api_calls_remaining` | GitHub API calls remaining | Återstående antal GitHub-API-anrop | Återstående GitHub-API-anrop |
| 947119389 | `component::wattwaechter::entity::sensor::apparent_power_import::name` | Apparent power consumption | Förbrukad skenbar effekt | Förbrukning av skenbar effekt |
| 947119393 | `component::wattwaechter::entity::sensor::reactive_energy_quadrant_1::name` | Reactive energy quadrant I | Reaktiv energi, kvadrant I | Kvadrant I för reaktiv energi |

Nästa aktiva nyckel-ID: **943573127**. Aktiv granskning återstår för **323** delta-poster; **2616** matchar tidigare granskningar och **370** har följdgranskats.
