# Home Assistant Core, batch 117: position 14678–14797

## Omfattning och verifiering

Granskades samtliga 120 nycklar mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och arkiverade tidigare rapporter. Intervallet har 97 direkta källmatchningar, 23 referensrader och 0 saknade källvägar. Alla 23 referenser matchar sina 21 ägare. Samtliga 120 platshållarkontroller passerade; tomma mål 0 och pluralposter 0. 22 ändringar sparades till Lokalise och återlästes via API.

## Ändringar sparade i Lokalise

### `component::hassio::services::restore_full::fields::slug::description`
- Engelska: Slug of backup to restore from.
- Före: Slug-ID från den backup som du vill återställa från.
- Efter: Slug för säkerhetskopian som ska återställas.
- Motivering: Tar bort det felaktiga ordet ”backup” och den överflödiga delen ”ID”.

### `component::hassio::services::restore_full::fields::slug::name`
- Engelska: Slug
- Före: Slug-ID
- Efter: Slug
- Motivering: Följer källans fältnamn utan att lägga till ”ID”.

### `component::hassio::services::restore_partial::fields::addons::description`
- Engelska: List of apps (formerly add-ons) to restore from the backup. Use the slug of each app. Legacy option - use apps instead.
- Före: Lista över appar (tidigare tillägg) att återställa från säkerhetskopian. Använd varje apps slug. Utdaterat alternativ – använd appar istället.
- Efter: Lista över appar (tidigare tillägg) som ska återställas från säkerhetskopian. Ange sluggen för varje app. Det här alternativet är föråldrat – använd i stället fältet för appar.
- Motivering: Rättar engelsk possessivformen ”apps”, uttrycker legacy-alternativet tydligt och använder säkerhetskopia.

### `component::hassio::services::restore_partial::fields::addons::name`
- Engelska: Add-ons (legacy)
- Före: Tillägg (utdaterad)
- Efter: Tillägg (äldre alternativ)
- Motivering: Rättar kongruensen och anger vad legacy betyder.

### `component::hassio::services::restore_partial::fields::slug::description`
- Engelska: Slug of backup to restore from.
- Före: Slug-ID från den backup som du vill återställa från.
- Efter: Slug för säkerhetskopian som ska återställas.
- Motivering: Tar bort det felaktiga ordet ”backup” och den överflödiga delen ”ID”.

### `component::hassio::services::restore_partial::fields::slug::name`
- Engelska: Slug
- Före: Slug-ID
- Efter: Slug
- Motivering: Följer källans fältnamn utan att lägga till ”ID”.

### `component::scene::services::create::fields::entities::name`
- Engelska: Entity states
- Före: Tillstånd för entitet
- Efter: Tillstånd för entiteter
- Motivering: Källan har pluralformen Entity states.

### `component::scene::services::create::fields::snapshot_entities::description`
- Engelska: List of entities to be included in the snapshot. By taking a snapshot, you record the current state of those entities. If you do not want to use the current state of all your entities for this scene, you can combine 'Entities snapshot' with 'Entity states'.
- Före: Lista över entiteter som ska ingå i ögonblicksbilden. Genom att ta en ögonblicksbild registrerar du det aktuella tillståndet för dessa entiteter. Om du inte vill spara tillståndet för alla dina entiteter i denna scen, kan du kombinera `Ögonblicksbild av entiteter` med `Tillstånd för entitet`.
- Efter: Lista över entiteter som ska ingå i ögonblicksbilden. Den registrerar entiteternas aktuella tillstånd. Om du inte vill använda alla entiteters aktuella tillstånd i scenen kan du kombinera `Ögonblicksbild av entiteter` med `Tillstånd för entiteter`.
- Motivering: Korrigerar fältnamnet till plural, tar bort en felaktig betydelseglidning från ”use” till ”spara” och förenklar formuleringen.

### `component::scene::services::turn_on::description`
- Engelska: Activates a scene.
- Före: Aktivera en scen
- Efter: Aktiverar en scen.
- Motivering: Korrigerar beskrivningen från imperativ till presens.

