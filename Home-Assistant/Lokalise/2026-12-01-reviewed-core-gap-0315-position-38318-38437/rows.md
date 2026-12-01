# Radgranskning 0315 · 38 318–38 437

## 38318 — `component::mqtt::config_subentries::device::step::summary_menu::menu_options::export`

- Källtext i Lokalise: `Export MQTT device configuration`
- Aktuell Core-källtext: `Export MQTT device configuration`
- Befintlig text: Exportera MQTT-enhetens konfiguration
- Slutlig text: Exportera MQTT-enhetens konfiguration
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38319 — `component::mqtt::issues::subentry_migration_discovery::fix_flow::step::confirm::description`

- Källtext i Lokalise: `Exported MQTT device "{name}" identified via MQTT discovery. Select **Submit** to confirm that the MQTT device is to be migrated to the main MQTT configuration, and to remove the existing MQTT device subentry. Make sure that the discovery is retained at the MQTT broker, or is resent after the subentry is removed, so that the MQTT device will be set up correctly. As an alternative you can change the device identifiers and entity unique ID-s in your MQTT discovery configuration payload, and cancel this repair if you want to keep the MQTT device subentry.`
- Aktuell Core-källtext: `Exported MQTT device "{name}" identified via MQTT discovery. Select **Submit** to confirm that the MQTT device is to be migrated to the main MQTT configuration, and to remove the existing MQTT device subentry. Make sure that the discovery is retained at the MQTT broker, or is resent after the subentry is removed, so that the MQTT device will be set up correctly. As an alternative you can change the device identifiers and entity unique ID-s in your MQTT discovery configuration payload, and cancel this repair if you want to keep the MQTT device subentry.`
- Befintlig text: Den exporterade MQTT-enheten ”{name}” identifierades via MQTT-upptäckt. Välj **Bekräfta** för att bekräfta att enheten ska migreras till MQTT-huvudkonfigurationen och att dess befintliga underpost ska tas bort. Se till att MQTT-brokern behåller upptäcktsmeddelandet eller skickar det igen efter att underposten tagits bort, så att MQTT-enheten konfigureras korrekt. Alternativt kan du ändra enhetsidentifierarna och entiteternas unika ID:n i konfigurationsnyttolasten för MQTT-upptäckt och avbryta reparationen om du vill behålla underposten.
- Slutlig text: Den exporterade MQTT-enheten ”{name}” identifierades via MQTT-upptäckt. Välj **Bekräfta** för att migrera enheten till MQTT-huvudkonfigurationen och ta bort dess befintliga underpost. Se till att upptäcktsmeddelandet finns kvar på MQTT-brokern eller skickas igen efter att underposten har tagits bort, så att MQTT-enheten konfigureras korrekt. Alternativt kan du ändra enhetsidentifierarna och entiteternas unika ID:n i nyttolasten för MQTT-upptäcktens konfiguration och avbryta reparationen om du vill behålla MQTT-enhetens underpost.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Tar bort den upprepade bekräftelseformuleringen och gör instruktionen mer direkt; behåller knapplabeln Bekräfta och alla platshållare.

## 38320 — `component::mqtt::issues::subentry_migration_discovery::fix_flow::step::confirm::title`

- Källtext i Lokalise: `MQTT device "{name}" subentry migration to MQTT discovery`
- Aktuell Core-källtext: `[%key:component::mqtt::issues::subentry_migration_discovery::title%]`
- Befintlig text: Migrering av underpost för MQTT-enheten ”{name}” till MQTT-upptäckt
- Slutlig text: Migrering av underpost för MQTT-enheten ”{name}” till MQTT-upptäckt
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38321 — `component::mqtt::issues::subentry_migration_discovery::title`

- Källtext i Lokalise: `MQTT device "{name}" subentry migration to MQTT discovery`
- Aktuell Core-källtext: `MQTT device "{name}" subentry migration to MQTT discovery`
- Befintlig text: Migrering av underpost för MQTT-enheten ”{name}” till MQTT-upptäckt
- Slutlig text: Migrering av underpost för MQTT-enheten ”{name}” till MQTT-upptäckt
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38322 — `component::mqtt::issues::subentry_migration_yaml::fix_flow::step::confirm::description`

