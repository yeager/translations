# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 949465089 | `component::lifx::entity::light::back::name` | Back | Bakåtriktat ljus | Bak |
| 949465091 | `component::lifx::entity::light::front::name` | Front | Framåtriktat ljus | Fram |
| 949589457 | `component::keyboard_remote::config::error::cannot_connect` | Could not open the selected input device. Check permissions and that the device is connected. | Det gick inte att öppna den valda inmatningsenheten. Kontrollera behörigheterna och att enheten är ansluten. | Kunde inte öppna den valda inmatningsenheten. Kontrollera behörigheterna och att enheten är ansluten. |
| 949589461 | `component::keyboard_remote::config::step::user::description` | Choose an input device to use as a keyboard remote. Devices without a stable ID, such as Bluetooth devices, are identified by their address and name. | Välj en inmatningsenhet att använda som tangentbordsfjärrkontroll. Enheter utan stabilt ID, till exempel Bluetooth-enheter, identifieras med adress och namn. | Välj en inmatningsenhet att använda som tangentbordsfjärrkontroll. Enheter utan ett stabilt ID, till exempel Bluetooth-enheter, identifieras med sin adress och sitt namn. |
| 949589465 | `component::keyboard_remote::options::step::init::data::emulate_key_hold` | Emulate key hold | Simulera tangentnedhållning | Emulera nedtryckt tangent |
| 949589466 | `component::keyboard_remote::options::step::init::data::emulate_key_hold_delay` | Key hold delay | Fördröjning innan tangentnedhållning | Fördröjning för nedtryckt tangent |
| 949589467 | `component::keyboard_remote::options::step::init::data::emulate_key_hold_repeat` | Key hold repeat interval | Upprepningsintervall vid tangentnedhållning | Upprepningsintervall för nedtryckt tangent |
| 949589469 | `component::keyboard_remote::options::step::init::data_description::emulate_key_hold` | Enable software emulation of key hold events. | Aktivera mjukvaruemulering av tangentnedhållningshändelser. | Aktivera mjukvaruemulering av händelser för nedtryckt tangent. |
| 949589470 | `component::keyboard_remote::options::step::init::data_description::emulate_key_hold_delay` | Delay before key hold emulation starts. | Fördröjning innan emuleringen av tangentnedhållning startar. | Fördröjning innan emulering av nedtryckt tangent startar. |
| 949589471 | `component::keyboard_remote::options::step::init::data_description::emulate_key_hold_repeat` | Repeat interval for emulated key hold events. | Upprepningsintervall för emulerade tangentnedhållningshändelser. | Upprepningsintervall för emulerade händelser för nedtryckt tangent. |
| 949589475 | `component::keyboard_remote::selector::key_types::options::key_down` | Key down | Nedtryckt tangent | Tangent nedtryckt |
| 949589476 | `component::keyboard_remote::selector::key_types::options::key_hold` | Key hold | Hållen tangent | Tangent hålls nedtryckt |
| 949589477 | `component::keyboard_remote::selector::key_types::options::key_up` | Key up | Uppsläppt tangent | Tangent släppt |
| 949868102 | `component::homematicip_cloud::exceptions::pull_latch_failed::message` | {device_name} did not pull the latch, the access point returned {error_code} | {device_name} kunde inte dra in fallkolven. Åtkomstpunkten returnerade {error_code}. | {device_name} drog inte in fallkolven. Åtkomstpunkten returnerade {error_code} |
| 949868103 | `component::homematicip_cloud::exceptions::pull_latch_not_supported::message` | {device_name} is not a door opener and cannot pull a latch | {device_name} är ingen dörröppnare och kan inte dra in någon fallkolv. | {device_name} är inte en dörröppnare och kan inte dra in en fallkolv |
| 949868104 | `component::homematicip_cloud::services::pull_latch::description` | Pulls the latch of a door opener, optionally using the PIN of its access authorization. | Drar in fallkolven i en dörröppnare. Vid behov används PIN-koden för åtkomstbehörigheten. | Drar in fallkolven i en dörröppnare och använder vid behov PIN-koden för dess åtkomstbehörighet. |
| 949868105 | `component::homematicip_cloud::services::pull_latch::fields::device_id::description` | The door opener devices whose latch is pulled. | Dörröppnarenheter vars fallkolv ska dras in. | Dörröppnarenheterna vars fallkolv dras in. |
| 949868109 | `component::homematicip_cloud::services::pull_latch::name` | Pull latch | Dra in fallkolv | Dra in fallkolven |
| 949938600 | `component::music_assistant::services::play_media::fields::start_item::description` | Item to start playback from, instead of the first one. Use `latest` to play a podcast from its newest episode, or give the URI, ID or part of the name (at least 3 characters) of the track or episode to start from. | Innehåll som uppspelningen ska börja med i stället för det första. Använd `latest` för att spela upp en podd från det senaste avsnittet, eller ange URI, ID eller en del av namnet (minst tre tecken) på låten eller avsnittet. | Objekt att starta uppspelningen från i stället för det första. Använd `latest` för att spela upp en podcast från dess senaste avsnitt eller ange URI:n, ID:t eller en del av namnet med minst tre tecken för den låt eller det avsnitt som uppspelningen ska starta från. |
| 949938601 | `component::music_assistant::services::play_media::fields::start_item::name` | Start item | Startinnehåll | Startobjekt |
| 950189559 | `component::energy::issues::entity_gas_price_unit_mismatch::description` | Use a price per energy unit (such as kWh) for a gas sensor that measures energy, or a price per volume unit (such as m³) for a gas sensor that measures volume. Until then, the gas cost is not calculated. The following price entities do not match the unit of their gas sensor: | Ange ett pris per energienhet (till exempel kWh) för en gassensor som mäter energi, eller ett pris per volymenhet (till exempel m³) för en gassensor som mäter volym. Gaskostnaden beräknas inte förrän enheten stämmer. Följande prisentiteter har en annan enhet än sina gassensorer: | Använd ett pris per energienhet, till exempel kWh, för en gassensor som mäter energi eller ett pris per volymenhet, till exempel m³, för en gassensor som mäter volym. Fram till dess beräknas inte gaskostnaden. Följande prisentiteter matchar inte enheten för sina gassensorer: |
| 950272834 | `component::loqed::config::step::reauth_confirm::description` | The LOQED credentials for {name} were rejected. Log in at LOQED's [personal access tokens portal]({config_url}), create a new access token and enter it here. | LOQED avvisade autentiseringsuppgifterna för {name}. Logga in på LOQEDs [portal för personliga åtkomsttoken]({config_url}), skapa en ny åtkomsttoken och ange den här. | LOQED-autentiseringsuppgifterna för {name} avvisades. Logga in på LOQEDs [portal för personliga åtkomsttoken]({config_url}), skapa en ny åtkomsttoken och ange den här. |
| 950449301 | `component::nfandroidtv::issues::deprecated_notify_action::description` | The action `{action}` is deprecated and will be removed in a future release.

