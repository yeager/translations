# Home Assistant Core, batch 116: position 14558–14677

## Omfattning och kontroller

Granskade samtliga 120 Lokalise-positioner mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 104 direkta källmatchningar, 12 referenser och 4 äldre poster utan aktiv källväg. Alla fyra poster utan aktiv källväg fanns i tidigare rapporter. Av 116 aktiva strängar hade 83 inte granskats tidigare och 33 fanns i tidigare rapportspår.

Alla 120 poster klarade platshållarkontrollen; tomma mål 0 och pluralposter 0. Samtliga tolv referenser stämmer mot sina nio live-ägare. Fjorton ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::hue::services::activate_scene::fields::transition::description`
- Engelska: Transition duration it takes to bring devices to the state defined in the scene.
- Före: Övergångstid som krävs för att föra enheter till det tillstånd som definieras i scenen.
- Efter: Övergångstiden för att ställa enheterna i det tillstånd som definieras i scenen.
- Motivering: Gör beskrivningen av övergångstiden mer idiomatisk.
- Sparad och återläst via Lokalise-API.

### `component::switch::services::toggle::description`
- Engelska: Toggles a switch on/off.
- Före: Växlar en brytare på/av.
- Efter: Växlar brytaren mellan av och på.
- Motivering: Behåller en enkel och grammatisk beskrivning utan den sällsynta sammansättningen avläge.
- Sparad och återläst via Lokalise-API.

### `component::datetime::services::set_value::description`
- Engelska: Sets the value of a date/time.
- Före: Ställer in värdet för en datum-/tidentitet.
- Efter: Ställer in värdet för en entitet som hanterar både datum och tid.
- Motivering: Undviker det oidiomatiska sammansatta ordet datum-/tidentitet.
- Sparad och återläst via Lokalise-API.

### `component::datetime::services::set_value::name`
- Engelska: Set date/time
- Före: Ställ in datum/tid
- Efter: Ställ in datum och tid
- Motivering: Skriver ut datum-/tid-begreppet naturligt på svenska.
- Sparad och återläst via Lokalise-API.

### `component::logbook::services::log::fields::entity_id::description`
- Engelska: Entity to reference in the activity.
- Före: Entitet att referera till i loggboksposten.
- Efter: Entiteten som loggboksposten ska referera till.
- Motivering: Gör fältets funktion tydlig och grammatisk.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::check_config::name`
- Engelska: Check Home Assistant configuration
- Före: Kontrollera konfigurationen
- Efter: Kontrollera Home Assistant-konfigurationen
- Motivering: Återställer den saknade produktkontexten från källtexten.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::set_location::description`
- Engelska: Updates the Home Assistant location.
- Före: Uppdaterar Home Assistant-platsen.
- Efter: Uppdaterar platsen för Home Assistant.
- Motivering: Gör possessiv sammansättning mer idiomatisk.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::set_location::name`
- Engelska: Set Home Assistant location
- Före: Ange plats
- Efter: Ange plats för Home Assistant
- Motivering: Återger hela källans målobjekt i åtgärdsetiketten.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::toggle::name`
- Engelska: Generic toggle
- Före: Generell växel
- Efter: Generisk växling
- Motivering: Generic avser generisk åtgärd i alla domäner; växel avser däremot själva enheten.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::turn_off::name`
- Engelska: Generic turn off
- Före: Generell avstängning
- Efter: Generisk avstängning
- Motivering: Harmoniserar generic med de närliggande generiska åtgärdsetiketterna.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::turn_on::name`
- Engelska: Generic turn on
- Före: Generell påslagning
- Efter: Generisk påslagning
- Motivering: Harmoniserar generic med de närliggande generiska åtgärdsetiketterna.
- Sparad och återläst via Lokalise-API.

### `component::hassio::services::backup_full::fields::location::description`
- Engelska: Name of a backup network storage to host backups.
- Före: Namn på en nätverkslagring för säkerhetskopiering som är värd för säkerhetskopior.
- Efter: Namn på nätverkslagringen som ska användas för säkerhetskopior.
- Motivering: Tar bort den onaturliga konstruktionen ”som är värd för säkerhetskopior”.
- Sparad och återläst via Lokalise-API.

### `component::hassio::services::backup_full::fields::name::description`
- Engelska: Optional (default = current date and time).
- Före: Valfritt (standard = aktuellt datum och tid).
- Efter: Valfritt (standardvärdet är aktuellt datum och klockslag).
- Motivering: Skriver om teknisk likhetsteckennotation till naturlig svensk text.
- Sparad och återläst via Lokalise-API.

### `component::homeassistant::services::check_config::description`
- Engelska: Checks the Home Assistant YAML-configuration files for errors. Errors will be shown in the Home Assistant logs.
- Före: Kontrollerar om Home Assistants YAML-konfigurationsfiler innehåller fel. Fel visas i loggarna för Home Assistant.
- Efter: Kontrollerar om YAML-konfigurationsfilerna för Home Assistant innehåller fel. Felen visas i Home Assistant-loggarna.
- Motivering: Tar bort den felaktiga possessiven ”Home Assistants” och gör produktnamnet korrekt på svenska.
- Sparad och återläst via Lokalise-API.

## Granskade aktiva nycklar utan ändring

- `component::huawei_lte::services::suspend_integration::fields::url::name` — `URL` → `URL`
- `component::huawei_lte::services::suspend_integration::name` — `Suspend integration` → `Pausa integration`
- `component::hue::services::activate_scene::description` — `Activates a Hue scene with more control over the options.` → `Aktiverar en Hue-scen med mer kontroll över alternativen.`
- `component::hue::services::activate_scene::fields::brightness::description` — `Set brightness for the scene.` → `Ställ in ljusstyrka för scenen.`
- `component::hue::services::activate_scene::fields::brightness::name` — `Brightness` → `Ljusstyrka`
- `component::hue::services::activate_scene::fields::dynamic::description` — `Enable dynamic mode of the scene.` → `Aktivera dynamiskt läge för scenen.`
- `component::hue::services::activate_scene::fields::dynamic::name` — `Dynamic` → `Dynamisk`
- `component::hue::services::activate_scene::fields::speed::description` — `Speed of dynamic palette for this scene.` → `Hastighet för den dynamiska paletten i den här scenen.`
- `component::hue::services::activate_scene::fields::speed::name` — `Speed` → `Hastighet`
- `component::hue::services::activate_scene::fields::transition::name` — `Transition` → `Övergång`
- `component::hue::services::activate_scene::name` — `Activate Hue scene` → `Aktivera Hue-scen`
- `component::hue::services::hue_activate_scene::description` — `Activates a Hue scene stored in the Hue hub.` → `Aktiverar en Hue-scen som lagrats i Hue-bryggan.`
- `component::hue::services::hue_activate_scene::fields::dynamic::description` — `Enable dynamic mode of the scene (V2 bridges and supported scenes only).` → `Aktivera dynamiskt läge för scenen (endast V2-bryggor och scener som stöds).`
- `component::hue::services::hue_activate_scene::fields::dynamic::name` — `Dynamic` → `Dynamisk`
- `component::hue::services::hue_activate_scene::fields::group_name::description` — `Name of Hue group/room from the Hue app.` → `Namn på Hue-gruppen eller Hue-rummet i Hue-appen.`
- `component::hue::services::hue_activate_scene::fields::group_name::name` — `Group` → `Grupp`
- `component::hue::services::hue_activate_scene::fields::scene_name::description` — `Name of Hue scene from the Hue app.` → `Namn på Hue-scenen i Hue-appen.`
- `component::hue::services::hue_activate_scene::fields::scene_name::name` — `Scene` → `Scen`
- `component::hue::services::hue_activate_scene::name` — `Activate scene` → `Aktivera scen`
- `component::conversation::services::process::description` — `Sends text to a conversation agent for processing.` → `Skickar text till en konversationsagent för bearbetning.`
- `component::conversation::services::process::fields::agent_id::description` — `Conversation agent to process your request. The conversation agent is the brains of your assistant. It processes the incoming text commands.` → `Den konversationsagent som ska behandla din förfrågan. Konversationsagenten är hjärnan i din assistent. Den bearbetar de inkommande textkommandona.`
- `component::conversation::services::process::fields::agent_id::name` — `Agent` → `Agent`
- `component::conversation::services::process::fields::language::description` — `Language of text. Defaults to server language.` → `Språk för text. Standardvärdet är serverns språk.`
- `component::conversation::services::process::fields::language::name` — `Language` → `Språk`
- `component::conversation::services::process::fields::text::description` — `Transcribed text input.` → `Transkriberad textinmatning.`
- `component::conversation::services::process::fields::text::name` — `Text` → `Text`
- `component::conversation::services::process::name` — `Process conversation` → `Bearbeta konversation`
- `component::switch::services::toggle::name` — `Toggle switch` → `Växla brytare`
- `component::switch::services::turn_off::description` — `Turns off a switch.` → `Slår av en brytare.`
- `component::switch::services::turn_off::name` — `Turn off switch` → `Stäng av brytare`
- `component::switch::services::turn_on::description` — `Turns on a switch.` → `Slår på en brytare.`
- `component::switch::services::turn_on::name` — `Turn on switch` → `Slå på brytare`
- `component::date::services::set_value::description` — `Sets the value of a date.` → `Ställer in värdet för en datumentitet.`
- `component::date::services::set_value::fields::date::description` — `The date to set.` → `Det datum som ska ställas in.`
- `component::date::services::set_value::fields::date::name` — `Date` → `Datum`
- `component::date::services::set_value::name` — `Set date` → `Ange datum`
- `component::datetime::services::set_value::fields::datetime::description` — `The date/time to set. The time zone of the Home Assistant instance is assumed.` → `Datum/tid som ska ställas in. Tidszonen för Home Assistant-instansen används.`
- `component::datetime::services::set_value::fields::datetime::name` — `Date & Time` → `Datum och tid`
- `component::logbook::services::log::description` — `Tracks a custom activity.` → `Registrerar en anpassad aktivitet.`
- `component::logbook::services::log::fields::domain::description` — `Determines which icon is used in the activity. The icon illustrates the integration domain related to this activity.` → `Bestämmer vilken ikon som används i loggboksposten. Ikonen illustrerar integrationsdomänen som är kopplad till loggboksposten.`
- `component::logbook::services::log::fields::domain::name` — `Domain` → `Domän`
- `component::logbook::services::log::fields::entity_id::name` — `Entity ID` → `Entitets-ID`
- `component::logbook::services::log::fields::message::description` — `Message of the activity.` → `Meddelande för loggboksposten.`
- `component::logbook::services::log::fields::message::name` — `Message` → `Meddelande`
- `component::logbook::services::log::fields::name::description` — `Custom name for an entity, can be referenced using the 'Entity ID' field.` → `Anpassat namn för en entitet. Det kan refereras till med fältet ”Entitets-ID”.`
- `component::logbook::services::log::fields::name::name` — `Name` → `Namn`
- `component::logbook::services::log::name` — `Log activity` → `Logga aktivitet`
- `component::script::services::reload::description` — `Reloads all the available scripts.` → `Laddar om alla tillgängliga skript.`
- `component::script::services::reload::name` — `Reload scripts` → `Ladda om skript`
- `component::script::services::toggle::description` — `Starts a script if it isn't running, stops it otherwise.` → `Startar ett skript om det inte redan är igång, stoppar det annars.`
- `component::script::services::toggle::name` — `Toggle script` → `Växla skript`
- `component::script::services::turn_off::description` — `Stops a running script.` → `Stoppar ett skript som körs.`
- `component::script::services::turn_off::name` — `Turn off script` → `Stäng av skript`
- `component::script::services::turn_on::description` — `Runs the sequence of actions defined in a script.` → `Utför den sekvens av åtgärder som definierats i ett skript.`
- `component::script::services::turn_on::name` — `Turn on script` → `Aktivera skript`
- `component::homeassistant::services::reload_config_entry::description` — `Reloads the config entry of the provided config entry ID.` → `Laddar om konfigurationsposten för det angivna ID:t.`
- `component::homeassistant::services::reload_config_entry::fields::entry_id::description` — `The configuration entry to reload.` → `Den konfigurationspost som ska laddas om.`
- `component::homeassistant::services::reload_config_entry::fields::entry_id::name` — `Config entry ID` → `ID för konfigurationspost`
- `component::homeassistant::services::reload_config_entry::name` — `Reload config entry` → `Ladda om konfigurationspost`
- `component::homeassistant::services::reload_core_config::description` — `Reloads the Core configuration from the YAML-configuration.` → `Laddar om Core-konfigurationen från YAML-konfigurationen.`
- `component::homeassistant::services::reload_core_config::name` — `Reload Core configuration` → `Ladda om Core-konfigurationen`
- `component::homeassistant::services::reload_custom_templates::description` — `Reloads Jinja2 templates found in the `custom_templates` folder in your config. New values will be applied on the next render of the template.` → `Laddar om Jinja2-mallar som finns i mappen `custom_templates` i din konfiguration. Nya värden kommer att tillämpas vid nästa rendering av mallen.`
- `component::homeassistant::services::reload_custom_templates::name` — `Reload custom Jinja2 templates` → `Ladda om anpassade Jinja2-mallar`
- `component::homeassistant::services::restart::description` — `Restarts Home Assistant.` → `Startar om Home Assistant.`
- `component::homeassistant::services::restart::name` — `Restart Home Assistant` → `Starta om Home Assistant`
- `component::homeassistant::services::save_persistent_states::description` — `Saves the persistent states immediately. Maintains the normal periodic saving interval.` → `Sparar de beständiga tillstånden omedelbart. Bibehåller det normala periodiska sparintervallet.`
- `component::homeassistant::services::save_persistent_states::name` — `Save persistent states` → `Spara beständiga tillstånd`
- `component::homeassistant::services::set_location::fields::latitude::description` — `Latitude of your location.` → `Latitud för din position.`
- `component::homeassistant::services::set_location::fields::latitude::name` — `Latitude` → `Latitud`
- `component::homeassistant::services::set_location::fields::longitude::description` — `Longitude of your location.` → `Longitud för din position.`
- `component::homeassistant::services::set_location::fields::longitude::name` — `Longitude` → `Longitud`
- `component::homeassistant::services::stop::description` — `Stops Home Assistant.` → `Stoppar Home Assistant.`
- `component::homeassistant::services::stop::name` — `Stop Home Assistant` → `Stoppa Home Assistant`
- `component::homeassistant::services::toggle::description` — `Generic action to toggle devices on/off under any domain.` → `Generisk åtgärd för att växla enheter på/av under valfri domän.`
- `component::homeassistant::services::turn_off::description` — `Generic action to turn devices off under any domain.` → `Generisk åtgärd för att stänga av enheter under valfri domän.`
- `component::homeassistant::services::turn_on::description` — `Generic action to turn devices on under any domain.` → `Generisk åtgärd för att slå på enheter under valfri domän.`
- `component::homeassistant::services::update_entity::description` — `Forces one or more entities to update their data.` → `Tvingar en eller flera entiteter att uppdatera sina data.`
- `component::homeassistant::services::update_entity::name` — `Update entity` → `Uppdatera entitet`
- `component::hassio::services::addon_restart::description` — `Restarts an add-on.` → `Startar om ett tillägg.`
- `component::hassio::services::addon_restart::fields::addon::description` — `The add-on to restart.` → `Tillägget som ska startas om.`
- `component::hassio::services::addon_restart::fields::addon::name` — `Add-on` → `Tillägg`
- `component::hassio::services::addon_restart::name` — `Restart add-on` → `Starta om tillägg`
- `component::hassio::services::addon_start::description` — `Starts an add-on.` → `Startar ett tillägg.`
- `component::hassio::services::addon_start::fields::addon::description` — `The add-on to start.` → `Tillägget som ska startas.`
- `component::hassio::services::addon_start::fields::addon::name` — `Add-on` → `Tillägg`
- `component::hassio::services::addon_start::name` — `Start add-on` → `Starta tillägg`
- `component::hassio::services::addon_stdin::description` — `Writes data to the add-on's standard input.` → `Skriver data till tilläggets standardindata.`
- `component::hassio::services::addon_stdin::fields::addon::description` — `The add-on to write to.` → `Tillägget som data ska skrivas till.`
- `component::hassio::services::addon_stdin::fields::addon::name` — `Add-on` → `Tillägg`
- `component::hassio::services::addon_stdin::name` — `Write data to add-on stdin` → `Skriv data till tilläggets standardindata`
- `component::hassio::services::addon_stop::description` — `Stops an add-on.` → `Stoppar ett tillägg.`
- `component::hassio::services::addon_stop::fields::addon::description` — `The add-on to stop.` → `Tillägget som ska stoppas.`
- `component::hassio::services::addon_stop::fields::addon::name` — `Add-on` → `Tillägg`
- `component::hassio::services::addon_stop::name` — `Stop add-on` → `Stoppa tillägg`
- `component::hassio::services::backup_full::description` — `Creates a full backup.` → `Skapar en fullständig säkerhetskopia.`
- `component::hassio::services::backup_full::fields::compressed::description` — `Compresses the backup files.` → `Komprimerar säkerhetskopiorna.`
- `component::hassio::services::backup_full::fields::compressed::name` — `Compressed` → `Komprimerad`
- `component::hassio::services::backup_full::fields::location::name` — `Location` → `Plats`
- `component::hassio::services::backup_full::fields::name::name` — `Name` → `Namn`
- `component::hassio::services::backup_full::fields::password::description` — `Password to protect the backup with.` → `Lösenord för att skydda säkerhetskopian.`
- `component::hassio::services::backup_full::fields::password::name` — `Password` → `Lösenord`
- `component::hassio::services::backup_full::name` — `Create a full backup` → `Skapa en fullständig säkerhetskopia`