- Källtext i Lokalise: `Exported MQTT device "{name}" identified in YAML configuration. Select **Submit** to confirm that the MQTT device is to be migrated to main MQTT config entry, and to remove the existing MQTT device subentry. As an alternative you can change the device identifiers and entity unique ID-s in your configuration.yaml file, and cancel this repair if you want to keep the MQTT device subentry.`
- Aktuell Core-källtext: `Exported MQTT device "{name}" identified in YAML configuration. Select **Submit** to confirm that the MQTT device is to be migrated to main MQTT config entry, and to remove the existing MQTT device subentry. As an alternative you can change the device identifiers and entity unique ID-s in your configuration.yaml file, and cancel this repair if you want to keep the MQTT device subentry.`
- Befintlig text: Den exporterade MQTT-enheten ”{name}” identifierades i YAML-konfigurationen. Välj **Bekräfta** för att bekräfta att enheten ska migreras till MQTT-huvudkonfigurationen och att dess befintliga underpost ska tas bort. Alternativt kan du ändra enhetsidentifierarna och entiteternas unika ID:n i filen configuration.yaml och avbryta reparationen om du vill behålla underposten.
- Slutlig text: Den exporterade MQTT-enheten ”{name}” identifierades i YAML-konfigurationen. Välj **Bekräfta** för att migrera enheten till MQTT-konfigurationens huvudpost och ta bort dess befintliga underpost. Alternativt kan du ändra enhetsidentifierarna och entiteternas unika ID:n i filen configuration.yaml och avbryta reparationen om du vill behålla MQTT-enhetens underpost.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Återger main MQTT config entry som huvudpost för MQTT-konfigurationen och gör instruktionen mer direkt; behåller knapptext och YAML-filnamn.

## 38323 — `component::mqtt::issues::subentry_migration_yaml::fix_flow::step::confirm::title`

- Källtext i Lokalise: `MQTT device "{name}" subentry migration to YAML`
- Aktuell Core-källtext: `[%key:component::mqtt::issues::subentry_migration_yaml::title%]`
- Befintlig text: Migrering av underpost för MQTT-enheten ”{name}” till YAML
- Slutlig text: Migrering av underpost för MQTT-enheten ”{name}” till YAML
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38324 — `component::mqtt::issues::subentry_migration_yaml::title`

- Källtext i Lokalise: `MQTT device "{name}" subentry migration to YAML`
- Aktuell Core-källtext: `MQTT device "{name}" subentry migration to YAML`
- Befintlig text: Migrering av underpost för MQTT-enheten ”{name}” till YAML
- Slutlig text: Migrering av underpost för MQTT-enheten ”{name}” till YAML
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38325 — `component::open_router::config_subentries::conversation::step::user::data::llm_hass_api`

- Källtext i Lokalise: `AI tools`
- Aktuell Core-källtext: `AI tools`
- Befintlig text: AI-verktyg för styrning av Home Assistant
- Slutlig text: AI-verktyg för styrning av Home Assistant
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `common::config_flow::data::llm_hass_api`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source common::config_flow::data::llm_hass_api.

## 38326 — `component::open_router::config_subentries::conversation::step::user::data::prompt`

- Källtext i Lokalise: `Instructions`
- Aktuell Core-källtext: `Instructions`
- Befintlig text: Instruktioner
- Slutlig text: Instruktioner
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `common::config_flow::data::prompt`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source common::config_flow::data::prompt.

## 38327 — `component::open_router::config_subentries::conversation::step::user::data_description::model`

- Källtext i Lokalise: `The model to use for the conversation agent`
- Aktuell Core-källtext: `The model to use for the conversation agent`
- Befintlig text: Modellen som ska användas för samtalsagenten
- Slutlig text: Modellen som ska användas för samtalsagenten
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::open_router::config_subentries::conversation::step::init::data_description::model`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::open_router::config_subentries::conversation::step::init::data_description::model.

## 38328 — `component::open_router::config_subentries::conversation::step::user::data_description::prompt`

- Källtext i Lokalise: `Instruct how the LLM should respond. This can be a template.`
- Aktuell Core-källtext: `Instruct how the LLM should respond. This can be a template.`
- Befintlig text: Ange hur språkmodellen ska svara. Det kan vara en mall.
- Slutlig text: Ange hur språkmodellen ska svara. Det kan vara en mall.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::open_router::config_subentries::conversation::step::init::data_description::prompt`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::open_router::config_subentries::conversation::step::init::data_description::prompt.

## 38329 — `component::playstation_network::entity::image::avatar::name`

- Källtext i Lokalise: `Avatar`
- Aktuell Core-källtext: `Avatar`
- Befintlig text: Profilbild
- Slutlig text: Profilbild
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38330 — `component::playstation_network::entity::image::share_profile::name`

- Källtext i Lokalise: `Share profile`
- Aktuell Core-källtext: `Share profile`
- Befintlig text: Dela profil
- Slutlig text: Dela profil
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38331 — `component::ollama::exceptions::unsupported_attachment_type::message`

