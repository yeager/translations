# Avstämning av återstående HA Core liveändringar · 2026-11-28

Alla 15 poster som återstod i aktiv livekö matchade exakt tidigare godkända käll- och måltexter i sparade QA/readback-rapporter. Nyckel-ID, engelska och svenska kontrollerades dessutom direkt i Lokalise API och mot kanonisk HA-TMX. Alla 15 TMX-par fanns redan; ingen text- eller minnesändring behövdes.

| ID | Fullständig nyckel | Engelska | Svenska verifierad | Granskningskälla |
|---:|---|---|---|---|
| 985818030 | `component::litellm::config_subentries::tts::step::init::description` | Select the text-to-speech model and voice. LiteLLM does not report language capabilities for individual backend models. | Välj text-till-tal-modell och röst. LiteLLM anger inte vilka språk som stöds av enskilda modeller i de bakomliggande tjänsterna. | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102166 | `component::google_health::entity::sensor::active_zone_minutes::name` | Active zone minutes | Aktiva zonminuter | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102167 | `component::google_health::entity::sensor::cardio_active_zone_minutes::name` | Cardio active zone minutes | Aktiva zonminuter i konditionszonen | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102168 | `component::google_health::entity::sensor::elevation::name` | Elevation | Total stigning | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102169 | `component::google_health::entity::sensor::fat_burn_active_zone_minutes::name` | Fat burn active zone minutes | Aktiva zonminuter i fettförbränningszonen | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102172 | `component::google_health::entity::sensor::peak_active_zone_minutes::name` | Peak active zone minutes | Aktiva zonminuter i toppzonen | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986102174 | `component::google_health::entity::sensor::vigorous_activity::name` | Vigorous activity | Ansträngande aktivitet | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986201708 | `component::zha::exceptions::no_warning_device::message` | Device {ieee} is not an IAS warning device, so this action cannot be performed. | Enheten {ieee} är inte en IAS-varningsenhet, så åtgärden kan inte utföras. | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986392312 | `component::evohome::exceptions::mode_unknown::message` | The mode `{mode}` is not a valid system mode | Läget `{mode}` är inte ett giltigt systemläge | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986436841 | `component::teslemetry::exceptions::update_failed_missing_scopes::message` | Tesla authorization is missing the permissions to read vehicle data | Tesla-auktoriseringen saknar behörighet att läsa fordonsdata | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986436843 | `component::teslemetry::issues::missing_scopes::title` | Tesla authorization is missing permissions | Tesla-auktoriseringen saknar behörighet | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986446935 | `component::broadlink::exceptions::invalid_rf_timings::message` | Broadlink devices cannot transmit these RF timings | Broadlink-enheter kan inte sända RF-signaler med dessa tider för pulser och pauser. | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986488181 | `component::infrared::common::infrared_receiver_entity_id_description` | The infrared receiver entity to use for receiving signals. | Entiteten för den infraröda mottagaren som ska användas för att ta emot signaler. | 2026-11-27-core-68537-68656-tmx-updates.json (saved-and-read-back) |
| 986788155 | `component::marketplace::exceptions::resource_archive_without_resource::message` | {file} has no {resource} in its root or in a folder at its root. | {file} innehåller ingen {resource} i rotkatalogen eller i en mapp direkt under den. | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |
| 986810238 | `component::tuya::entity::binary_sensor::total_overpower::name` | Total overpower | För hög total effekt | 2026-11-28-reviewed-core-75617-75736-tmx-updates.json (saved-and-read-back) |

## Korrigerad köstatus

Av de 3 310 liveposterna matchar 2 797 en tidigare granskning utan efterföljande ändring, 512 har följdgranskats och 0 aktiva delta återstår. En separat Willow-nyckel saknar aktuell källtext och ligger kvar som upstream-uppföljning. Tre UniFi Protect-tamperposter återställdes från felaktig följdgranskningsklassificering till tidigare exakt granskning.