### `component::water_heater::services::set_operation_mode::fields::operation_mode::description`
- Engelska: New value of the operation mode. For a list of possible modes, refer to the integration documentation.
- Före: Nytt värde för driftläget. För en lista över möjliga lägen, se integrationsdokumentationen.
- Efter: Nytt värde för driftläget. En lista över tillgängliga lägen finns i integrationsdokumentationen.
- Motivering: Gör hänvisningen till dokumentationen idiomatisk.

### `component::water_heater::services::set_temperature::fields::operation_mode::description`
- Engelska: New value of the operation mode. For a list of possible modes, refer to the integration documentation.
- Före: Nytt värde för driftläget. För en lista över möjliga lägen, se integrationsdokumentationen.
- Efter: Nytt värde för driftläget. En lista över tillgängliga lägen finns i integrationsdokumentationen.
- Motivering: Harmoniserar samma källtext med den andra varmvattenberedaråtgärden.

### `component::fan::selector::direction::options::reverse`
- Engelska: Reverse
- Före: Omvänd
- Efter: Bakåt
- Motivering: Matchar alternativparet Framåt/Bakåt för fläktens rotationsriktning.

### `component::fan::services::oscillate::description`
- Engelska: Controls the oscillation of a fan.
- Före: Styr en fläkts oscillation.
- Efter: Styr fläktens svängning.
- Motivering: Ersätter det onödigt tekniska ”oscillation” med en tydlig svensk term.

### `component::fan::services::oscillate::fields::oscillating::description`
- Engelska: Turns oscillation on/off.
- Före: Slår på/av oscillation.
- Efter: Slår på eller av svängningen.
- Motivering: Översätter termen och skriver ut alternativen.

### `component::fan::services::oscillate::fields::oscillating::name`
- Engelska: Oscillating
- Före: Oscillerande
- Efter: Svängning
- Motivering: Använder ett begripligt substantiv som fältnamn.

### `component::fan::services::oscillate::name`
- Engelska: Oscillate fan
- Före: Oscillera fläkt
- Efter: Styr fläktens svängning
- Motivering: Gör åtgärdsetiketten naturlig och beskriver funktionen.

### `component::fan::services::set_direction::fields::direction::description`
- Engelska: Direction of the fan rotation.
- Före: Riktning för rotation.
- Efter: Fläktens rotationsriktning.
- Motivering: Gör objektet tydligt och använder en naturlig svensk sammansättning.

### `component::fan::services::set_direction::name`
- Engelska: Set fan direction
- Före: Ange fläktens riktning
- Efter: Ställ in fläktens rotationsriktning
- Motivering: Använder konsekvent teknisk benämning för den inställning som ändras.

### `component::fan::services::toggle::description`
- Engelska: Toggles a fan on/off.
- Före: Slår på/av en fläkt.
- Efter: Växlar fläkten mellan på och av.
- Motivering: Skriver ut toggle-funktionen naturligt i stället för att använda snedstreck.

### `component::fan::services::toggle::name`
- Engelska: Toggle fan
- Före: Växla fläkt
- Efter: Växla fläktens läge
- Motivering: Gör det tydligt vad som växlas.

### `component::hassio::services::backup_partial::fields::addons::description`
- Engelska: List of apps (formerly add-ons) to include in the backup. Use the slug of each app. Legacy option - use apps instead.
- Före: Lista över appar (tidigare tillägg) som ska inkluderas i säkerhetskopian. Använd varje apps slug. Utdaterat alternativ – använd appar istället.
- Efter: Lista över appar (tidigare tillägg) som ska ingå i säkerhetskopian. Ange sluggen för varje app. Det här alternativet är föråldrat – använd i stället fältet för appar.
- Motivering: Synkar beskrivningen med motsvarande återställningsfält och gör legacy-hänvisningen tydlig.

### `component::hassio::services::backup_partial::fields::addons::name`
- Engelska: Add-ons (legacy)
- Före: Tillägg (utdaterad)
- Efter: Tillägg (äldre alternativ)
- Motivering: Synkas med identisk referens i restore_partial.

## Granskade nycklar utan ändring