- Källtext i Lokalise: `Ollama only supports image attachments in user content, but received non-image attachment.`
- Aktuell Core-källtext: `Ollama only supports image attachments in user content, but received non-image attachment.`
- Befintlig text: Ollama stöder endast bildbilagor i användarinnehåll, men har tagit emot en bilaga som inte är en bild.
- Slutlig text: Ollama stöder endast bildbilagor i användarinnehåll, men har tagit emot en bilaga som inte är en bild.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38332 — `component::tado::entity::select::heating_circuit::name`

- Källtext i Lokalise: `Heating circuit`
- Aktuell Core-källtext: `Heating circuit`
- Befintlig text: Värmekrets
- Slutlig text: Värmekrets
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38333 — `component::tado::entity::select::heating_circuit::state::no_heating_circuit`

- Källtext i Lokalise: `No circuit`
- Aktuell Core-källtext: `No circuit`
- Befintlig text: Ingen krets
- Slutlig text: Ingen värmekrets
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Tar med heating i tillståndsöversättningen så att den inte kan förväxlas med andra typer av kretsar.

## 38334 — `component::sleepiq::entity::select::core_temps::state::cooling_high`

- Källtext i Lokalise: `Cooling high`
- Aktuell Core-källtext: `Cooling high`
- Befintlig text: Hög kylning
- Slutlig text: Hög kylning
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38335 — `component::sleepiq::entity::select::core_temps::state::cooling_low`

- Källtext i Lokalise: `Cooling low`
- Aktuell Core-källtext: `Cooling low`
- Befintlig text: Låg kylning
- Slutlig text: Låg kylning
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38336 — `component::sleepiq::entity::select::core_temps::state::cooling_medium`

- Källtext i Lokalise: `Cooling medium`
- Aktuell Core-källtext: `Cooling medium`
- Befintlig text: Medelhög kylning
- Slutlig text: Medelhög kylning
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38337 — `component::sleepiq::entity::select::core_temps::state::heating_high`

- Källtext i Lokalise: `Heating high`
- Aktuell Core-källtext: `Heating high`
- Befintlig text: Hög värme
- Slutlig text: Hög värme
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38338 — `component::sleepiq::entity::select::core_temps::state::heating_low`

- Källtext i Lokalise: `Heating low`
- Aktuell Core-källtext: `Heating low`
- Befintlig text: Låg värme
- Slutlig text: Låg värme
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38339 — `component::sleepiq::entity::select::core_temps::state::heating_medium`

- Källtext i Lokalise: `Heating medium`
- Aktuell Core-källtext: `Heating medium`
- Befintlig text: Medelhög värme
- Slutlig text: Medelhög värme
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38340 — `component::sleepiq::entity::select::core_temps::state::off`

- Källtext i Lokalise: `Off`
- Aktuell Core-källtext: `[%key:common::state::off%]`
- Befintlig text: Av
- Slutlig text: Av
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38341 — `component::template::config::step::alarm_control_panel::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38342 — `component::template::config::step::alarm_control_panel::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38343 — `component::template::config::step::binary_sensor::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38344 — `component::template::config::step::binary_sensor::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38345 — `component::template::config::step::button::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38346 — `component::template::config::step::button::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38347 — `component::template::config::step::image::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38348 — `component::template::config::step::image::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38349 — `component::template::config::step::number::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38350 — `component::template::config::step::number::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38351 — `component::template::config::step::select::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38352 — `component::template::config::step::select::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38353 — `component::template::config::step::sensor::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38354 — `component::template::config::step::sensor::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38355 — `component::template::config::step::switch::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38356 — `component::template::config::step::switch::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38357 — `component::template::options::step::alarm_control_panel::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38358 — `component::template::options::step::alarm_control_panel::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38359 — `component::template::options::step::binary_sensor::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38360 — `component::template::options::step::binary_sensor::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38361 — `component::template::options::step::button::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38362 — `component::template::options::step::button::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38363 — `component::template::options::step::image::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38364 — `component::template::options::step::image::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38365 — `component::template::options::step::number::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38366 — `component::template::options::step::number::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38367 — `component::template::options::step::select::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38368 — `component::template::options::step::select::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38369 — `component::template::options::step::sensor::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38370 — `component::template::options::step::sensor::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38371 — `component::template::options::step::switch::sections::advanced_options::data::availability`

