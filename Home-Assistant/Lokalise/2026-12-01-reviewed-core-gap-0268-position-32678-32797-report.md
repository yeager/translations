# Home Assistant Core – granskning 0268 (position 32 678–32 797)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster jämförda rad för rad mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), rapporthistorik och svensk måltext. 79 direkta källmatchningar, 36 referenser och 5 historiska poster utan aktuell källväg.
- 33 referenser matchar sina liveägare. Tre alias behåller kontextspecifika mål: robotläget `Stop` → `Stopp` (inte handlingsknappen `Stoppa`), röksensorns `Clear` → `Ingen rök upptäckt` och `Detected` → `Upptäckt` (skilda från kolmonoxidägarens formuleringar). Dessa dokumenteras men ingår inte som generiska referensalias i TM.
- Alla poster fanns i tidigare rapporter. 24 svenska mål avvek från snapshots och kontrollerades på nytt; nya textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 103 aktiva direkta, skrivbara mål markerades verifierade (`is_unverified=false`) med API-readback. 12 aktiva alias gav HTTP 400 vid flaggning eftersom Lokalise behandlar dem som referensfält; deras text/ägare kontrollerades via API och de rapporteras separat. Fem utan aktiv källväg lämnades omarkerade.
- Hunspell flaggor: `Fry`, `MPU-spänning`, `Skrynkelreducering`, `Slim`, `Storage-integrationen`, `Storage-kontot`; tekniska namn och komponent-/produktord.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` tar endast TMX-data; rapport och evidens sparas i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes i spannet. 103 verifieringsflaggor bekräftades; 12 referensfält kunde inte flaggas via API men verifierades mot ägare.

## 36 referenser granskade

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::smartthings::entity::sensor::oven_machine_state::state::paused` | `common::state::paused` | Pausad | Ägarmatch |
| `component::smartthings::entity::sensor::oven_machine_state::state::running` | `component::smartthings::entity::sensor::dishwasher_machine_state::state::run` | Körs | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::charging` | `common::state::charging` | Laddar | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::idle` | `common::state::idle` | Inaktiv | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::off` | `common::state::off` | Av | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::pause` | `common::state::paused` | Pausad | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::auto` | `common::state::auto` | Auto | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::manual` | `common::state::manual` | Manuell | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::stop` | `common::action::stop` | Stopp | Avvikande men kontextgranskat; separat mål |
| `component::smartthings::entity::sensor::washer_machine_state::state::pause` | `common::state::paused` | Pausad | Ägarmatch |
| `component::smartthings::entity::sensor::washer_machine_state::state::run` | `component::smartthings::entity::sensor::dishwasher_machine_state::state::run` | Körs | Ägarmatch |
| `component::smartthings::entity::sensor::washer_machine_state::state::stop` | `common::state::stopped` | Stoppad | Ägarmatch |
| `component::smartthings::entity::sensor::smoke_detector::state::clear` | `component::smartthings::entity::sensor::carbon_monoxide_detector::state::clear` | Ingen rök upptäckt | Avvikande men kontextgranskat; separat mål |
| `component::smartthings::entity::sensor::smoke_detector::state::detected` | `component::smartthings::entity::sensor::carbon_monoxide_detector::state::detected` | Upptäckt | Avvikande men kontextgranskat; separat mål |
| `component::smartthings::entity::sensor::smoke_detector::state::tested` | `component::smartthings::entity::sensor::carbon_monoxide_detector::state::tested` | Testad | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_turbo_mode::state::off` | `common::state::off` | Av | Ägarmatch |
| `component::smartthings::entity::sensor::robot_cleaner_turbo_mode::state::on` | `common::state::on` | På | Ägarmatch |
| `component::smartthings::entity::sensor::washer_job_state::state::cooling` | `component::smartthings::entity::sensor::dishwasher_job_state::state::cooling` | Nedkylning | Ägarmatch |
| `component::smartthings::entity::sensor::washer_job_state::state::drying` | `component::smartthings::entity::sensor::dishwasher_job_state::state::drying` | Torkning | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_machine_state::state::pause` | `common::state::paused` | Pausad | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_machine_state::state::run` | `component::smartthings::entity::sensor::dishwasher_machine_state::state::run` | Körs | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_machine_state::state::stop` | `common::state::stopped` | Stoppad | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::cooling` | `component::smartthings::entity::sensor::dishwasher_job_state::state::cooling` | Nedkylning | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::delay_wash` | `component::smartthings::entity::sensor::washer_job_state::state::delay_wash` | Fördröjd tvätt | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::drying` | `component::smartthings::entity::sensor::dishwasher_job_state::state::drying` | Torkning | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::finished` | `component::smartthings::entity::sensor::oven_job_state::state::finished` | Slutförd | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::none` | `component::smartthings::entity::sensor::washer_job_state::state::none` | Ingen | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::weight_sensing` | `component::smartthings::entity::sensor::washer_job_state::state::weight_sensing` | Viktavkänning | Ägarmatch |
| `component::smartthings::entity::sensor::dryer_job_state::state::wrinkle_prevent` | `component::smartthings::entity::sensor::dishwasher_job_state::state::wrinkle_prevent` | Skrynkelreducering | Ägarmatch |
| `component::azure_storage::config::step::reauth_confirm::data::storage_account_key` | `component::azure_storage::config::step::user::data::storage_account_key` | Lagringskontots åtkomstnyckel | Ägarmatch |
| `component::azure_storage::config::step::reauth_confirm::data_description::storage_account_key` | `component::azure_storage::config::step::user::data_description::storage_account_key` | Åtkomstnyckeln för lagringskontot som används för autentisering | Ägarmatch |
| `component::azure_storage::config::step::reconfigure::data::container_name` | `component::azure_storage::config::step::user::data::container_name` | Containerns namn | Ägarmatch |
| `component::azure_storage::config::step::reconfigure::data::storage_account_key` | `component::azure_storage::config::step::user::data::storage_account_key` | Lagringskontots åtkomstnyckel | Ägarmatch |
| `component::azure_storage::config::step::reconfigure::data_description::container_name` | `component::azure_storage::config::step::user::data_description::container_name` | Namnet på lagringscontainern som ska användas. Den skapas om den inte redan finns. | Ägarmatch |
| `component::azure_storage::config::step::reconfigure::data_description::storage_account_key` | `component::azure_storage::config::step::user::data_description::storage_account_key` | Åtkomstnyckeln för lagringskontot som används för autentisering | Ägarmatch |
| `component::mqtt::options::error::client_key_error` | `component::mqtt::config::error::client_key_error` | Den privata nyckelfilen eller det angivna lösenordet är ogiltigt. | Ägarmatch |

## 24 historiskt ändrade måltexter

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::smartthings::entity::sensor::oven_mode::state::microwave_plus_hot_blast_2` | Mikrovågor med varmluft 2 / Mikrovågsfunktion med varmluft 2 | Mikrovågsfunktion med varmluft 2 | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_mode::state::slow_cook` | Långkok / Långsam tillagning | Långsam tillagning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_mode::state::warming` | Uppvärmning / Varmhållning | Varmhållning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_job_state::state::finished` | Klar / Slutförd | Slutförd | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_job_state::state::ready` | Klar / Redo | Redo | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_job_state::state::time_hold_preheat` | Hålltid förvärmning / Tidsinställd förvärmning | Tidsinställd förvärmning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_machine_state::state::ready` | Klar / Redo | Redo | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::homing` | Målsökning / Återgår till laddstationen | Återgår till laddstationen | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_movement::state::point` | Punkt / Punktstädning | Punktstädning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::map` | Karta / Kartläggning | Kartläggning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::part` | Delstädning / Delvis | Delstädning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::repeat` | Upprepa / Upprepad städning | Upprepad städning | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::robot_cleaner_cleaning_mode::state::stop` | Stopp / Stoppa | Stopp | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::smoke_detector::state::clear` | Ingen rök upptäckt / Klar | Ingen rök upptäckt | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::smoke_detector::state::detected` | Detekterad / Upptäckt | Upptäckt | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::washer_job_state::state::ai_spin` | AI-centrifugering / AI-snurr | AI-centrifugering | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dryer_job_state::state::finished` | Klar | Slutförd | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dryer_job_state::state::sanitizing` | Desinficering / Sanering | Desinficering | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::azure_storage::config::step::reauth_confirm::description` | Ange en ny nyckel för lagringskonto. / Ange en ny åtkomstnyckel för lagringskontot. | Ange en ny åtkomstnyckel för lagringskontot. | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::azure_storage::config::step::reconfigure::title` | Konfigurera om Azure Storage-kontot / Konfigurera om Azure lagringskonto | Konfigurera om Azure Storage-kontot | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::pglab::entity::sensor::runtime::name` | Drifttid / Körtid | Drifttid | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::music_assistant::selector::media_type::options::podcast` | Podcast / Podd | Podd | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::mqtt::config::error::client_key_error` | Den privata nyckelfilen eller det angivna lösenordet är ogiltigt. / Ogiltig privat nyckelfil eller ogiltigt lösenord har angetts | Den privata nyckelfilen eller det angivna lösenordet är ogiltigt. | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |
| `component::mqtt::options::error::client_key_error` | Ogiltig privat nyckelfil eller ogiltigt lösenord har angetts | Den privata nyckelfilen eller det angivna lösenordet är ogiltigt. | Granskad mot aktuell engelska källa och integrationens kontext; nuvarande lydelse behålls. |

## 5 äldre nycklar utan aktiv Core-källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::smartthings::entity::sensor::washer_job_state::state::ai_rise` | AI rise | AI stiger | Ingen aktiv källväg i Core-revisionen; lämnas omarkerad och utanför verifierad TM. |
| `component::azure_storage::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Ingen aktiv källväg i Core-revisionen; lämnas omarkerad och utanför verifierad TM. |
| `component::azure_storage::config::abort::reconfigure_successful` | Reconfiguration was successful | Omkonfigureringen lyckades | Ingen aktiv källväg i Core-revisionen; lämnas omarkerad och utanför verifierad TM. |
| `component::mqtt::config::step::broker::data::client_key_password` | Password | Lösenord | Ingen aktiv källväg i Core-revisionen; lämnas omarkerad och utanför verifierad TM. |
| `component::mqtt::config::step::broker::data_description::client_key_password` | The password for the private key file (if set). | Lösenordet för den privata nyckelfilen (om inställt). | Ingen aktiv källväg i Core-revisionen; lämnas omarkerad och utanför verifierad TM. |

## Fortsättning

Nästa råposition: **32 798**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
