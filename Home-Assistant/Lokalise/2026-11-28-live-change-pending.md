# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 952061500 | `component::bsblan::services::set_heating_schedule::fields::sunday_slots::name` | Sunday time slots | Tidsintervall för söndag | Tidsintervall på söndag |
| 952061501 | `component::bsblan::services::set_heating_schedule::fields::thursday_slots::description` | Time periods for Thursday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för torsdag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för torsdag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061502 | `component::bsblan::services::set_heating_schedule::fields::thursday_slots::name` | Thursday time slots | Tidsintervall för torsdag | Tidsintervall på torsdag |
| 952061503 | `component::bsblan::services::set_heating_schedule::fields::tuesday_slots::description` | Time periods for Tuesday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för tisdag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för tisdag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061504 | `component::bsblan::services::set_heating_schedule::fields::tuesday_slots::name` | Tuesday time slots | Tidsintervall för tisdag | Tidsintervall på tisdag |
| 952061505 | `component::bsblan::services::set_heating_schedule::fields::wednesday_slots::description` | Time periods for Wednesday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för onsdag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för onsdag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061506 | `component::bsblan::services::set_heating_schedule::fields::wednesday_slots::name` | Wednesday time slots | Tidsintervall för onsdag | Tidsintervall på onsdag |
| 952156560 | `component::imou::config::step::reconfigure::data_description::app_secret` | The app secret obtained from the Imou cloud platform | Apphemligheten från Imous molnplattform. | Apphemligheten som hämtats från Imous molnplattform |
| 952156565 | `component::imou::entity::switch::pet_detect::name` | Pet detection | Husdjursdetektering | Husdjurssensor |
| 952156598 | `component::telegram_bot::exceptions::failed_to_load_url_empty::message` | Failed to load {url}: the server returned no data. | Det gick inte att läsa in {url}: servern returnerade inga data. | Det gick inte att läsa in URL:en: servern returnerade inga data. |
| 952156599 | `component::telegram_bot::exceptions::failed_to_load_url_status::message` | Failed to load {url}: the server responded with status code {status_code}. | Det gick inte att läsa in {url}: servern svarade med statuskoden {status_code}. | Det gick inte att läsa in URL:en: servern svarade med statuskoden {status_code}. |
| 952206950 | `component::ai_task::services::clear_images::description` | Deletes AI generated images. | Tar bort AI-genererade bilder. | Tar bort bilder som har genererats av AI. |
| 952206965 | `component::unifiprotect::issues::sense_setting_mirror_removed::title` | Read-only sensor setting entity removed | Skrivskyddad entitet för sensorinställning borttagen | Skrivskyddad sensorinställningsentitet borttagen |
| 952206967 | `component::unifiprotect::issues::sense_setting_mirror_removed_no_replacement::title` | Read-only sensor setting entity removed | Skrivskyddad entitet för sensorinställning borttagen | Skrivskyddad sensorinställningsentitet borttagen |
| 952209624 | `component::shelly::services::set_cover_position_and_tilt::description` | Moves a cover and its tilt to the target positions with a single command. | Ställer in solskyddets position och lutning med ett enda kommando. | Flyttar ett skydd och dess lutning till målpositionerna med ett enda kommando. |
| 952209625 | `component::shelly::services::set_cover_position_and_tilt::fields::position::description` | Target position of the cover. 0 means closed, 100 means fully open. | Målposition för solskyddet. 0 betyder helt stängt, 100 betyder helt öppet. | Skyddets målposition. 0 betyder stängt, 100 betyder helt öppet. |
| 952209627 | `component::shelly::services::set_cover_position_and_tilt::fields::tilt_position::description` | Target tilt position of the cover. 0 means closed, 100 means fully open. | Mållutning för solskyddet. 0 betyder stängt, 100 betyder helt öppet. | Skyddets mållutning. 0 betyder stängt, 100 betyder helt öppet. |
| 952209629 | `component::shelly::services::set_cover_position_and_tilt::name` | Set cover position and tilt | Ställ in solskyddets position och lutning | Ställ in skyddets position och lutning |
| 952240103 | `component::lametric::config::step::press_button_timeout::description` | The button on the LaMetric device was not pressed in time. Submit to try again. | Knappen på LaMetric-enheten trycktes inte på i tid. Skicka för att försöka igen. | Knappen på LaMetric-enheten trycktes inte in i tid. Skicka för att försöka igen. |
| 952245446 | `component::knx::config_panel::validation_error::enum_dpt_required` | An enum data point type is required. | Datapunkttypen måste väljas från listan. | En datapunkttyp för uppräkning krävs. |
| 952245452 | `component::knx::config_panel::validation_error::expected_type_or_one_of` | Expected type: {expected}, or one of: {values}. | Förväntad typ: {expected}, eller något av följande: {values}. | Förväntad typ: {expected}, eller någon av: {values}. |
| 952245484 | `component::knx::config_panel::validation_error::select_option_not_a_mapping` | Each option must be a dictionary. | Varje alternativ måste anges som en mappning. | Varje val måste vara en ordbok. |
| 952305332 | `component::google_generative_ai_conversation::config_subentries::ai_task_data::step::set_options::data_description::temperature` | Only sent for older Gemini models and non-Gemini models. Newer Gemini models and the latest text aliases use model defaults; your saved setting is kept. | Skickas bara för äldre Gemini-modeller och modeller som inte är Gemini. Nyare Gemini-modeller och de senaste aliasen för textmodeller använder modellens standardvärden. Den sparade inställningen behålls. | Skickas bara för äldre modeller av Gemini och modeller som inte är Gemini. Nyare modeller av Gemini och de senaste textaliasen använder modellens standardvärden. Den sparade inställningen behålls. |
| 952305333 | `component::google_generative_ai_conversation::config_subentries::ai_task_data::step::set_options::data_description::thinking_budget` | Token budget for model reasoning (Gemini 2.5 only). Use -1 for automatic or 0 to disable (not available for Gemini 2.5 Pro). | Tokenbudget för modellens resonemang (endast Gemini 2.5). Använd -1 för automatiskt läge eller 0 för att inaktivera resonemanget (inte tillgängligt för Gemini 2.5 Pro). | Tokenbudget för modellresonemang (endast Gemini 2.5). Använd -1 för automatiskt eller 0 för att inaktivera (ej tillgängligt för Gemini 2.5 Pro). |

Nästa aktiva nyckel-ID: **952061500**. Aktiv granskning återstår för **203** delta-poster; **2735** matchar tidigare granskningar och **371** har följdgranskats.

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
