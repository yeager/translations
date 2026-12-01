# Home Assistant Core – granskning 0272 (position 33 158–33 277)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster jämförda rad för rad mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), historik och svensk måltext. 23 direkta källmatchningar, 85 referenser och 12 historiska poster utan aktiv källväg.
- Alla 85 referenser matchar sina 74 liveägare på engelska och svenska.
- Alla poster fanns i tidigare rapporter. 16 mål skiljde sig från snapshots och granskades på nytt; textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 23 fristående aktiva mål markerades verifierade (`is_unverified=false`) med API GET-readback. 85 alias verifierades genom ägarreadback; 12 gamla poster utan aktiv källväg lämnades omarkerade och utanför TM.
- Hunspell flaggade `ChatGPT`, `Daily`, `Grey` och `name`; varumärke, produktbegrepp och schema-/nyckelord.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` tar endast TMX-data; rapport och evidens sparas i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes. Alla 23 direkta aktiva mål verifierades med API-readback.

## 85 referenser verifierade mot liveägare

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::habitica::selector::repeat::options::f` | `common::time::friday` | Fredag | Ägare matchar |
| `component::habitica::selector::repeat::options::m` | `common::time::monday` | Måndag | Ägare matchar |
| `component::habitica::selector::repeat::options::s` | `common::time::saturday` | Lördag | Ägare matchar |
| `component::habitica::selector::repeat::options::su` | `common::time::sunday` | Söndag | Ägare matchar |
| `component::habitica::selector::repeat::options::t` | `common::time::tuesday` | Tisdag | Ägare matchar |
| `component::habitica::selector::repeat::options::th` | `common::time::thursday` | Torsdag | Ägare matchar |
| `component::habitica::selector::repeat::options::w` | `common::time::wednesday` | Onsdag | Ägare matchar |
| `component::habitica::services::update_daily::fields::add_checklist_item::description` | `component::habitica::common::add_checklist_item_description` | Punkterna som ska läggas till i uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_daily::fields::add_checklist_item::name` | `component::habitica::common::add_checklist_item_name` | Lägg till checklistpunkter | Ägare matchar |
| `component::habitica::services::update_daily::fields::alias::description` | `component::habitica::common::alias_description` | Ett uppgiftsalias kan användas i stället för namnet eller uppgifts-ID:t. Endast bindestreck, understreck och alfanumeriska tecken stöds. Aliaset måste vara unikt bland alla dina uppgifter. | Ägare matchar |
| `component::habitica::services::update_daily::fields::alias::name` | `component::habitica::common::alias_name` | Uppgiftsalias | Ägare matchar |
| `component::habitica::services::update_daily::fields::clear_reminder::description` | `component::habitica::common::clear_reminder_description` | Ta bort alla påminnelser från en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::fields::clear_reminder::name` | `component::habitica::common::clear_reminder_name` | Rensa alla påminnelser | Ägare matchar |
| `component::habitica::services::update_daily::fields::config_entry::description` | `component::habitica::common::config_entry_description` | Välj det Habitica-konto där uppgiften ska uppdateras. | Ägare matchar |
| `component::habitica::services::update_daily::fields::config_entry::name` | `component::habitica::common::config_entry_name` | Välj karaktär | Ägare matchar |
| `component::habitica::services::update_daily::fields::every_x::description` | `component::habitica::common::every_x_description` | Antalet intervall (dagar, veckor, månader eller år) efter vilka den dagliga uppgiften upprepas, baserat på det valda upprepningsintervallet. Värdet 0 gör den dagliga uppgiften inaktiv ("Grey Daily"). | Ägare matchar |
| `component::habitica::services::update_daily::fields::every_x::name` | `component::habitica::common::every_x_name` | Upprepa varje X | Ägare matchar |
| `component::habitica::services::update_daily::fields::frequency::description` | `component::habitica::common::frequency_daily_description` | Upprepningsintervallet för en daglig uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::fields::frequency::name` | `component::habitica::common::frequency_daily_name` | Upprepningsintervall | Ägare matchar |
| `component::habitica::services::update_daily::fields::notes::description` | `component::habitica::common::notes_description` | Anteckningarna för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_daily::fields::notes::name` | `component::habitica::common::notes_name` | Anteckningar | Ägare matchar |
| `component::habitica::services::update_daily::fields::priority::description` | `component::habitica::common::priority_description` | Uppgiftens svårighetsgrad. | Ägare matchar |
| `component::habitica::services::update_daily::fields::priority::name` | `component::habitica::common::priority_name` | Svårighetsgrad | Ägare matchar |
| `component::habitica::services::update_daily::fields::reminder::description` | `component::habitica::common::reminder_description` | Lägg till påminnelser för en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::fields::reminder::name` | `component::habitica::common::reminder_name` | Lägg till påminnelser | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_checklist_item::description` | `component::habitica::common::remove_checklist_item_description` | Ta bort punkter från uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_checklist_item::name` | `component::habitica::common::remove_checklist_item_name` | Ta bort checklistpunkter | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_reminder::description` | `component::habitica::common::remove_reminder_description` | Ta bort specifika påminnelser från en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_reminder::name` | `component::habitica::common::remove_reminder_name` | Ta bort påminnelser | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_tag::description` | `component::habitica::common::remove_tag_description` | Ta bort taggar från Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_daily::fields::remove_tag::name` | `component::habitica::common::remove_tag_name` | Ta bort taggar | Ägare matchar |
| `component::habitica::services::update_daily::fields::rename::description` | `component::habitica::common::rename_description` | Titeln för Habitica-uppgiften. | Ägare matchar |
| `component::habitica::services::update_daily::fields::rename::name` | `component::habitica::common::rename_name` | Byt namn | Ägare matchar |
| `component::habitica::services::update_daily::fields::repeat::description` | `component::habitica::common::repeat_weekly_description` | Veckodagarna då den dagliga uppgiften upprepas. | Ägare matchar |
| `component::habitica::services::update_daily::fields::repeat::name` | `component::habitica::common::repeat_name` | Upprepa på | Ägare matchar |
| `component::habitica::services::update_daily::fields::repeat_monthly::description` | `component::habitica::common::repeat_monthly_description` | Anger om en uppgift som upprepas varje månad ska upprepas på samma kalenderdag eller på samma veckodag och vecka i månaden, räknat från startdatumet. | Ägare matchar |
| `component::habitica::services::update_daily::fields::repeat_monthly::name` | `component::habitica::common::repeat_name` | Upprepa på | Ägare matchar |
| `component::habitica::services::update_daily::fields::score_checklist_item::description` | `component::habitica::common::score_checklist_item_description` | Markera checklistpunkter i uppgiften som slutförda. | Ägare matchar |
| `component::habitica::services::update_daily::fields::score_checklist_item::name` | `component::habitica::common::score_checklist_item_name` | Markera checklistpunkter som slutförda | Ägare matchar |
| `component::habitica::services::update_daily::fields::start_date::description` | `component::habitica::common::start_date_description` | Definierar när den dagliga uppgiften blir aktiv och anger exakt vilken veckodag eller dag i månaden som den upprepas på. | Ägare matchar |
| `component::habitica::services::update_daily::fields::start_date::name` | `component::habitica::common::start_date_name` | Startdatum | Ägare matchar |
| `component::habitica::services::update_daily::fields::tag::description` | `component::habitica::common::tag_description` | Lägg till taggar på Habitica-uppgiften. Om en tagg inte redan finns skapas den. | Ägare matchar |
| `component::habitica::services::update_daily::fields::tag::name` | `component::habitica::common::tag_name` | Lägg till taggar | Ägare matchar |
| `component::habitica::services::update_daily::fields::task::name` | `component::habitica::common::task_name` | Uppgiftens namn | Ägare matchar |
| `component::habitica::services::update_daily::fields::unscore_checklist_item::description` | `component::habitica::common::unscore_checklist_item_description` | Ångra att checklistpunkter har markerats som slutförda. | Ägare matchar |
| `component::habitica::services::update_daily::fields::unscore_checklist_item::name` | `component::habitica::common::unscore_checklist_item_name` | Markera checklistpunkter som ej slutförda | Ägare matchar |
| `component::habitica::services::update_daily::sections::checklist_options::description` | `component::habitica::common::checklist_options_description` | Lägg till, ta bort eller ändra status för en punkt i uppgiftens checklista. | Ägare matchar |
| `component::habitica::services::update_daily::sections::checklist_options::name` | `component::habitica::common::checklist_options_name` | Checklista | Ägare matchar |
| `component::habitica::services::update_daily::sections::developer_options::description` | `component::habitica::common::developer_options_description` | Ytterligare funktioner tillgängliga i utvecklarläget. | Ägare matchar |
| `component::habitica::services::update_daily::sections::developer_options::name` | `component::habitica::common::developer_options_name` | Alternativ för utvecklare | Ägare matchar |
| `component::habitica::services::update_daily::sections::reminder_options::description` | `component::habitica::common::reminder_options_description` | Lägg till, ta bort eller rensa påminnelser för en Habitica-uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::sections::reminder_options::name` | `component::habitica::common::reminder_options_name` | Påminnelser | Ägare matchar |
| `component::habitica::services::update_daily::sections::repeat_monthly_options::description` | `component::habitica::common::repeat_monthly_options_description` | Alternativ för månadsvis upprepning, som används när upprepningsintervallet är inställt på månadsvis. | Ägare matchar |
| `component::habitica::services::update_daily::sections::repeat_monthly_options::name` | `component::habitica::common::repeat_monthly_options_name` | Dag för månadsupprepning | Ägare matchar |
| `component::habitica::services::update_daily::sections::repeat_weekly_options::description` | `component::habitica::common::repeat_weekly_options_description` | Alternativ relaterade till veckovis repetition, gäller när repetitionsintervallet är inställt på veckovis. | Ägare matchar |
| `component::habitica::services::update_daily::sections::repeat_weekly_options::name` | `component::habitica::common::repeat_weekly_options_name` | Veckovisa upprepningsdagar | Ägare matchar |
| `component::habitica::services::update_daily::sections::tag_options::description` | `component::habitica::common::tag_options_description` | Lägg till eller ta bort taggar på en uppgift. | Ägare matchar |
| `component::habitica::services::update_daily::sections::tag_options::name` | `component::habitica::common::tag_options_name` | Taggar | Ägare matchar |
| `component::accuweather::entity::sensor::pressure_tendency::state_attributes::options::state::falling` | `component::accuweather::entity::sensor::pressure_tendency::state::falling` | Fallande | Ägare matchar |
| `component::accuweather::entity::sensor::pressure_tendency::state_attributes::options::state::rising` | `component::accuweather::entity::sensor::pressure_tendency::state::rising` | Stigande | Ägare matchar |
| `component::accuweather::entity::sensor::pressure_tendency::state_attributes::options::state::steady` | `component::accuweather::entity::sensor::pressure_tendency::state::steady` | Stabilt | Ägare matchar |
| `component::home_connect::entity::select::spin_speed::state::laundry_care_washer_enum_type_spin_speed_r_p_m700` | `component::home_connect::selector::spin_speed::options::laundry_care_washer_enum_type_spin_speed_r_p_m_700` | 700 rpm | Ägare matchar |
| `component::nam::entity::sensor::pmsx003_caqi_level::state_attributes::options::state::high` | `common::state::high` | Hög | Ägare matchar |
| `component::nam::entity::sensor::pmsx003_caqi_level::state_attributes::options::state::low` | `common::state::low` | Låg | Ägare matchar |
| `component::nam::entity::sensor::pmsx003_caqi_level::state_attributes::options::state::medium` | `common::state::medium` | Medel | Ägare matchar |
| `component::nam::entity::sensor::pmsx003_caqi_level::state_attributes::options::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::nam::entity::sensor::pmsx003_caqi_level::state_attributes::options::state::very_low` | `common::state::very_low` | Väldigt låg | Ägare matchar |
| `component::nam::entity::sensor::sds011_caqi_level::state_attributes::options::state::high` | `common::state::high` | Hög | Ägare matchar |
| `component::nam::entity::sensor::sds011_caqi_level::state_attributes::options::state::low` | `common::state::low` | Låg | Ägare matchar |
| `component::nam::entity::sensor::sds011_caqi_level::state_attributes::options::state::medium` | `common::state::medium` | Medel | Ägare matchar |
| `component::nam::entity::sensor::sds011_caqi_level::state_attributes::options::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::nam::entity::sensor::sds011_caqi_level::state_attributes::options::state::very_low` | `common::state::very_low` | Väldigt låg | Ägare matchar |
| `component::nam::entity::sensor::sps30_caqi_level::state_attributes::options::state::high` | `common::state::high` | Hög | Ägare matchar |
| `component::nam::entity::sensor::sps30_caqi_level::state_attributes::options::state::low` | `common::state::low` | Låg | Ägare matchar |
| `component::nam::entity::sensor::sps30_caqi_level::state_attributes::options::state::medium` | `common::state::medium` | Medel | Ägare matchar |
| `component::nam::entity::sensor::sps30_caqi_level::state_attributes::options::state::very_high` | `common::state::very_high` | Väldigt hög | Ägare matchar |
| `component::nam::entity::sensor::sps30_caqi_level::state_attributes::options::state::very_low` | `common::state::very_low` | Väldigt låg | Ägare matchar |
| `component::remote_calendar::config::abort::already_configured` | `common::config_flow::abort::already_configured_service` | Tjänsten är redan konfigurerad | Ägare matchar |
| `component::remote_calendar::config::error::cannot_connect` | `common::config_flow::error::cannot_connect` | Det gick inte att ansluta | Ägare matchar |
| `component::snoo::entity::select::intensity::state::baseline` | `component::snoo::entity::sensor::state::state::baseline` | Baslinje | Ägare matchar |
| `component::snoo::entity::select::intensity::state::level1` | `component::snoo::entity::sensor::state::state::level1` | Nivå 1 | Ägare matchar |
| `component::snoo::entity::select::intensity::state::level2` | `component::snoo::entity::sensor::state::state::level2` | Nivå 2 | Ägare matchar |
| `component::snoo::entity::select::intensity::state::level3` | `component::snoo::entity::sensor::state::state::level3` | Nivå 3 | Ägare matchar |
| `component::snoo::entity::select::intensity::state::level4` | `component::snoo::entity::sensor::state::state::level4` | Nivå 4 | Ägare matchar |
| `component::snoo::entity::select::intensity::state::stop` | `common::state::stopped` | Stoppad | Ägare matchar |

