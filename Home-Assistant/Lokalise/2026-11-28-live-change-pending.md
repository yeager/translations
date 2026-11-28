# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 947119394 | `component::wattwaechter::entity::sensor::reactive_energy_quadrant_2::name` | Reactive energy quadrant II | Reaktiv energi, kvadrant II | Kvadrant II för reaktiv energi |
| 947119395 | `component::wattwaechter::entity::sensor::reactive_energy_quadrant_3::name` | Reactive energy quadrant III | Reaktiv energi, kvadrant III | Kvadrant III för reaktiv energi |
| 947171649 | `component::knx::config_panel::common::filter::pin_selected` | Pin selected items | Fäst markerade objekt | Fäst valda objekt |
| 947171651 | `component::knx::config_panel::common::filter::scroll_to_selection` | Scroll to selection | Rulla till markeringen | Bläddra till markeringen |
| 947171665 | `component::knx::config_panel::common::sort::title` | Sort | Sortering | Sortera |
| 947274368 | `component::portainer::services::prune_build_cache::fields::all::description` | If true (default), prune all unused build cache. If false, only prune dangling build cache. | Om värdet är sant, vilket är standardvärdet, rensas all oanvänd byggcache. Om värdet är falskt rensas endast fristående byggcache. | Om värdet är sant, vilket är standardvärdet, rensas all oanvänd byggcache. Om värdet är falskt rensas bara hängande byggcache. |
| 947274373 | `component::portainer::services::prune_build_cache::fields::until::name` | Until | Äldre än | Fram till |
| 947770508 | `component::mealie::selector::parser::options::brute` | Brute force | Uttömmande metod | Bruteforce |
| 947803219 | `component::litellm::config_subentries::stt::initiate_flow::reconfigure` | Reconfigure speech-to-text service | Konfigurera om tjänsten för tal-till-text | Konfigurera om tjänsten för tal till text |
| 947803220 | `component::litellm::config_subentries::stt::initiate_flow::user` | Add speech-to-text service | Lägg till en tjänst för tal-till-text | Lägg till tjänst för tal-till-text |
| 947803229 | `component::litellm::config_subentries::stt::step::init::description` | Select the speech-to-text model. The transcription language is selected in the Assist pipeline. LiteLLM does not report language capabilities for individual backend models. | Välj en tal-till-text-modell. Språket för transkriberingen väljs i Assist-pipelinen. LiteLLM rapporterar inte vilka språk de enskilda modellerna i tjänsten stöder. | Välj modellen för tal till text. Språket för transkribering väljs i Assist-pipelinen. LiteLLM rapporterar inte språkfunktioner för enskilda modeller från tjänsten. |
| 947806946 | `component::teslemetry::config_subentries::vehicle::error::confirm_timeout` | The key was not confirmed on the vehicle's touchscreen in time. Select Submit, tap a key card, then confirm the prompt on the vehicle's touchscreen. | Nyckeln bekräftades inte i tid på fordonets pekskärm. Välj Skicka, blippa ett nyckelkort och bekräfta sedan uppmaningen på fordonets pekskärm. | Nyckeln bekräftades inte i tid på fordonets pekskärm. Välj Skicka, håll fram ett nyckelkort och bekräfta sedan uppmaningen på fordonets pekskärm. |
| 947806948 | `component::teslemetry::config_subentries::vehicle::error::pair_denied` | The key was declined on the vehicle's touchscreen. Select Submit and tap a key card to try again. | Nyckeln avvisades på fordonets pekskärm. Välj Skicka och blippa ett nyckelkort för att försöka igen. | Nyckeln avvisades på fordonets pekskärm. Välj Skicka och håll fram ett nyckelkort för att försöka igen. |
| 947806949 | `component::teslemetry::config_subentries::vehicle::error::tap_timeout` | The key card was not tapped in time. Select Submit and tap a key card within 30 seconds. | Nyckelkortet blippades inte i tid. Välj Skicka och blippa ett nyckelkort inom 30 sekunder. | Nyckelkortet hölls inte fram i tid. Välj Skicka och håll fram ett nyckelkort inom 30 sekunder. |
| 947822049 | `component::sofar::config::step::reconfigure_serial::description` | Reach this inverter over a serial port wired to its RS485 terminals. | Anslut till växelriktaren via en seriell port som är ansluten till dess RS485-plintar. | Anslut till växelriktaren via en serieport som är ansluten till dess RS485-anslutningar. |
| 948436514 | `component::music_assistant::exceptions::dashboard_invalid_media_type::message` | Dashboard displays only accept the media content type {expected}, got {media_type}. | Instrumentpanelsskärmar accepterar bara medietypen {expected}, men fick {media_type}. | Instrumentpanelsskärmar accepterar bara medieinnehållstypen {expected}, men fick {media_type}. |
| 948436606 | `component::hydroquebec_peak::entity::sensor::event_begin::name` | Peak event begins | Effekttoppsperiodens starttid | Effekttopphändelsen börjar |
| 948436607 | `component::hydroquebec_peak::entity::sensor::event_end::name` | Peak event ends | Effekttoppsperiodens sluttid | Effekttopphändelsen slutar |
| 948513094 | `component::scorpiontrack::config::step::reconfigure::data::share_token` | Share URL or token | URL eller token för delad plats | Dela URL eller token |
| 948513095 | `component::scorpiontrack::config::step::reconfigure::data_description::share_token` | Paste the full ScorpionTrack shared-location URL or just the token itself. | Klistra in hela URL:en för den delade ScorpionTrack-platsen eller bara dess token. | Klistra in hela ScorpionTrack-URL:en för den delade platsen eller bara själva token. |
| 948856256 | `component::unifiprotect::issues::hdr_switch_removed::title` | HDR mode switch removed | HDR-lägesomkopplaren har tagits bort | HDR-lägesomkopplare borttagen |
| 949147523 | `component::bosch_shc::entity::button::reset_tamper::name` | Reset tamper | Återställ manipuleringsstatus | Återställ manipulationsskydd |
| 949450428 | `component::homekit_controller::entity::button::clear_hold::name` | Clear hold | Återuppta schema | Rensa fasthållning |
| 949464898 | `component::monarch_money::entity::sensor::budget_actual::name` | Budget actual | Faktiskt utfall för budget | Faktiskt budgetbelopp |

Nästa aktiva nyckel-ID: **947119394**. Aktiv granskning återstår för **299** delta-poster; **2639** matchar tidigare granskningar och **371** har följdgranskats.