## Äldre poster utan aktiv källväg

- Position 14664: `component::hassio::services::addon_update::description` — `Updates an add-on. This action should be used with caution since add-on updates can contain breaking changes. It is highly recommended that you review release notes/change logs before updating an add-on.` → `Uppdaterar ett tillägg. Den här åtgärden bör användas med försiktighet eftersom tilläggsuppdateringar kan innehålla icke-bakåtkompatibla ändringar. Vi rekommenderar starkt att du granskar viktig information/ändringsloggar innan du uppdaterar ett tillägg.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14665: `component::hassio::services::addon_update::fields::addon::description` — `The add-on to update.` → `Tillägget som ska uppdateras.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14666: `component::hassio::services::addon_update::fields::addon::name` — `Add-on` → `Tillägg`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14667: `component::hassio::services::addon_update::name` — `Update add-on` → `Uppdatera tillägg`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Verktyg och terminologi

svlang gav 10,0/10 i naturlighet och inga skrivregelträffar. Hunspell-SV kompletterades med Hue-scen/brygga, Hue-app/grupp/rum, V2-bryggor och Jinja2-mallar; 20 tester passerade, senaste Hunspell-repo-commit `0687c74`. Den enda stavningsflaggan är mappnamnet `custom_templates`, ett kodvärde ur källtexten.

## TMX och kvarstående hinder

Kanonisk TMX före append hade 54314 poster och SHA-256 `6ad2b38c0ef31b19c7af8f43d0e25df4d78469a1e6d47ba0a476f37670b6db5a`. TMX efter append och validering: 54415 poster, 101 nya och 19 uppdaterade/återverifierade; SHA-256 `915e01d0bf38663aab9bd3cd8e3be0070be6a4a842c3389534db327105cbdd40`. Lokalise-API:t nekar `is_reviewed`-statusändringar med HTTP 403; textändringarna är sparade och API-lästa tillbaka.

Nästa position: **14678**. Core-granskningen fortsätter; omfattningen är inte färdig.