## 16 historiskt ändrade måltexter

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::habitica::services::update_daily::description` | Uppdaterar en specifik dag för en vald Habitica-karaktär / Uppdaterar en specifik daglig uppgift för en vald Habitica-karaktär | Uppdaterar en specifik daglig uppgift för en vald Habitica-karaktär | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::every_x::description` | Antalet intervall (dagar, veckor, månader eller år) efter vilka dagen upprepas, baserat på det valda repetitionsintervallet. Ett värde på 0 gör att dagen är inaktiv ("Grey Daily"). / Antalet intervall (dagar, veckor, månader eller år) efter vilka den dagliga uppgiften upprepas, baserat på det valda upprepningsintervallet. Värdet 0 gör den dagliga uppgiften inaktiv ("Grey Daily"). | Antalet intervall (dagar, veckor, månader eller år) efter vilka den dagliga uppgiften upprepas, baserat på det valda upprepningsintervallet. Värdet 0 gör den dagliga uppgiften inaktiv ("Grey Daily"). | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::frequency::description` | Upprepningsintervallet för en daglig uppgift. / Upprepningsintervallet för en daglig. | Upprepningsintervallet för en daglig uppgift. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::frequency::name` | Upprepa intervall / Upprepningsintervall | Upprepningsintervall | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::repeat::description` | De dagar i veckan som dagligen upprepas. / Veckodagarna då den dagliga uppgiften upprepas. | Veckodagarna då den dagliga uppgiften upprepas. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::repeat_monthly::description` | Om en månatligt återkommande uppgift upprepas på samma kalenderdag varje månad eller på samma veckodag och vecka i månaden, baserat på startdatumet. | Anger om en uppgift som upprepas varje månad ska upprepas på samma kalenderdag eller på samma veckodag och vecka i månaden, räknat från startdatumet. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::streak::description` | Justera eller återställ streakräknaren för den dagliga. / Justera eller återställ sviträknaren för den dagliga uppgiften. | Justera eller återställ sviträknaren för den dagliga uppgiften. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::streak::name` | Justera streak / Justera sviten | Justera sviten | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::fields::task::description` | Namnet (eller uppgifts-ID) på den dag som du vill uppdatera. / Namnet (eller uppgifts-ID:t) på den dagliga uppgift som du vill uppdatera. | Namnet (eller uppgifts-ID:t) på den dagliga uppgift som du vill uppdatera. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::name` | Uppdatera en daglig / Uppdatera en daglig uppgift | Uppdatera en daglig uppgift | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::sections::repeat_monthly_options::description` | Alternativ för månadsvis upprepning, som används när upprepningsintervallet är inställt på månadsvis. / Alternativ relaterade till månadsrepetition, gäller när repetitionsintervallet är inställt på månad. | Alternativ för månadsvis upprepning, som används när upprepningsintervallet är inställt på månadsvis. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::habitica::services::update_daily::sections::repeat_monthly_options::name` | Dag för månadsupprepning / Månatlig upprepningsdag | Dag för månadsupprepning | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::accuweather::entity::sensor::pressure_tendency::state_attributes::options::state::falling` | Sjunkande | Fallande | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::remote_calendar::config::error::invalid_ics_file` | Flödet från fjärrkalendern innehåller ogiltiga data. Se felloggen för mer information. / Kalenderflödet från fjärrkällan innehåller ogiltiga uppgifter. Se felloggen för mer information. | Flödet från fjärrkalendern innehåller ogiltiga data. Se felloggen för mer information. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::remote_calendar::config::step::user::data::url` | Kalender-URL / Webbadressen till fjärrkalendern. | Webbadressen till fjärrkalendern. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::remote_calendar::exceptions::unable_to_parse::message` | Flödet från fjärrkalendern innehåller ogiltiga data. Se felloggen för mer information. / Kalenderflödet från fjärrkällan innehåller ogiltiga uppgifter. Se felloggen för mer information. | Flödet från fjärrkalendern innehåller ogiltiga data. Se felloggen för mer information. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |

