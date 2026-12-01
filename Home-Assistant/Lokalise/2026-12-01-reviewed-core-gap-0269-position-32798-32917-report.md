# Home Assistant Core – granskning 0269 (position 32 798–32 917)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster jämförda rad för rad mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), historik och svensk måltext. 53 direkta källmatchningar, 59 referenser och 8 historiska poster utan aktiv källväg.
- Alla 59 referenser matchar sina 29 liveägare på engelska och svenska.
- Alla poster fanns i tidigare rapporter. 28 svenska mål skiljde sig från historiska snapshots och granskades på nytt. Samtliga behölls; textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- Alla 53 fristående aktiva mål markerades verifierade (`is_unverified=false`) med API GET-readback. 59 alias verifierades genom ägarreadback; åtta saknade källvägar lämnades omarkerade och utanför TM.
- Hunspell flaggor: `Hallsensorns`, `Sondtemperatur`, `VoIP`, `configuration.yaml-fil`, `example`, `pyLoad`, `pyLoad-webbgränssnittet`; tekniska namn, brand och YAML-/URL-fragment.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` får endast TMX-data; rapport och evidens sparas i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes. 53 aktiva mål verifierades med API-readback.

## 59 referenser verifierade mot liveägare

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::habitica::services::create_reward::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::create_reward::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |
| `component::habitica::services::create_reward::fields::config_entry::name` | `component::habitica::common::config_entry_name` | Välj karaktär | Ägare matchar |
| `component::habitica::services::create_reward::fields::cost::name` | `component::habitica::common::cost_name` | Kostnad | Ägare matchar |
| `component::habitica::services::create_reward::fields::name::description` | `component::habitica::common::name_description` | Titeln för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::create_reward::fields::name::name` | `component::habitica::common::task_name` | Uppgiftens namn | Ägare matchar |
| `component::habitica::services::create_reward::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::create_reward::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Ägare matchar |
| `component::habitica::services::create_reward::fields::tag::description` | `component::habitica::common::tag_description` | Lägg till taggar på Habitica-uppgiften. Om en tagg inte redan finns skapas den. | Ägare matchar |
| `component::habitica::services::create_reward::fields::tag::name` | `component::habitica::common::tag_options_name` | Taggar | Ägare matchar |
| `component::habitica::services::create_reward::sections::developer_options::description` | `component::habitica::common::developer_options_description` | Ytterligare funktioner tillgängliga i utvecklarläget. | Ägare matchar |
| `component::habitica::services::create_reward::sections::developer_options::name` | `component::habitica::common::developer_options_name` | Alternativ för utvecklare | Ägare matchar |
| `component::habitica::services::update_habit::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::update_habit::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |
| `component::habitica::services::update_habit::fields::config_entry::name` | `component::habitica::common::config_entry_name` | Välj karaktär | Ägare matchar |
| `component::habitica::services::update_habit::fields::frequency::description` | `component::habitica::common::frequency_description` | Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Ägare matchar |
| `component::habitica::services::update_habit::fields::frequency::name` | `component::habitica::common::frequency_name` | Återställningsintervall | Ägare matchar |
| `component::habitica::services::update_habit::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_habit::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Ägare matchar |
| `component::habitica::services::update_habit::fields::priority::description` | `component::habitica::common::priority_description` | Uppgiftens svårighetsgrad. | Ägare matchar |
| `component::habitica::services::update_habit::fields::priority::name` | `component::habitica::common::priority_name` | Svårighetsgrad | Ägare matchar |
| `component::habitica::services::update_habit::fields::remove_tag::description` | `component::habitica::common::remove_tag_description` | Ta bort taggar från Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_habit::fields::remove_tag::name` | `component::habitica::common::remove_tag_name` | Ta bort taggar | Ägare matchar |
| `component::habitica::services::update_habit::fields::rename::description` | `component::habitica::common::rename_description` | Titeln för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_habit::fields::rename::name` | `component::habitica::common::rename_name` | Byt namn | Ägare matchar |
| `component::habitica::services::update_habit::fields::tag::description` | `component::habitica::common::tag_description` | Lägg till taggar på Habitica-uppgiften. Om en tagg inte redan finns skapas den. | Ägare matchar |
| `component::habitica::services::update_habit::fields::tag::name` | `component::habitica::common::tag_name` | Lägg till taggar | Ägare matchar |
| `component::habitica::services::update_habit::fields::task::description` | `component::habitica::common::task_description` | Ange namnet på uppgiften som ska uppdateras, eller dess uppgifts-ID. | Ägare matchar |
| `component::habitica::services::update_habit::fields::task::name` | `component::habitica::common::task_name` | Uppgiftens namn | Ägare matchar |
| `component::habitica::services::update_habit::fields::up_down::description` | `component::habitica::common::up_down_description` | Om vanan är bra och givande (positiv), dålig och straffande (negativ), eller både och. | Ägare matchar |
| `component::habitica::services::update_habit::fields::up_down::name` | `component::habitica::common::up_down_name` | Belöningar eller förluster | Ägare matchar |
| `component::habitica::services::update_habit::sections::developer_options::description` | `component::habitica::common::developer_options_description` | Ytterligare funktioner tillgängliga i utvecklarläget. | Ägare matchar |
| `component::habitica::services::update_habit::sections::developer_options::name` | `component::habitica::common::developer_options_name` | Alternativ för utvecklare | Ägare matchar |
| `component::habitica::services::update_habit::sections::tag_options::description` | `component::habitica::common::tag_options_description` | Lägg till eller ta bort taggar på en uppgift. | Ägare matchar |
| `component::habitica::services::update_habit::sections::tag_options::name` | `component::habitica::common::tag_options_name` | Taggar | Ägare matchar |
| `component::pyload::config::step::reconfigure::data::url` | `common::config_flow::data::url` | URL | Ägare matchar |
| `component::pyload::config::step::reconfigure::data_description::url` | `component::pyload::config::step::user::data_description::url` | Ange hela webbadressen till pyLoad-webbgränssnittet (URL), inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuell sökväg.<br>Exempel: `{example_url}` | Ägare matchar |
| `component::pyload::config::step::user::data::url` | `common::config_flow::data::url` | URL | Ägare matchar |
| `component::switch::entity_component::outlet::state::off` | `common::state::off` | Av | Ägare matchar |
| `component::switch::entity_component::outlet::state::on` | `common::state::on` | På | Ägare matchar |
| `component::switch::entity_component::switch::state::off` | `common::state::off` | Av | Ägare matchar |
| `component::switch::entity_component::switch::state::on` | `common::state::on` | På | Ägare matchar |
| `component::habitica::services::create_habit::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::create_habit::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |
| `component::habitica::services::create_habit::fields::config_entry::name` | `component::habitica::common::config_entry_name` | Välj karaktär | Ägare matchar |
| `component::habitica::services::create_habit::fields::frequency::description` | `component::habitica::common::frequency_description` | Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Ägare matchar |
| `component::habitica::services::create_habit::fields::frequency::name` | `component::habitica::common::frequency_name` | Återställningsintervall | Ägare matchar |
| `component::habitica::services::create_habit::fields::name::description` | `component::habitica::common::name_description` | Titeln för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::create_habit::fields::name::name` | `component::habitica::common::task_name` | Uppgiftens namn | Ägare matchar |
| `component::habitica::services::create_habit::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::create_habit::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Ägare matchar |
| `component::habitica::services::create_habit::fields::priority::description` | `component::habitica::common::priority_description` | Uppgiftens svårighetsgrad. | Ägare matchar |
| `component::habitica::services::create_habit::fields::priority::name` | `component::habitica::common::priority_name` | Svårighetsgrad | Ägare matchar |
| `component::habitica::services::create_habit::fields::tag::description` | `component::habitica::common::tag_description` | Lägg till taggar på Habitica-uppgiften. Om en tagg inte redan finns skapas den. | Ägare matchar |
| `component::habitica::services::create_habit::fields::tag::name` | `component::habitica::common::tag_options_name` | Taggar | Ägare matchar |
| `component::habitica::services::create_habit::fields::up_down::description` | `component::habitica::common::up_down_description` | Om vanan är bra och givande (positiv), dålig och straffande (negativ), eller både och. | Ägare matchar |
| `component::habitica::services::create_habit::fields::up_down::name` | `component::habitica::common::up_down_name` | Belöningar eller förluster | Ägare matchar |
| `component::habitica::services::create_habit::sections::developer_options::description` | `component::habitica::common::developer_options_description` | Ytterligare funktioner tillgängliga i utvecklarläget. | Ägare matchar |
| `component::habitica::services::create_habit::sections::developer_options::name` | `component::habitica::common::developer_options_name` | Alternativ för utvecklare | Ägare matchar |

