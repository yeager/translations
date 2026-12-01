# Home Assistant Core – granskning 0270 (position 32 918–33 037)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster jämförda rad för rad mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), historik och svensk måltext. 63 direkta källmatchningar, 55 referenser och 2 äldre poster utan aktiv källväg.
- Alla 55 referenser matchar sina 45 liveägare på engelska och svenska.
- Alla poster fanns i tidigare rapporter. 36 svenska mål skiljde sig från snapshots och granskades på nytt; textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- Alla 63 fristående aktiva mål markerades verifierade (`is_unverified=false`) med API GET-readback. 55 alias verifierades genom ägarreadback; två äldre OneDrive-nycklar utan källväg lämnades omarkerade och utanför TM.
- Hunspell flaggor: `HCU1`, `OneDrive-appmappen`, `PD-felsökning`, `Repeaterläge`, `allowlist`, `external`, `dirs`, `configuration.yaml`, `example`, `path`, `jpg`, `message`, `size`, `target`; tekniska namn, kod-/YAML-/URL-delar och produkt-/parametertermer.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` tar endast TMX-data; rapport och evidens sparas i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes. Alla 63 direkta aktiva mål verifierades med API-readback.

## 55 referenser verifierade mot liveägare

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::homee::entity::select::repeater_mode::state::off` | `common::state::off` | Av | Ägare matchar |
| `component::habitica::services::update_todo::fields::add_checklist_item::description` | `component::habitica::common::add_checklist_item_description` | Punkterna som ska läggas till i uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_todo::fields::add_checklist_item::name` | `component::habitica::common::add_checklist_item_name` | Lägg till checklistpunkter | Ägare matchar |
| `component::habitica::services::update_todo::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::update_todo::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |
| `component::habitica::services::update_todo::fields::clear_reminder::description` | `component::habitica::common::clear_reminder_description` | Ta bort alla påminnelser från en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_todo::fields::clear_reminder::name` | `component::habitica::common::clear_reminder_name` | Rensa alla påminnelser | Ägare matchar |
| `component::habitica::services::update_todo::fields::config_entry::description` | `component::habitica::common::config_entry_description` | Välj det Habitica-konto där uppgiften ska uppdateras. | Ägare matchar |
| `component::habitica::services::update_todo::fields::config_entry::name` | `component::habitica::common::config_entry_name` | Välj karaktär | Ägare matchar |
| `component::habitica::services::update_todo::fields::date::description` | `component::habitica::common::date_description` | Uppgiftens förfallodatum. | Ägare matchar |
| `component::habitica::services::update_todo::fields::date::name` | `component::habitica::common::date_name` | Förfallodatum | Ägare matchar |
| `component::habitica::services::update_todo::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_todo::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Ägare matchar |
| `component::habitica::services::update_todo::fields::priority::description` | `component::habitica::common::priority_description` | Uppgiftens svårighetsgrad. | Ägare matchar |
| `component::habitica::services::update_todo::fields::priority::name` | `component::habitica::common::priority_name` | Svårighetsgrad | Ägare matchar |
| `component::habitica::services::update_todo::fields::reminder::description` | `component::habitica::common::reminder_description` | Lägg till påminnelser för en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_todo::fields::reminder::name` | `component::habitica::common::reminder_name` | Lägg till påminnelser | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_checklist_item::description` | `component::habitica::common::remove_checklist_item_description` | Ta bort punkter från uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_checklist_item::name` | `component::habitica::common::remove_checklist_item_name` | Ta bort checklistpunkter | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_reminder::description` | `component::habitica::common::remove_reminder_description` | Ta bort specifika påminnelser från en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_reminder::name` | `component::habitica::common::remove_reminder_name` | Ta bort påminnelser | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_tag::description` | `component::habitica::common::remove_tag_description` | Ta bort taggar från Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_todo::fields::remove_tag::name` | `component::habitica::common::remove_tag_name` | Ta bort taggar | Ägare matchar |
| `component::habitica::services::update_todo::fields::rename::description` | `component::habitica::common::rename_description` | Titeln för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_todo::fields::rename::name` | `component::habitica::common::rename_name` | Byt namn | Ägare matchar |
| `component::habitica::services::update_todo::fields::score_checklist_item::description` | `component::habitica::common::score_checklist_item_description` | Markera checklistpunkter i uppgiften som slutförda. | Ägare matchar |
| `component::habitica::services::update_todo::fields::score_checklist_item::name` | `component::habitica::common::score_checklist_item_name` | Markera checklistpunkter som slutförda | Ägare matchar |
| `component::habitica::services::update_todo::fields::tag::description` | `component::habitica::common::tag_description` | Lägg till taggar på Habitica-uppgiften. Om en tagg inte redan finns skapas den. | Ägare matchar |
| `component::habitica::services::update_todo::fields::tag::name` | `component::habitica::common::tag_name` | Lägg till taggar | Ägare matchar |
| `component::habitica::services::update_todo::fields::task::name` | `component::habitica::common::task_name` | Uppgiftens namn | Ägare matchar |
| `component::habitica::services::update_todo::fields::unscore_checklist_item::description` | `component::habitica::common::unscore_checklist_item_description` | Ångra att checklistpunkter har markerats som slutförda. | Ägare matchar |
| `component::habitica::services::update_todo::fields::unscore_checklist_item::name` | `component::habitica::common::unscore_checklist_item_name` | Markera checklistpunkter som ej slutförda | Ägare matchar |
| `component::habitica::services::update_todo::sections::checklist_options::description` | `component::habitica::common::checklist_options_description` | Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_todo::sections::checklist_options::name` | `component::habitica::common::checklist_options_name` | Checklista | Ägare matchar |
| `component::habitica::services::update_todo::sections::developer_options::description` | `component::habitica::common::developer_options_description` | Ytterligare funktioner tillgängliga i utvecklarläget. | Ägare matchar |
| `component::habitica::services::update_todo::sections::developer_options::name` | `component::habitica::common::developer_options_name` | Alternativ för utvecklare | Ägare matchar |
| `component::habitica::services::update_todo::sections::duedate_options::name` | `component::habitica::common::date_name` | Förfallodatum | Ägare matchar |
| `component::habitica::services::update_todo::sections::reminder_options::description` | `component::habitica::common::reminder_options_description` | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_todo::sections::reminder_options::name` | `component::habitica::common::reminder_options_name` | Påminnelser | Ägare matchar |
| `component::habitica::services::update_todo::sections::tag_options::description` | `component::habitica::common::tag_options_description` | Lägg till eller ta bort taggar på en uppgift. | Ägare matchar |
| `component::habitica::services::update_todo::sections::tag_options::name` | `component::habitica::common::tag_options_name` | Taggar | Ägare matchar |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::good` | `component::accuweather::entity::sensor::air_quality::state::good` | Bra | Ägare matchar |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::hazardous` | `component::accuweather::entity::sensor::air_quality::state::hazardous` | Hälsofarlig | Ägare matchar |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::moderate` | `component::accuweather::entity::sensor::air_quality::state::moderate` | Måttlig | Ägare matchar |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::unhealthy` | `component::accuweather::entity::sensor::air_quality::state::unhealthy` | Ohälsosam | Ägare matchar |
| `component::accuweather::entity::sensor::grass_pollen::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::accuweather::entity::sensor::mold_pollen::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::accuweather::entity::sensor::ragweed_pollen::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::accuweather::entity::sensor::tree_pollen::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::accuweather::entity::sensor::uv_index::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::accuweather::entity::sensor::uv_index_forecast::state_attributes::level::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::habitica::services::create_todo::fields::add_checklist_item::description` | `component::habitica::common::add_checklist_item_description` | Punkterna som ska läggas till i uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::create_todo::fields::add_checklist_item::name` | `component::habitica::common::checklist_options_name` | Checklista | Ägare matchar |
| `component::habitica::services::create_todo::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::create_todo::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |

