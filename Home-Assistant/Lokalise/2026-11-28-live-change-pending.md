# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 950449336 | `component::nfandroidtv::services::send_message::fields::position::description` | The screen location where the notification dialog appears. | Var på skärmen aviseringsdialogen visas. | Skärmpositionen där aviseringsdialogen visas. |
| 950449338 | `component::nfandroidtv::services::send_message::fields::title::description` | Title for your notification message. | Rubrik för aviseringsmeddelandet. | Rubrik för din avisering. |
| 950449340 | `component::nfandroidtv::services::send_message::fields::transparency::description` | The transparency of the background, from 0% (solid) to 100% (invisible). | Bakgrundens genomskinlighet från 0 % (ogenomskinlig) till 100 % (genomskinlig). | Bakgrundens genomskinlighet från 0 % (heltäckande) till 100 % (osynlig). |
| 951170112 | `component::otbr::exceptions::border_agent_id_unsupported::message` | The OTBR does not support Border Agent ID | OTBR saknar stöd för Border Agent ID. | OTBR har inte stöd för Border Agent ID |
| 951170698 | `component::rainbird::exceptions::duplicate_entry::message` | Another entry already exists for this Rain Bird controller, this entry will be removed | Det finns redan en annan post för den här Rain Bird-styrenheten. Den här posten tas bort. | Det finns redan en annan post för den här Rain Bird-styrenheten. Den här posten tas bort |
| 951170985 | `component::nest::exceptions::legacy_entry::message` | This config entry uses the legacy Nest API and will be removed | Den här konfigurationsposten använder det äldre Nest-API:t och kommer att tas bort. | Den här konfigurationsposten använder det äldre Nest-API:t och tas bort |
| 951171278 | `component::shelly::exceptions::custom_integration_entry::message` | The config entry {title} probably comes from a custom integration, please remove it if you want to use core Shelly integration | Konfigurationsposten {title} kommer troligen från en anpassad integration. Ta bort den om du vill använda Shellys inbyggda Home Assistant-integration. | Konfigurationsposten {title} kommer troligen från en anpassad integration. Ta bort den om du vill använda Shelly-integrationen i kärnan |
| 951251100 | `component::music_assistant::config::abort::app_get_discovery_info_failed` | Failed to get Music Assistant app discovery info. | Det gick inte att hämta information för identifiering av Music Assistant-appen. | Det gick inte att hämta identifieringsinformation för appen Music Assistant. |
| 951251111 | `component::music_assistant::config::step::on_supervisor::description` | Do you want to use the official Music Assistant app?

If you are already running Music Assistant in another app, in a custom container, natively etc., then do not select this option. | Vill du använda den officiella Music Assistant-appen?

Om du redan kör Music Assistant i en annan app, i en anpassad container, direkt på värdsystemet eller på annat sätt ska du inte välja det här alternativet. | Vill du använda den officiella appen Music Assistant?