- Källtext i Lokalise: `Availability`
- Aktuell Core-källtext: `Availability`
- Befintlig text: Tillgänglighet
- Slutlig text: Tillgänglighet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::availability`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::availability.

## 38372 — `component::template::options::step::switch::sections::advanced_options::name`

- Källtext i Lokalise: `Advanced options`
- Aktuell Core-källtext: `Additional options`
- Befintlig text: Avancerade alternativ
- Slutlig text: Ytterligare alternativ
- Källkontroll: source-mismatch; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Current Core renamed this shared section “Additional options”; synchronize the older Lokalise key with its live Swedish owner. Äldre sökväg mappad till aktuell Core-nyckel: `component::template::common::additional_options`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::template::common::additional_options. Current Template source renamed this section from “Advanced options” to “Additional options”; Swedish target synchronized with the current shared label.

## 38373 — `component::reolink::entity::select::post_rec_time::name`

- Källtext i Lokalise: `Post-recording time`
- Aktuell Core-källtext: `Post-recording time`
- Befintlig text: Tid för efterinspelning
- Slutlig text: Tid för efterinspelning
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38374 — `component::miele::exceptions::invalid_target::message`

- Källtext i Lokalise: `Invalid device targeted.`
- Aktuell Core-källtext: `Invalid device targeted.`
- Befintlig text: Ogiltig målenhet.
- Slutlig text: Ogiltig målenhet.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38375 — `component::miele::exceptions::set_program_error::message`

- Källtext i Lokalise: `'Set program' action failed: {status} / {message}`
- Aktuell Core-källtext: `'Set program' action failed: {status} / {message}`
- Befintlig text: Åtgärden ”Ställ in program” misslyckades: {status} / {message}
- Slutlig text: Åtgärden ”Ställ in program” misslyckades: {status} / {message}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38376 — `component::miele::services::set_program::description`

- Källtext i Lokalise: `Sets and starts a program on the appliance.`
- Aktuell Core-källtext: `Sets and starts a program on the appliance.`
- Befintlig text: Ställer in och startar ett program på apparaten.
- Slutlig text: Ställer in och startar ett program på apparaten.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38377 — `component::miele::services::set_program::fields::device_id::description`

- Källtext i Lokalise: `The target device for this action.`
- Aktuell Core-källtext: `The target device for this action.`
- Befintlig text: Målenheten för den här åtgärden.
- Slutlig text: Målenheten för den här åtgärden.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38378 — `component::miele::services::set_program::fields::device_id::name`

- Källtext i Lokalise: `Device`
- Aktuell Core-källtext: `Device`
- Befintlig text: Enhet
- Slutlig text: Enhet
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38379 — `component::miele::services::set_program::fields::program_id::description`

- Källtext i Lokalise: `The ID of the program to set.`
- Aktuell Core-källtext: `The ID of the program to set.`
- Befintlig text: ID för det program som ska ställas in.
- Slutlig text: ID för det program som ska ställas in.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38380 — `component::miele::services::set_program::fields::program_id::name`

- Källtext i Lokalise: `Program ID`
- Aktuell Core-källtext: `Program ID`
- Befintlig text: Program-ID
- Slutlig text: Program-ID
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38381 — `component::miele::services::set_program::name`

- Källtext i Lokalise: `Set program`
- Aktuell Core-källtext: `Set program`
- Befintlig text: Ställ in program
- Slutlig text: Ställ in program
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38382 — `component::zwave_js::config::step::confirm_usb_migration::description`

- Källtext i Lokalise: `You are about to migrate your Z-Wave network from the old adapter to the new adapter {usb_title}. This will take a backup of the network from the old adapter and restore the network to the new adapter.

Press Submit to continue with the migration.`
- Aktuell Core-källtext: `You are about to migrate your Z-Wave network from the old adapter to the new adapter {usb_title}. This will take a backup of the network from the old adapter and restore the network to the new adapter.

