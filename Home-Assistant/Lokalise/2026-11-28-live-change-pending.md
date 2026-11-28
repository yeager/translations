# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 953559256 | `component::shelly::entity::sensor::last_command_source::name` | Last command source | Källa till senaste kommandot | Senaste kommandokälla |
| 953559257 | `component::shelly::entity::sensor::last_command_source::state::activate` | Input activation | Aktivering via ingång | Ingångsaktivering |
| 953559263 | `component::shelly::entity::sensor::last_command_source::state::dim` | Dimming started | Dimning startad | Dämpning startad |
| 953559264 | `component::shelly::entity::sensor::last_command_source::state::dimstop` | Dimming stopped | Dimning stoppad | Dämpning stoppad |
| 953559266 | `component::shelly::entity::sensor::last_command_source::state::dual_dim` | Dual dimming started | Dubbel dimning startad | Dubbel dämpning startad |
| 953559280 | `component::shelly::entity::sensor::last_command_source::state::overpower` | Overpower | För hög effekt | Övereffekt |
| 953559293 | `component::shelly::entity::sensor::last_command_source::state::timeout` | Timeout | Tidsgränsen överskreds | Tidsgräns |
| 953559302 | `component::shelly::entity::sensor::last_command_source_with_channel_name::name` | {channel_name} last command source | Källa till senaste kommandot för {channel_name} | Senaste kommandokälla för {channel_name} |
| 953559303 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::activate` | Input activation | Aktivering via ingång | Ingångsaktivering |
| 953559309 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::dim` | Dimming started | Dimning startad | Dämpning startad |
| 953559310 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::dimstop` | Dimming stopped | Dimning stoppad | Dämpning stoppad |
| 953559312 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::dual_dim` | Dual dimming started | Dubbel dimning startad | Dubbel dämpning startad |
| 953559326 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::overpower` | Overpower | För hög effekt | Övereffekt |
| 953559339 | `component::shelly::entity::sensor::last_command_source_with_channel_name::state::timeout` | Timeout | Tidsgränsen överskreds | Tidsgräns |
| 953951656 | `component::xiaomi_weather::config::error::city_not_found` | No supported mainland China city found at these coordinates. | Ingen stad i Fastlandskina som stöds hittades vid dessa koordinater. | Ingen stadsort i Fastlandskina som stöds hittades vid de här koordinaterna. |
| 953952639 | `component::smartyplants::config::error::forbidden` | SmartyPlants refused the request. If this API key is restricted to particular IP addresses, check that it allows the address this Home Assistant connects from. | SmartyPlants avvisade begäran. Om API-nyckeln är begränsad till vissa IP-adresser kontrollerar du att den tillåter IP-adressen som Home Assistant ansluter från. | SmartyPlants avvisade begäran. Om API-nyckeln är begränsad till vissa IP-adresser kontrollerar du att den tillåter adressen som Home Assistant ansluter från. |
| 953952647 | `component::smartyplants::config::step::webhook::description` | Optional: for instant updates in addition to polling every minute, add this webhook URL in the SmartyPlants app, then paste the signing secret it gives you below.

`{webhook_url}`

Leave the secret empty to use polling only. | Valfritt: Lägg till webhook-URL:en i SmartyPlants-appen för omedelbara uppdateringar utöver pollning varje minut. Klistra sedan in signeringshemligheten som visas.

`{webhook_url}`

Lämna hemligheten tom om du bara vill använda pollning. | Valfritt: för omedelbara uppdateringar utöver avläsning varje minut lägger du till webhook-URL:en i SmartyPlants-appen och klistrar sedan in signeringshemligheten nedan.

`{webhook_url}`

Lämna hemligheten tom för att bara använda avläsning. |
| 953952648 | `component::smartyplants::config::step::webhook::title` | Enable live updates | Aktivera omedelbara uppdateringar | Aktivera direkta uppdateringar |
| 953952649 | `component::smartyplants::entity::sensor::fertilize::name` | Fertilize in | Tid till nästa gödsling | Gödsla om |
| 954204460 | `component::wiz::exceptions::timeout::message` | Timed out waiting for the WiZ device to respond | Tidsgränsen överskreds i väntan på svar från WiZ-enheten. | Tidsgränsen överskreds medan systemet väntade på svar från WiZ-enheten. |
| 954204581 | `component::midea::entity::sensor::energy_consumption_24h::name` | 24h window energy consumption | Energiförbrukning de senaste 24 timmarna | Energiförbrukning under 24 timmar |
| 954236383 | `component::rejseplanen::config::step::reauth_confirm::data_description::api_key` | API key provided by Rejseplanen.dk | API-nyckel från Rejseplanen.dk | API-nyckel tillhandahållen av Rejseplanen.dk |
| 954236400 | `component::energyid::exceptions::unload_failed::message` | Error while unloading the EnergyID entry. | Ett fel uppstod när EnergyID-integreringen skulle stängas av. | Fel när EnergyID-posten kopplades från. |
| 954236504 | `component::acmeda::exceptions::hub_reset_failed::message` | Could not reset the Acmeda hub while unloading | Det gick inte att återställa Acmeda-hubben när integreringen stängdes av. | Det gick inte att återställa Acmeda-hubben när den kopplades från. |

Nästa aktiva nyckel-ID: **953559256**. Aktiv granskning återstår för **155** delta-poster; **2783** matchar tidigare granskningar och **371** har följdgranskats.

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

Nästa aktiva nyckel-ID: **952061500**. Aktiv granskning återstår för **275** delta-poster; **2663** matchar tidigare granskningar och **371** har följdgranskats.