## 36 historiskt ändrade måltexter

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::iron_os::entity::select::tip_type::state::pine_short` | Kort lödspets till Pinecil / Pinecil kort lödspets | Kort lödspets till Pinecil | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::iron_os::entity::select::tip_type::state::pts200` | Kort PTS200-lödspets / PTS200 kort lödspets | Kort PTS200-lödspets | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::iron_os::entity::sensor::operating_mode::state::initialisation_done` | Initialisering genomförd / Initialisering klar | Initialisering klar | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::homematicip_cloud::config::step::init::description` | Om du ska registrera en **Homematic IP HCU1**, tryck på knappen ovanpå enheten innan du fortsätter.<br><br>Registreringen måste slutföras inom 5 minuter. / Om du är på väg att registrera en **Homematic IP HCU1**, tryck på knappen ovanpå enheten innan du fortsätter. <br> <br> Registreringsprocessen måste slutföras inom 5 minuter. | Om du ska registrera en **Homematic IP HCU1**, tryck på knappen ovanpå enheten innan du fortsätter.<br><br>Registreringen måste slutföras inom 5 minuter. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::add_checklist_item_description` | De objekt som ska läggas till i en uppgifts checklista. / Punkterna som ska läggas till i uppgiftens checklista. | Punkterna som ska läggas till i uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::add_checklist_item_name` | Lägg till checklistpunkter / Lägg till i checklistan | Lägg till checklistpunkter | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::checklist_options_description` | Lägg till, ta bort eller uppdatera status för ett objekt på en uppgifts checklista. / Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::reminder_description` | Lägg till påminnelser för en Habitica-uppgift. / Lägg till påminnelser till en Habitica-uppgift. | Lägg till påminnelser för en Habitica-uppgift. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::reminder_options_description` | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. / Lägg till, ta bort eller rensa påminnelser om en Habitica-uppgift. | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::remove_checklist_item_description` | Ta bort objekt från en uppgifts checklista. / Ta bort punkter från uppgiftens checklista. | Ta bort punkter från uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::remove_checklist_item_name` | Ta bort checklistpunkter / Ta bort objekt | Ta bort checklistpunkter | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::score_checklist_item_description` | Markera checklistpunkter i uppgiften som slutförda. / Markera objekt från en uppgifts checklista som slutförda. | Markera checklistpunkter i uppgiften som slutförda. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::score_checklist_item_name` | Markera checklistpunkter som slutförda / Slutför objekt | Markera checklistpunkter som slutförda | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::unscore_checklist_item_description` | Ångra att checklistpunkter har markerats som slutförda. / Ångra slutförandet av punkter i en uppgifts checklista. | Ångra att checklistpunkter har markerats som slutförda. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::common::unscore_checklist_item_name` | Markera checklistpunkter som ej slutförda / Ångra slutförda objekt | Markera checklistpunkter som ej slutförda | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::add_checklist_item::description` | De objekt som ska läggas till i en uppgifts checklista. / Punkterna som ska läggas till i uppgiftens checklista. | Punkterna som ska läggas till i uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::add_checklist_item::name` | Lägg till checklistpunkter / Lägg till i checklistan | Lägg till checklistpunkter | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::reminder::description` | Lägg till påminnelser för en Habitica-uppgift. / Lägg till påminnelser till en Habitica-uppgift. | Lägg till påminnelser för en Habitica-uppgift. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::remove_checklist_item::description` | Ta bort objekt från en uppgifts checklista. / Ta bort punkter från uppgiftens checklista. | Ta bort punkter från uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::remove_checklist_item::name` | Ta bort checklistpunkter / Ta bort objekt | Ta bort checklistpunkter | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::score_checklist_item::description` | Markera checklistpunkter i uppgiften som slutförda. / Markera objekt från en uppgifts checklista som slutförda. | Markera checklistpunkter i uppgiften som slutförda. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::score_checklist_item::name` | Markera checklistpunkter som slutförda / Slutför objekt | Markera checklistpunkter som slutförda | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::unscore_checklist_item::description` | Ångra att checklistpunkter har markerats som slutförda. / Ångra slutförandet av punkter i en uppgifts checklista. | Ångra att checklistpunkter har markerats som slutförda. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::fields::unscore_checklist_item::name` | Markera checklistpunkter som ej slutförda / Ångra slutförda objekt | Markera checklistpunkter som ej slutförda | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::sections::checklist_options::description` | Lägg till, ta bort eller uppdatera status för ett objekt på en uppgifts checklista. / Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_todo::sections::reminder_options::description` | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. / Lägg till, ta bort eller rensa påminnelser om en Habitica-uppgift. | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::exceptions::create_folder_error::message` | Det gick inte att skapa mappen: {message} / Misslyckades med att skapa mapp: {message} | Det gick inte att skapa mappen: {message} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::exceptions::file_too_large::message` | Filen `{filename}` är för stor ({size} > {limit}). / `{filename}` är för stor ({size} > {limit}) | Filen `{filename}` är för stor ({size} > {limit}). | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::exceptions::no_access_to_path::message` | Det går inte att läsa {filename} eftersom åtkomst till sökvägen saknas. Kontrollera om `allowlist_external_dirs` i `configuration.yaml` behöver justeras. / Kan inte läsa {filename}, ingen åtkomst till sökväg; `allowlist_external_dirs` kan behöva justeras i `configuration.yaml` | Det går inte att läsa {filename} eftersom åtkomst till sökvägen saknas. Kontrollera om `allowlist_external_dirs` i `configuration.yaml` behöver justeras. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::exceptions::upload_error::message` | Det gick inte att ladda upp innehåll: {message} / Det gick inte att ladda upp innehållet: {message} | Det gick inte att ladda upp innehållet: {message} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::services::upload::description` | Ladda upp en eller flera filer till OneDrive. / Laddar upp en eller flera filer till OneDrive. | Ladda upp en eller flera filer till OneDrive. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::services::upload::fields::config_entry_id::description` | Den konfigurationspost som representerar den OneDrive du vill ladda upp till. / Konfigurationsposten för OneDrive-kontot dit du vill ladda upp. | Konfigurationsposten för OneDrive-kontot dit du vill ladda upp. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::services::upload::fields::config_entry_id::name` | ID för konfigurationspost / Konfigurationspostens ID | Konfigurationspostens ID | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::onedrive::services::upload::fields::destination_folder::description` | Mapp i OneDrive-appmappen (Appar/Home Assistant) som du vill ladda upp filen till. Kommer att skapas om den inte finns. / Mapp i OneDrive-appmappen (Apps/Home Assistant) dit filerna ska laddas upp. Mappen skapas om den inte redan finns. | Mapp i OneDrive-appmappen (Apps/Home Assistant) dit filerna ska laddas upp. Mappen skapas om den inte redan finns. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::hazardous` | Farlig / Hälsofarlig | Hälsofarlig | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::accuweather::entity::sensor::air_quality::state_attributes::options::state::unhealthy` | Ohälsosam / Ohälsosamt | Ohälsosam | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |

## 2 äldre poster utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::onedrive::exceptions::filename_does_not_exist::message` | `{filename}` does not exist | `{filename}` finns inte | Äldre post utan aktiv källväg i Core; lämnas omarkerad och utanför verifierad TM. |
| `component::onedrive::exceptions::integration_not_found::message` | Integration "{target}" not found in registry. | Integration ”{target}” hittades inte i registret. | Äldre post utan aktiv källväg i Core; lämnas omarkerad och utanför verifierad TM. |

## Fortsättning

Nästa råposition: **33 038**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