Press Submit to continue with the migration.`
- Befintlig text: Du är på väg att migrera ditt Z-Wave-nätverk från den gamla adaptern till den nya adaptern {usb_title}. En säkerhetskopia av nätverket skapas från den gamla adaptern och återställs på den nya.

Tryck på Bekräfta för att fortsätta med migreringen.
- Slutlig text: Du är på väg att migrera ditt Z-Wave-nätverk från den gamla adaptern till den nya adaptern {usb_title}. En säkerhetskopia av nätverket skapas från den gamla adaptern och återställs på den nya.

Tryck på Bekräfta för att fortsätta med migreringen.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38383 — `component::zwave_js::config::step::confirm_usb_migration::title`

- Källtext i Lokalise: `Migrate to a new adapter`
- Aktuell Core-källtext: `Migrate to a new adapter`
- Befintlig text: Migrera till en ny adapter
- Slutlig text: Migrera till en ny adapter
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38384 — `component::tuya::entity::select::indexed_led_type::name`

- Källtext i Lokalise: `Light {index} source type`
- Aktuell Core-källtext: `Light {index} source type`
- Befintlig text: Typ av ljuskälla för lampa {index}
- Slutlig text: Typ av ljuskälla för lampa {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38385 — `component::tuya::entity::select::indexed_led_type::state::halogen`

- Källtext i Lokalise: `Halogen`
- Aktuell Core-källtext: `[%key:component::tuya::entity::select::led_type::state::halogen%]`
- Befintlig text: Halogen
- Slutlig text: Halogen
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38386 — `component::tuya::entity::select::indexed_led_type::state::incandescent`

- Källtext i Lokalise: `Incandescent`
- Aktuell Core-källtext: `[%key:component::tuya::entity::select::led_type::state::incandescent%]`
- Befintlig text: Glödlampa
- Slutlig text: Glödlampa
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38387 — `component::tuya::entity::select::indexed_led_type::state::led`

- Källtext i Lokalise: `LED`
- Aktuell Core-källtext: `[%key:component::tuya::entity::select::led_type::state::led%]`
- Befintlig text: LED
- Slutlig text: LED
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38388 — `component::tuya::entity::number::indexed_maximum_brightness::name`

- Källtext i Lokalise: `Maximum brightness {index}`
- Aktuell Core-källtext: `Maximum brightness {index}`
- Befintlig text: Maximal ljusstyrka {index}
- Slutlig text: Maximal ljusstyrka {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38389 — `component::tuya::entity::number::indexed_minimum_brightness::name`

- Källtext i Lokalise: `Minimum brightness {index}`
- Aktuell Core-källtext: `Minimum brightness {index}`
- Befintlig text: Minimal ljusstyrka {index}
- Slutlig text: Minimal ljusstyrka {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38390 — `component::tuya::entity::light::indexed_light::name`

- Källtext i Lokalise: `Light {index}`
- Aktuell Core-källtext: `Light {index}`
- Befintlig text: Lampa {index}
- Slutlig text: Lampa {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38391 — `component::tuya::entity::cover::indexed_curtain::name`

- Källtext i Lokalise: `Curtain {index}`
- Aktuell Core-källtext: `Curtain {index}`
- Befintlig text: Gardin {index}
- Slutlig text: Gardin {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38392 — `component::tuya::entity::cover::indexed_door::name`

- Källtext i Lokalise: `Door {index}`
- Aktuell Core-källtext: `Door {index}`
- Befintlig text: Dörr {index}
- Slutlig text: Dörr {index}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38393 — `component::unifiprotect::config::step::discovery_confirm::data::api_key`

- Källtext i Lokalise: `API key`
- Aktuell Core-källtext: `API key`
- Befintlig text: API-nyckel
- Slutlig text: API-nyckel
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `common::config_flow::data::api_key`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source common::config_flow::data::api_key.

## 38394 — `component::unifiprotect::config::step::discovery_confirm::data_description::api_key`

- Källtext i Lokalise: `API key for your local user account.`
- Aktuell Core-källtext: `API key for your local user account.`
- Befintlig text: API-nyckel för ditt lokala användarkonto.
- Slutlig text: API-nyckel för ditt lokala användarkonto.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::unifiprotect::config::step::full::data_description::api_key`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::unifiprotect::config::step::full::data_description::api_key.

## 38395 — `component::unifiprotect::config::step::reauth_confirm::data::api_key`

- Källtext i Lokalise: `API key`
- Aktuell Core-källtext: `[%key:common::config_flow::data::api_key%]`
- Befintlig text: API-nyckel
- Slutlig text: API-nyckel
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38396 — `component::unifiprotect::config::step::reauth_confirm::data_description::api_key`

- Källtext i Lokalise: `API key for your local user account. Leave empty to keep your existing API key.`
- Aktuell Core-källtext: `API key for your local user account. Leave empty to keep your existing API key.`
- Befintlig text: API-nyckel för ditt lokala användarkonto. Lämna tomt för att behålla din befintliga API-nyckel.
- Slutlig text: API-nyckel för ditt lokala användarkonto. Lämna tomt för att behålla din befintliga API-nyckel.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38397 — `component::unifiprotect::config::step::reauth_confirm::data_description::username`

- Källtext i Lokalise: `Username for your local (not cloud) user account.`
- Aktuell Core-källtext: `[%key:component::unifiprotect::config::step::full::data_description::username%]`
- Befintlig text: Användarnamn för ditt lokala användarkonto, inte ditt molnkonto.
- Slutlig text: Användarnamn för ditt lokala användarkonto, inte ditt molnkonto.
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38398 — `component::unifiprotect::config::step::reauth_confirm::description`

- Källtext i Lokalise: `Your credentials or API key seem to be missing or invalid. Leave password and API key empty to keep your existing credentials. For more information: {local_user_documentation_url}`
- Aktuell Core-källtext: `Your credentials or API key seem to be missing or invalid. Leave password and API key empty to keep your existing credentials. For more information: {local_user_documentation_url}`
- Befintlig text: Inloggningsuppgifterna eller API-nyckeln verkar saknas eller vara ogiltiga. Lämna lösenordet och API-nyckeln tomma för att behålla dina befintliga inloggningsuppgifter. Mer information: {local_user_documentation_url}
- Slutlig text: Inloggningsuppgifterna eller API-nyckeln verkar saknas eller vara ogiltiga. Lämna lösenordet och API-nyckeln tomma för att behålla dina befintliga inloggningsuppgifter. Mer information: {local_user_documentation_url}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38399 — `component::unifiprotect::config::step::user::data::api_key`