## 12 historiska poster utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::home_connect::selector::spin_speed::options::laundry_care_washer_enum_type_spin_speed_r_p_m700` | 700 rpm | 700 rpm | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::anthropic::options::error::thinking_budget_too_large` | Maximum tokens must be greater than the thinking budget. | Maximalt antal tokens måste vara större än tänkarbudgeten. | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::anthropic::options::step::init::data::thinking_budget_tokens` | Thinking budget | Resonemangsbudget | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::anthropic::options::step::init::data_description::thinking_budget_tokens` | The number of tokens the model can use to think about the response out of the total maximum number of tokens. Set to 1024 or greater to enable extended thinking. | Det antal tokens som modellen kan använda för att tänka på svaret, av det totala maximala antalet tokens. Ställ in på 1024 eller högre för att möjliggöra utökat tänkande. | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::description` | Sends a conversational query to ChatGPT including any attached image or PDF files (deprecated) | Skickar en konversationsfråga till ChatGPT inklusive bifogade bilder eller PDF-filer (föråldrad) | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::config_entry::description` | The config entry to use for this action | Den konfigurationspost som ska användas för den här åtgärden | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::config_entry::name` | Config entry | Konfigurationspost | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::filenames::description` | List of files to upload | Lista över filer att ladda upp | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::filenames::name` | Files | Filer | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::prompt::description` | The prompt to send | Prompten som ska skickas | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::fields::prompt::name` | Prompt | Prompt | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::openai_conversation::services::generate_content::name` | Generate content (deprecated) | Generera innehåll (föråldrad) | Historisk post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |

## Fortsättning

Nästa råposition: **33 278**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