## 28 historiskt ändrade måltexter

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::habitica::selector::frequency::options::daily` | Daglig / Dagligen | Dagligen | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::selector::frequency::options::monthly` | Månadsvis / Månatlig | Månadsvis | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::selector::frequency::options::weekly` | Varje vecka / Veckovis | Veckovis | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::selector::frequency::options::yearly` | Årlig / Årligen | Årligen | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::counter_down::description` | Minska räknaren för en negativ vana. / Uppdatera nedräkningen av en negativ vana. | Minska räknaren för en negativ vana. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::counter_down::name` | Justera negativ räknare / Justera räknaren för negativa vanor | Justera räknaren för negativa vanor | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::counter_up::description` | Uppdatera uppräkningen av en positiv vana. / Öka räknaren för en positiv vana. | Öka räknaren för en positiv vana. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::counter_up::name` | Justera positiv räknare / Justera räknaren för positiva vanor | Justera räknaren för positiva vanor | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::frequency::description` | Det intervall som vanans räknare ska återställas: dagligen (i början av en ny dag), veckovis (efter söndag kväll) eller månadsvis (i början av en ny månad). / Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::update_habit::fields::frequency::name` | Återställning av räknare / Återställningsintervall | Återställningsintervall | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::pyload::config::step::reconfigure::data_description::url` | Ange den fullständiga URL:en till ditt pyLoad-webbgränssnitt, inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuellt sökvägsprefix.<br>Exempel: `{example_url}` / Ange hela webbadressen till pyLoad-webbgränssnittet (URL), inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuell sökväg.<br>Exempel: `{example_url}` | Ange hela webbadressen till pyLoad-webbgränssnittet (URL), inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuell sökväg.<br>Exempel: `{example_url}` | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::pyload::config::step::user::data_description::url` | Ange den fullständiga URL:en till ditt pyLoad-webbgränssnitt, inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuellt sökvägsprefix.<br>Exempel: `{example_url}` / Ange hela webbadressen till pyLoad-webbgränssnittet (URL), inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuell sökväg.<br>Exempel: `{example_url}` | Ange hela webbadressen till pyLoad-webbgränssnittet (URL), inklusive protokoll (HTTP eller HTTPS), värdnamn eller IP-adress, port (pyLoad använder 8000 som standard) och eventuell sökväg.<br>Exempel: `{example_url}` | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::clock_failed` | Klockan fungerar inte. / Klockan har misslyckats | Klockan fungerar inte. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::flow_failed` | Fel på vattenflödet. / Vattenflödet har misslyckats | Fel på vattenflödet. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::gfci_test_failed` | Jordfelstestet har misslyckats / Testet av jordfelsbrytaren misslyckades. | Testet av jordfelsbrytaren misslyckades. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::heater_dry` | Värmaren saknar vatten. / Värmaren är torr | Värmaren saknar vatten. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::heater_may_be_dry` | Värmaren kan sakna vatten. / Värmaren kan vara torr | Värmaren kan sakna vatten. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::hot_fault` | En pump verkar ha varit påslagen vid föregående start. / Värmefel | En pump verkar ha varit påslagen vid föregående start. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::low_flow` | För lågt vattenflöde. / Vattenflödet är lågt | För lågt vattenflöde. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::priming_mode` | Pumpens påfyllningsläge / Pumpfyllningsläge | Pumpens påfyllningsläge | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::pump_stuck` | En pump kan ha fastnat / En pump kan ha fastnat i påslaget läge. | En pump kan ha fastnat i påslaget läge. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::service_sensor_sync` | Sensorerna är osynkroniserade – kontakta service. / Sensorerna är osynkroniserade – kontakta support | Sensorerna är osynkroniserade – kontakta service. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::balboa::entity::event::fault::state_attributes::event_type::state::standby_mode` | Standby-läge (håll-läge) / Standbyläge (hålläge) | Standbyläge (hålläge) | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::nest::config::abort::already_in_progress` | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::voip::exceptions::non_tts_announcement::message` | VoIP har för närvarande inte stöd för meddelanden som inte använder talsyntes. / VoIP stöder för närvarande inte icke-TTS-meddelanden | VoIP har för närvarande inte stöd för meddelanden som inte använder talsyntes. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::common::frequency_description` | Det intervall som vanans räknare ska återställas: dagligen (i början av en ny dag), veckovis (efter söndag kväll) eller månadsvis (i början av en ny månad). / Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::common::frequency_name` | Återställning av räknare / Återställningsintervall | Återställningsintervall | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |
| `component::habitica::services::create_habit::fields::frequency::description` | Det intervall som vanans räknare ska återställas: dagligen (i början av en ny dag), veckovis (efter söndag kväll) eller månadsvis (i början av en ny månad). / Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Hur ofta vanans räknare återställs: dagligen i början av en ny dag, veckovis efter söndagsnatten eller månadsvis i början av en ny månad. | Granskad mot aktuell engelska källa och integrationens UI-kontext; nuvarande lydelse behålls. |

## 8 historiska poster utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::nut::device_automation::action_type::outlet_1_load_off` | Power outlet 1 off | Stäng av uttag 1 | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::nut::device_automation::action_type::outlet_1_load_on` | Power outlet 1 on | Slå på uttag 1 | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::nut::device_automation::action_type::outlet_2_load_off` | Power outlet 2 off | Stäng av uttag 2 | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::nut::device_automation::action_type::outlet_2_load_on` | Power outlet 2 on | Slå på uttag 2 | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::smartthings::config::abort::cloud_not_enabled` | Please make sure you run Home Assistant with `{default_config}` enabled in your configuration.yaml. | Se till att du kör Home Assistant med `{default_config}` aktiverat i din configuration.yaml-fil. | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::nest::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::habitica::common::difficulty_description` | The difficulty of the task. | Uppgiftens svårighetsgrad. | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |
| `component::habitica::common::difficulty_name` | Difficulty | Svårighetsgrad | Ingen aktiv källväg; historiskt mål dokumenteras men lämnas utanför verifierad TM. |

## Fortsättning

Nästa råposition: **32 918**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