Please update your automations and scripts to use the notify entities with the `{new_action_1}` or `{new_action_2}` actions instead.

## Example automation using `{new_action_1}` action:

{example_yaml_1}

## Example automation using `{new_action_2}` action:

{example_yaml_2} | Åtgärden `{action}` är föråldrad och tas bort i en framtida version.

Uppdatera dina automationer och skript så att de i stället använder aviseringsentiteterna med åtgärden `{new_action_1}` eller `{new_action_2}`.

## Exempel på automation med åtgärden `{new_action_1}`:

{example_yaml_1}

## Exempel på automation med åtgärden `{new_action_2}`:

{example_yaml_2} | Åtgärden `{action}` är föråldrad och tas bort i en framtida version.

Uppdatera dina automationer och skript så att de använder aviseringsentiteterna med åtgärderna `{new_action_1}` eller `{new_action_2}` i stället.

## Exempel på automation som använder åtgärden `{new_action_1}`:

{example_yaml_1}

## Exempel på automation som använder åtgärden `{new_action_2}`:

{example_yaml_2} |
| 950449332 | `component::nfandroidtv::services::send_message::fields::interactive::description` | Interactive mode that enables manual dismissal or expansion for additional details via the remote control. | Interaktivt läge där du kan avvisa aviseringen eller visa fler uppgifter med fjärrkontrollen. | Interaktivt läge som gör det möjligt att avvisa manuellt eller visa mer information med fjärrkontrollen. |

Nästa aktiva nyckel-ID: **949465089**. Aktiv granskning återstår för **275** delta-poster; **2663** matchar tidigare granskningar och **371** har följdgranskats.