- `component::hassio::services::backup_partial::description` — `Creates a partial backup.` → `Skapar en partiell säkerhetskopia.`
- `component::hassio::services::backup_partial::fields::compressed::description` — `Compresses the backup files.` → `Komprimerar säkerhetskopiorna.`
- `component::hassio::services::backup_partial::fields::compressed::name` — `Compressed` → `Komprimerad`
- `component::hassio::services::backup_partial::fields::folders::description` — `List of directories to include in the backup.` → `Lista över kataloger att inkludera i säkerhetskopian.`
- `component::hassio::services::backup_partial::fields::folders::name` — `Folders` → `Mappar`
- `component::hassio::services::backup_partial::fields::homeassistant::description` — `Includes Home Assistant settings in the backup.` → `Inkluderar inställningar för Home Assistant i säkerhetskopian.`
- `component::hassio::services::backup_partial::fields::homeassistant::name` — `Home Assistant settings` → `Home Assistant-inställningar`
- `component::hassio::services::backup_partial::fields::location::description` — `Name of a backup network storage to host backups.` → `Namn på nätverkslagringen som ska användas för säkerhetskopior.`
- `component::hassio::services::backup_partial::fields::location::name` — `Location` → `Plats`
- `component::hassio::services::backup_partial::fields::name::description` — `Optional (default = current date and time).` → `Valfritt (standardvärdet är aktuellt datum och klockslag).`
- `component::hassio::services::backup_partial::fields::name::name` — `Name` → `Namn`
- `component::hassio::services::backup_partial::fields::password::description` — `Password to protect the backup with.` → `Lösenord för att skydda säkerhetskopian.`
- `component::hassio::services::backup_partial::fields::password::name` — `Password` → `Lösenord`
- `component::hassio::services::backup_partial::name` — `Create a partial backup` → `Skapa en partiell säkerhetskopia`
- `component::hassio::services::host_reboot::description` — `Reboots the host system.` → `Startar om värdsystemet.`
- `component::hassio::services::host_reboot::name` — `Reboot the host system` → `Starta om värdsystemet`
- `component::hassio::services::host_shutdown::description` — `Powers off the host system.` → `Stänger av värdsystemet.`
- `component::hassio::services::host_shutdown::name` — `Power off the host system` → `Stäng av värdsystemet`
- `component::hassio::services::restore_full::description` — `Restores from full backup.` → `Återställer från fullständig säkerhetskopia.`
- `component::hassio::services::restore_full::fields::password::description` — `Optional password.` → `Eventuellt lösenord.`
- `component::hassio::services::restore_full::fields::password::name` — `Password` → `Lösenord`
- `component::hassio::services::restore_full::name` — `Restore from full backup` → `Återställ från fullständig säkerhetskopia`
- `component::hassio::services::restore_partial::description` — `Restores from a partial backup.` → `Återställer från en partiell säkerhetskopia.`
- `component::hassio::services::restore_partial::fields::folders::description` — `List of directories to restore from the backup.` → `Lista över kataloger att återställa från säkerhetskopian.`
- `component::hassio::services::restore_partial::fields::folders::name` — `Folders` → `Mappar`
- `component::hassio::services::restore_partial::fields::homeassistant::description` — `Restores Home Assistant.` → `Återställer Home Assistant.`
- `component::hassio::services::restore_partial::fields::homeassistant::name` — `Home Assistant settings` → `Home Assistant-inställningar`
- `component::hassio::services::restore_partial::fields::password::description` — `Optional password.` → `Eventuellt lösenord.`
- `component::hassio::services::restore_partial::fields::password::name` — `Password` → `Lösenord`
- `component::hassio::services::restore_partial::name` — `Restore from partial backup` → `Återställ från partiell säkerhetskopia`
- `component::scene::services::apply::description` — `Activates a scene with configuration.` → `Aktiverar en scen med konfiguration.`
- `component::scene::services::apply::fields::entities::description` — `List of entities and their target state.` → `Lista över entiteter och deras måltillstånd.`
- `component::scene::services::apply::fields::entities::name` — `Entities state` → `Tillstånd för entiteter`
- `component::scene::services::apply::fields::transition::description` — `Time it takes the devices to transition into the states defined in the scene.` → `Den tid det tar för enheterna att övergå till de tillstånd som definieras i scenen.`
- `component::scene::services::apply::fields::transition::name` — `Transition` → `Övergångstid`
- `component::scene::services::apply::name` — `Apply scene` → `Tillämpa scen`
- `component::scene::services::create::description` — `Creates a new scene.` → `Skapar en ny scen.`
- `component::scene::services::create::fields::entities::description` — `List of entities and their target state. If your entities are already in the target state right now, use 'Entities snapshot' instead.` → `Lista över entiteter och deras måltillstånd. Om dina entiteter redan är i måltillståndet just nu, använd `Ögonblicksbild av entiteter` istället.`
- `component::scene::services::create::fields::scene_id::description` — `The entity ID of the new scene.` → `Den nya scenens entitets-ID.`
- `component::scene::services::create::fields::scene_id::name` — `Scene entity ID` → `Entitets-ID för scen`
- `component::scene::services::create::fields::snapshot_entities::name` — `Entities snapshot` → `Ögonblicksbild av entiteter`
- `component::scene::services::create::name` — `Create scene` → `Skapa scen`
- `component::scene::services::reload::description` — `Reloads the scenes from the YAML-configuration.` → `Laddar om scener från YAML-konfigurationen.`
- `component::scene::services::reload::name` — `Reload scenes` → `Ladda om scener`
- `component::scene::services::turn_on::fields::transition::description` — `Time it takes the devices to transition into the states defined in the scene.` → `Den tid det tar för enheterna att övergå till de tillstånd som definieras i scenen.`
- `component::scene::services::turn_on::fields::transition::name` — `Transition` → `Övergångstid`
- `component::scene::services::turn_on::name` — `Activate scene` → `Aktivera scen`
- `component::water_heater::services::set_away_mode::description` — `Sets the away mode of a water heater.` → `Ställer in bortaläge för en varmvattenberedare.`
- `component::water_heater::services::set_away_mode::fields::away_mode::description` — `New value of away mode.` → `Nytt värde för bortaläge.`
- `component::water_heater::services::set_away_mode::fields::away_mode::name` — `Away mode` → `Bortaläge`
- `component::water_heater::services::set_away_mode::name` — `Set water heater away mode` → `Ställ in bortaläge för varmvattenberedare`
- `component::water_heater::services::set_operation_mode::description` — `Sets the operation mode of a water heater.` → `Ställer in driftläget för en varmvattenberedare.`
- `component::water_heater::services::set_operation_mode::fields::operation_mode::name` — `Operation mode` → `Driftläge`
- `component::water_heater::services::set_operation_mode::name` — `Set water heater operation mode` → `Ställ in driftläge för varmvattenberedare`
- `component::water_heater::services::set_temperature::description` — `Sets the target temperature of a water heater.` → `Ställer in måltemperaturen för en varmvattenberedare.`
- `component::water_heater::services::set_temperature::fields::operation_mode::name` — `Operation mode` → `Driftläge`
- `component::water_heater::services::set_temperature::fields::temperature::description` — `New target temperature for the water heater.` → `Ny måltemperatur för varmvattenberedaren.`
- `component::water_heater::services::set_temperature::fields::temperature::name` — `Temperature` → `Temperatur`
- `component::water_heater::services::set_temperature::name` — `Set water heater target temperature` → `Ställ in måltemperaturen för varmvattenberedaren`
- `component::fan::selector::direction::options::forward` — `Forward` → `Framåt`
- `component::fan::services::decrease_speed::description` — `Decreases the speed of a fan.` → `Minskar fläktens hastighet.`
- `component::fan::services::decrease_speed::fields::percentage_step::description` — `Percentage step by which the speed should be decreased.` → `Procentuellt steg som hastigheten ska sänkas med.`
- `component::fan::services::decrease_speed::fields::percentage_step::name` — `Decrement` → `Minskning`
- `component::fan::services::decrease_speed::name` — `Decrease fan speed` → `Minska fläkthastigheten`
- `component::fan::services::increase_speed::description` — `Increases the speed of a fan.` → `Ökar fläktens hastighet.`
- `component::fan::services::increase_speed::fields::percentage_step::description` — `Percentage step by which the speed should be increased.` → `Procentuellt steg som hastigheten ska ökas med.`
- `component::fan::services::increase_speed::fields::percentage_step::name` — `Increment` → `Ökning`
- `component::fan::services::increase_speed::name` — `Increase fan speed` → `Öka fläkthastigheten`
- `component::fan::services::set_direction::description` — `Sets a fan's rotation direction.` → `Ställer in fläktens rotationsriktning.`
- `component::fan::services::set_direction::fields::direction::name` — `Direction` → `Riktning`
- `component::fan::services::set_percentage::description` — `Sets the speed of a fan.` → `Ställer in fläkthastigheten.`
- `component::fan::services::set_percentage::fields::percentage::description` — `Speed of the fan.` → `Fläktens hastighet.`
- `component::fan::services::set_percentage::fields::percentage::name` — `Percentage` → `Procent`
- `component::fan::services::set_percentage::name` — `Set fan speed` → `Ställ in fläkthastighet`
- `component::fan::services::set_preset_mode::description` — `Sets the preset mode of a fan.` → `Ställer in förinställt läge för en fläkt.`
- `component::fan::services::set_preset_mode::fields::preset_mode::description` — `Preset fan mode.` → `Förinställt fläktläge.`
- `component::fan::services::set_preset_mode::fields::preset_mode::name` — `Preset mode` → `Förinställt läge`
- `component::fan::services::set_preset_mode::name` — `Set fan preset mode` → `Ställ in förinställt läge`
- `component::fan::services::turn_off::description` — `Turns off a fan.` → `Stänger av en fläkt.`
- `component::fan::services::turn_off::name` — `Turn off fan` → `Stäng av fläkt`
- `component::fan::services::turn_on::description` — `Turns on a fan.` → `Slår på en fläkt.`
- `component::fan::services::turn_on::fields::percentage::description` — `Speed of the fan.` → `Fläktens hastighet.`
- `component::fan::services::turn_on::fields::percentage::name` — `Percentage` → `Procent`
- `component::fan::services::turn_on::fields::preset_mode::description` — `Preset fan mode.` → `Förinställt fläktläge.`
- `component::fan::services::turn_on::fields::preset_mode::name` — `Preset mode` → `Förinställt läge`
- `component::fan::services::turn_on::name` — `Turn on fan` → `Slå på fläkt`
- `component::template::services::reload::description` — `Reloads template entities from the YAML-configuration.` → `Laddar om mallentiteter från YAML-konfigurationen.`
- `component::template::services::reload::name` — `Reload template entities` → `Ladda om mallentiteter`
- `component::lametric::selector::icon_type::options::alert` — `Alert` → `Varning`
- `component::lametric::selector::icon_type::options::info` — `Info` → `Info`
- `component::lametric::selector::icon_type::options::none` — `None` → `Ingen`
- `component::lametric::selector::priority::options::critical` — `Critical` → `Kritisk`
- `component::lametric::selector::priority::options::info` — `Info` → `Info`
- `component::lametric::selector::priority::options::warning` — `Warning` → `Varning`
- `component::lametric::selector::sound::options::alarm1` — `Alarm 1` → `Larm 1`
- `component::lametric::selector::sound::options::alarm10` — `Alarm 10` → `Larm 10`
- `component::lametric::selector::sound::options::alarm11` — `Alarm 11` → `Larm 11`
- `component::lametric::selector::sound::options::alarm12` — `Alarm 12` → `Larm 12`

## Referenskontroll

23/23 referensrader stämmer mot 21 ägare. Underlag: `2026-11-30-reviewed-core-gap-0117-position-14678-14797-references.json`.

## Hunspell-SV

Hunspell fångade `sluggen`, svensk bestämd form av den etablerade tekniska termen `slug`. Formen och böjningarna `slug`, `sluggen`, `sluggar`, `sluggarna` finns i ordlistan och regressionstesterna. Tester: 11 passerade och 10 deltester passerade. Commit `5f59445` på `codex/ha-core-terms-20261129`.

## TMX och fortsättning

Kanonisk TMX före batchen: 54 415 poster, SHA-256 `915e01d0bf38663aab9bd3cd8e3be0070be6a4a842c3389534db327105cbdd40`. Efter: 54535 poster; 120 tillagda; SHA-256 `db5f69f8e86a822f43ca3b0f0f4b679f4e7a226302199a3987b2a09a25634202`. Format och metadata validerades med `validate_home_assistant_core_tmx.py`.

Lokalise-API:t kan inte sätta `is_reviewed`-flaggan (HTTP 403 i tidigare försök); textvärdena är däremot sparade och verifierade med GET. Nästa position: **14798**. Granskningen fortsätter.