- Källtext i Lokalise: `API key`
- Aktuell Core-källtext: `API key`
- Befintlig text: API-nyckel
- Slutlig text: API-nyckel
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `common::config_flow::data::api_key`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source common::config_flow::data::api_key.

## 38400 — `component::unifiprotect::config::step::user::data_description::api_key`

- Källtext i Lokalise: `API key for your local user account.`
- Aktuell Core-källtext: `API key for your local user account.`
- Befintlig text: API-nyckel för ditt lokala användarkonto.
- Slutlig text: API-nyckel för ditt lokala användarkonto.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Äldre sökväg mappad till aktuell Core-nyckel: `component::unifiprotect::config::step::full::data_description::api_key`; källtext och ägaröversättning kontrollerades. Legacy Lokalise key mapped to current Core source component::unifiprotect::config::step::full::data_description::api_key.

## 38401 — `component::unifiprotect::exceptions::api_key_required::message`

- Källtext i Lokalise: `API key is required. Please reauthenticate this integration to provide an API key.`
- Aktuell Core-källtext: `API key is required. Please reauthenticate this integration to provide an API key.`
- Befintlig text: API-nyckel krävs. Autentisera den här integrationen igen för att tillhandahålla en API-nyckel.
- Slutlig text: API-nyckel krävs. Autentisera den här integrationen igen för att tillhandahålla en API-nyckel.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38402 — `component::unifiprotect::exceptions::protect_version::message`

- Källtext i Lokalise: `Your UniFi Protect version ({current_version}) is too old. Minimum required: {min_version}`
- Aktuell Core-källtext: `Your UniFi Protect version ({current_version}) is too old. Minimum required: {min_version}`
- Befintlig text: Din UniFi Protect-version ({current_version}) är för gammal. Minimikrav: {min_version}
- Slutlig text: Din UniFi Protect-version ({current_version}) är för gammal. Minimikrav: {min_version}
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38403 — `component::huum::entity::light::light::name`

- Källtext i Lokalise: `Light`
- Aktuell Core-källtext: `[%key:component::light::title%]`
- Befintlig text: Lampa
- Slutlig text: Lampa
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38404 — `component::blue_current::entity::switch::block::name`

- Källtext i Lokalise: `Block charge point`
- Aktuell Core-källtext: `Block charge point`
- Befintlig text: Blockera laddningspunkt
- Slutlig text: Blockera laddningspunkt
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38405 — `component::blue_current::entity::switch::linked_charge_cards_only::name`

- Källtext i Lokalise: `Linked charging cards only`
- Aktuell Core-källtext: `Linked charging cards only`
- Befintlig text: Endast länkade laddningskort
- Slutlig text: Endast länkade laddningskort
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38406 — `component::blue_current::entity::switch::plug_and_charge::name`

- Källtext i Lokalise: `Plug & Charge`
- Aktuell Core-källtext: `Plug & Charge`
- Befintlig text: Plug & Charge
- Slutlig text: Plug & Charge
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38407 — `component::tuya::exceptions::action_dpcode_not_found::message`

- Källtext i Lokalise: `Unable to process action as the device does not provide a corresponding function code (expected one of {expected} in {available}).`
- Aktuell Core-källtext: `Unable to process action as the device does not provide a corresponding function code (expected one of {expected} in {available}).`
- Befintlig text: Det gick inte att utföra åtgärden eftersom enhetens funktionskod inte är en av de förväntade ({expected}) bland de tillgängliga koderna ({available}).
- Slutlig text: Det gick inte att utföra åtgärden eftersom enhetens funktionskod inte är en av de förväntade ({expected}) bland de tillgängliga koderna ({available}).
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38408 — `component::datadog::config::abort::already_configured`

- Källtext i Lokalise: `Service is already configured`
- Aktuell Core-källtext: `[%key:common::config_flow::abort::already_configured_service%]`
- Befintlig text: Tjänsten är redan konfigurerad
- Slutlig text: Tjänsten är redan konfigurerad
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38409 — `component::datadog::config::abort::cannot_connect`

- Källtext i Lokalise: `Failed to connect`
- Aktuell Core-källtext: `[%key:common::config_flow::error::cannot_connect%]`
- Befintlig text: Det gick inte att ansluta
- Slutlig text: Det gick inte att ansluta
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38410 — `component::datadog::config::error::cannot_connect`