Om du redan kör Music Assistant i en annan app, i en egen container, direkt på värdsystemet eller på annat sätt ska du inte välja detta alternativ. |
| 951251113 | `component::music_assistant::config::step::onboarding::description` | Open Music Assistant and finish its initial setup. Home Assistant continues automatically once the setup is done. | Öppna Music Assistant och slutför den inledande konfigurationen. Home Assistant fortsätter automatiskt när du är klar. | Öppna Music Assistant och slutför den första konfigurationen. Home Assistant fortsätter automatiskt när konfigurationen är klar. |
| 951251114 | `component::music_assistant::config::step::onboarding::title` | Finish Music Assistant setup | Slutför installationen av Music Assistant | Slutför konfigureringen av Music Assistant |
| 951251386 | `component::open_meteo::config::step::user::data_description::zone` | The zone to get the weather forecast for. | Zonen som väderprognosen ska hämtas för. | Zonen att hämta väderprognosen för. |
| 951251549 | `component::emulated_roku::exceptions::setup_failed::message` | Failed to set up Emulated Roku {name} | Det gick inte att konfigurera den emulerade Roku-enheten {name}. | Det gick inte att konfigurera Emulerad Roku {name} |
| 951252938 | `component::opower::exceptions::unsupported_utility::message` | The utility {utility} is no longer supported | Energibolaget {utility} stöds inte längre. | Tjänsteleverantören {utility} stöds inte längre |
| 951269001 | `component::airvisual::exceptions::migrated_to_airvisual_pro::message` | This entry has been migrated to the AirVisual Pro integration | Den här posten har migrerats till AirVisual Pro-integrationen. | Den här posten har migrerats till AirVisual Pro-integrationen |
| 951269009 | `component::aws::exceptions::config_removed::message` | The AWS configuration has been removed from configuration.yaml | AWS-konfigurationen har tagits bort ur configuration.yaml. | AWS-konfigurationen har tagits bort från configuration.yaml |
| 951269011 | `component::bond::exceptions::invalid_token::message` | The Bond access token is no longer valid | Bond-åtkomsttokenen är inte längre giltig. | Bond-åtkomsttoken är inte längre giltig |
| 951269013 | `component::cpuspeed::exceptions::not_compatible::message` | Unable to get CPU information, the CPU Speed integration is not compatible with your system | Det går inte att hämta CPU-information. CPU Speed-integrationen är inte kompatibel med systemet. | Det går inte att hämta CPU-information. CPU Speed-integrationen är inte kompatibel med ditt system |
| 951272253 | `component::ecobee::exceptions::no_devices_found::message` | No ecobee devices found to set up | Det gick inte att hitta några ecobee-enheter att konfigurera. | Inga ecobee-enheter att konfigurera hittades |
| 951272255 | `component::google_assistant::exceptions::project_id_changed::message` | The project ID in configuration.yaml has changed, the entry will be replaced | Projekt-ID:t i configuration.yaml har ändrats. Konfigurationsposten ersätts. | Projekt-ID:t i configuration.yaml har ändrats. Posten ersätts |
| 951272303 | `component::version::exceptions::invalid_board::message` | Board "{board}" is (no longer) valid. Please remove the integration "{title}" | Kortet {board} är inte längre giltigt. Ta bort integreringen {title}. | Kortet "{board}" är inte längre giltigt. Ta bort integreringen "{title}" |
| 951272489 | `component::remember_the_milk::issues::deprecated_action::description` | The `{action}` action is deprecated and will be removed in a future release. Use the `{replacement}` action on your Remember The Milk to-do list entities instead, and update any automations or scripts that use `{action}`. | Åtgärden `{action}` är föråldrad och tas bort i en kommande version. Använd i stället åtgärden `{replacement}` för dina att göra-listor i Remember The Milk och uppdatera automationer och skript som använder `{action}`. | Åtgärden `{action}` är föråldrad och tas bort i en framtida version. Använd i stället åtgärden `{replacement}` för dina Remember The Milk-entiteter för uppgiftslistor och uppdatera alla automationer eller skript som använder `{action}`. |
| 951384327 | `component::lametric::services::chart::fields::sound_url::description` | An MP3 file to play instead of a built-in sound: pick one from your media, or enter its URL. When a sound is selected as well, it plays when the file cannot be fetched. | En MP3-fil som spelas i stället för ett inbyggt ljud. Välj en fil bland dina medier eller ange dess URL. Om du även väljer ett ljud spelas det upp om filen inte kan hämtas. | En MP3-fil att spela upp i stället för ett inbyggt ljud. Välj en från dina medier eller ange dess URL. Om ett ljud också har valts spelas det upp när filen inte kan hämtas. |
| 951384329 | `component::lametric::services::message::fields::sound_url::description` | An MP3 file to play instead of a built-in sound: pick one from your media, or enter its URL. When a sound is selected as well, it plays when the file cannot be fetched. | En MP3-fil som spelas i stället för ett inbyggt ljud. Välj en fil bland dina medier eller ange dess URL. Om du även väljer ett ljud spelas det upp om filen inte kan hämtas. | En MP3-fil att spela upp i stället för ett inbyggt ljud. Välj en från dina medier eller ange dess URL. Om ett ljud också har valts spelas det upp när filen inte kan hämtas. |

Nästa aktiva nyckel-ID: **950449336**. Aktiv granskning återstår för **251** delta-poster; **2687** matchar tidigare granskningar och **371** har följdgranskats.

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

Nästa aktiva nyckel-ID: **950449336**. Aktiv granskning återstår för **275** delta-poster; **2663** matchar tidigare granskningar och **371** har följdgranskats.