- Källtext i Lokalise: `Failed to connect`
- Aktuell Core-källtext: `[%key:common::config_flow::error::cannot_connect%]`
- Befintlig text: Det gick inte att ansluta
- Slutlig text: Det gick inte att ansluta
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38411 — `component::datadog::config::step::user::data::host`

- Källtext i Lokalise: `Host`
- Aktuell Core-källtext: `[%key:common::config_flow::data::host%]`
- Befintlig text: Värd
- Slutlig text: Värd
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38412 — `component::datadog::config::step::user::data::port`

- Källtext i Lokalise: `Port`
- Aktuell Core-källtext: `[%key:common::config_flow::data::port%]`
- Befintlig text: Port
- Slutlig text: Port
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38413 — `component::datadog::config::step::user::data::prefix`

- Källtext i Lokalise: `Prefix`
- Aktuell Core-källtext: `Prefix`
- Befintlig text: Prefix
- Slutlig text: Prefix
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38414 — `component::datadog::config::step::user::data::rate`

- Källtext i Lokalise: `Rate`
- Aktuell Core-källtext: `Rate`
- Befintlig text: Samplingsfrekvens
- Slutlig text: Samplingsfrekvens
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38415 — `component::datadog::config::step::user::data_description::host`

- Källtext i Lokalise: `The hostname or IP address of the Datadog Agent.`
- Aktuell Core-källtext: `The hostname or IP address of the Datadog Agent.`
- Befintlig text: Värdnamnet eller IP-adressen för Datadog-agenten.
- Slutlig text: Värdnamnet eller IP-adressen för Datadog-agenten.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38416 — `component::datadog::config::step::user::data_description::port`

- Källtext i Lokalise: `Port the Datadog Agent is listening on`
- Aktuell Core-källtext: `Port the Datadog Agent is listening on`
- Befintlig text: Den port som Datadog-agenten lyssnar på
- Slutlig text: Den port som Datadog-agenten lyssnar på
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38417 — `component::datadog::config::step::user::data_description::prefix`

- Källtext i Lokalise: `Metric prefix to use`
- Aktuell Core-källtext: `Metric prefix to use`
- Befintlig text: Prefix som ska användas för mätvärden.
- Slutlig text: Prefix som ska användas för mätvärden.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38418 — `component::datadog::config::step::user::data_description::rate`

- Källtext i Lokalise: `The sample rate of UDP packets sent to Datadog.`
- Aktuell Core-källtext: `The sample rate of UDP packets sent to Datadog.`
- Befintlig text: Samplingsfrekvens för de UDP-paket som skickas till Datadog.
- Slutlig text: Samplingsfrekvens för de UDP-paket som skickas till Datadog.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38419 — `component::datadog::config::step::user::description`

- Källtext i Lokalise: `Enter your Datadog Agent's address and port.`
- Aktuell Core-källtext: `Enter your Datadog Agent's address and port.`
- Befintlig text: Ange adressen och porten till Datadog-agenten.
- Slutlig text: Ange adressen och porten till Datadog-agenten.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38420 — `component::datadog::issues::deprecated_yaml_import_connection_error::description`

- Källtext i Lokalise: `There was an error connecting to the Datadog Agent when trying to import the YAML configuration.

Ensure the YAML configuration is correct and restart Home Assistant to try again or remove the {domain} configuration from your `configuration.yaml` file and continue to [set up the integration]({url}) manually.`
- Aktuell Core-källtext: `saknas i aktuell källa`
- Befintlig text: Det gick inte att ansluta till Datadog-agenten när YAML-konfigurationen skulle importeras.

Kontrollera att YAML-konfigurationen är korrekt och starta om Home Assistant för att försöka igen. Ta annars bort konfigurationen för {domain} från filen `configuration.yaml` och fortsätt med att [konfigurera integreringen]({url}) manuellt.
- Slutlig text: Det gick inte att ansluta till Datadog-agenten när YAML-konfigurationen skulle importeras.

Kontrollera att YAML-konfigurationen är korrekt och starta om Home Assistant för att försöka igen. Ta annars bort konfigurationen för {domain} från filen `configuration.yaml` och fortsätt med att [konfigurera integreringen]({url}) manuellt.
- Källkontroll: source-missing; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: This deprecated YAML-import issue key is absent from current Datadog strings.json; retain as historical pending runtime/source-path confirmation.

## 38421 — `component::datadog::issues::deprecated_yaml_import_connection_error::title`

- Källtext i Lokalise: `{domain} YAML configuration import failed`
- Aktuell Core-källtext: `saknas i aktuell källa`
- Befintlig text: Importen av YAML-konfigurationen för {domain} misslyckades
- Slutlig text: Importen av YAML-konfigurationen för {domain} misslyckades
- Källkontroll: source-missing; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: This deprecated YAML-import issue key is absent from current Datadog strings.json; retain as historical pending runtime/source-path confirmation.

## 38422 — `component::datadog::options::abort::already_configured`

- Källtext i Lokalise: `Service is already configured`
- Aktuell Core-källtext: `[%key:common::config_flow::abort::already_configured_service%]`
- Befintlig text: Tjänsten är redan konfigurerad
- Slutlig text: Tjänsten är redan konfigurerad
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38423 — `component::datadog::options::abort::cannot_connect`

- Källtext i Lokalise: `Failed to connect`
- Aktuell Core-källtext: `[%key:common::config_flow::error::cannot_connect%]`
- Befintlig text: Det gick inte att ansluta
- Slutlig text: Det gick inte att ansluta
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38424 — `component::datadog::options::error::cannot_connect`

- Källtext i Lokalise: `Failed to connect`
- Aktuell Core-källtext: `[%key:common::config_flow::error::cannot_connect%]`
- Befintlig text: Det gick inte att ansluta
- Slutlig text: Det gick inte att ansluta
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38425 — `component::datadog::options::step::init::data::prefix`

- Källtext i Lokalise: `Prefix`
- Aktuell Core-källtext: `[%key:component::datadog::config::step::user::data::prefix%]`
- Befintlig text: Prefix
- Slutlig text: Prefix
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38426 — `component::datadog::options::step::init::data::rate`

- Källtext i Lokalise: `Rate`
- Aktuell Core-källtext: `[%key:component::datadog::config::step::user::data::rate%]`
- Befintlig text: Samplingsfrekvens
- Slutlig text: Samplingsfrekvens
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38427 — `component::datadog::options::step::init::data_description::prefix`

- Källtext i Lokalise: `Metric prefix to use`
- Aktuell Core-källtext: `[%key:component::datadog::config::step::user::data_description::prefix%]`
- Befintlig text: Prefix som ska användas för mätvärden.
- Slutlig text: Prefix som ska användas för mätvärden.
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38428 — `component::datadog::options::step::init::data_description::rate`

- Källtext i Lokalise: `The sample rate of UDP packets sent to Datadog.`
- Aktuell Core-källtext: `[%key:component::datadog::config::step::user::data_description::rate%]`
- Befintlig text: Samplingsfrekvens för de UDP-paket som skickas till Datadog.
- Slutlig text: Samplingsfrekvens för de UDP-paket som skickas till Datadog.
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38429 — `component::datadog::options::step::init::description`

- Källtext i Lokalise: `Update the Datadog configuration.`
- Aktuell Core-källtext: `Update the Datadog configuration.`
- Befintlig text: Uppdatera Datadog-konfigurationen.
- Slutlig text: Uppdatera Datadog-konfigurationen.
- Källkontroll: source-match; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Radgranskad mot aktuell källa och historiska rapporter; ingen ändring behövdes.

## 38430 — `component::lg_thinq::entity::sensor::carbon_dioxide::name`

- Källtext i Lokalise: `Carbon dioxide`
- Aktuell Core-källtext: `[%key:component::sensor::entity_component::carbon_dioxide::name%]`
- Befintlig text: Koldioxid
- Slutlig text: Koldioxid
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38431 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::bad`

- Källtext i Lokalise: `Unhealthy`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::bad%]`
- Befintlig text: Ohälsosam
- Slutlig text: Ohälsosam
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38432 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::good`

- Källtext i Lokalise: `Good`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::good%]`
- Befintlig text: Bra
- Slutlig text: Bra
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38433 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::invalid`

- Källtext i Lokalise: `Invalid`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::invalid%]`
- Befintlig text: Ogiltig
- Slutlig text: Ogiltig
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38434 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::moderate`

- Källtext i Lokalise: `Moderate`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::normal%]`
- Befintlig text: Måttlig
- Slutlig text: Måttlig
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38435 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::normal`

- Källtext i Lokalise: `Moderate`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::normal%]`
- Befintlig text: Måttlig
- Slutlig text: Måttlig
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38436 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::poor`

- Källtext i Lokalise: `Poor`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::very_bad%]`
- Befintlig text: Dålig
- Slutlig text: Dålig
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.

## 38437 — `component::lg_thinq::entity::sensor::carbon_dioxide::state::unhealthy`

- Källtext i Lokalise: `Unhealthy`
- Aktuell Core-källtext: `[%key:component::lg_thinq::entity::sensor::total_pollution_level::state::bad%]`
- Befintlig text: Ohälsosam
- Slutlig text: Ohälsosam
- Källkontroll: reference; tidigare rapporterad: ja; `is_unverified=False`.
- Kommentar: Referensägaren hämtades från Lokalise API; engelsk källtext och svensk måltext stämmer.
