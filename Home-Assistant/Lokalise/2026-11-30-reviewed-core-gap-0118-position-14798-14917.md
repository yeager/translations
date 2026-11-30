# Home Assistant Core, batch 118: position 14798–14917

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 104 direkta källmatchningar och 16 referenser. Fyra nycklar hade tidigare rapportspår; 116 granskas här för första gången. Samtliga referenser matchar sina 13 ägare. Platshållare 120/120, tomma mål 0 och pluralposter 0. 32 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::lametric::selector::sound::options::alarm6`
- Engelska: Alarm 6
- Före: Alarm 6
- Efter: Larm 6
- Motivering: Gör alarmetiketten konsekvent med övriga nummererade alarm.

### `component::lametric::selector::sound::options::letter_email`
- Engelska: Letter email
- Före: Brev e-post
- Efter: Brev och e-post
- Motivering: Rättar den svårtolkade sammansättningen till en naturlig svensk ljudetikett.

### `component::lametric::selector::sound::options::lose1`
- Engelska: Lose 1
- Före: Förlora 1
- Efter: Förlust 1
- Motivering: Ljudvalets namn avser förlustljud, inte uppmaningen ”förlora”.

### `component::lametric::selector::sound::options::lose2`
- Engelska: Lose 2
- Före: Förlora 2
- Efter: Förlust 2
- Motivering: Ljudvalets namn avser förlustljud, inte uppmaningen ”förlora”.

### `component::lametric::selector::sound::options::wind_short`
- Engelska: Wind short
- Före: Vind kort
- Efter: Vindpust
- Motivering: Återger ett kort vindljud med ett naturligt svenskt substantiv.

### `component::lametric::services::chart::fields::cycles::description`
- Engelska: The number of times to display the message. When set to 0, the message will be displayed until dismissed.
- Före: Antalet gånger meddelandet ska visas. Om satt till 0 så visas meddelandet tills det avvisas.
- Efter: Antalet gånger meddelandet ska visas. Om värdet är 0 visas meddelandet tills det stängs.
- Motivering: Gör villkorssatsen idiomatisk och beskriver tydligt vad noll betyder.

### `component::lametric::services::chart::fields::cycles::name`
- Engelska: Cycles
- Före: Cykler
- Efter: Antal visningar
- Motivering: Visar vad värdet räknar i stället för att återge cycles ordagrant.

### `component::cover::services::close_cover::name`
- Engelska: Close cover
- Före: Stäng
- Efter: Stäng skyddet
- Motivering: Lägger till objektet som saknas i den korta åtgärdsetiketten.

### `component::cover::services::open_cover::name`
- Engelska: Open cover
- Före: Öppna
- Efter: Öppna skyddet
- Motivering: Lägger till objektet som saknas i den korta åtgärdsetiketten.

### `component::cover::services::close_cover_tilt::description`
- Engelska: Tilts a cover to close.
- Före: Lutar ett skydd mot stängt läge.
- Efter: Vinklar skyddet till stängt läge.
- Motivering: Gör riktningen och resultatet av lutningsåtgärden tydligare.

### `component::cover::services::close_cover_tilt::name`
- Engelska: Close cover tilt
- Före: Stäng skyddets lutning
- Efter: Stäng skyddet genom att vinkla det
- Motivering: Gör klart att skyddet stängs genom att vinkla det.

### `component::cover::services::open_cover_tilt::description`
- Engelska: Tilts a cover open.
- Före: Lutar ett skydd mot öppet läge.
- Efter: Vinklar skyddet till öppet läge.
- Motivering: Gör riktningen och resultatet av lutningsåtgärden tydligare.

### `component::cover::services::open_cover_tilt::name`
- Engelska: Open cover tilt
- Före: Öppna skyddets lutning
- Efter: Öppna skyddet genom att vinkla det
- Motivering: Gör klart att skyddet öppnas genom att vinkla det.

### `component::cover::services::set_cover_position::name`
- Engelska: Set cover position
- Före: Ställ in position
- Efter: Ställ in skyddets position
- Motivering: Anger vilket objekts position som ändras.

### `component::cover::services::set_cover_tilt_position::description`
- Engelska: Moves a cover tilt to a specific position.
- Före: Lutar ett skydd till en specifik position.
- Efter: Ställer in skyddets lutning på en viss nivå.
- Motivering: Beskriver att åtgärden ställer in lutningen, inte flyttar den.

### `component::cover::services::set_cover_tilt_position::fields::tilt_position::description`
- Engelska: Target tilt positition.
- Före: Position att luta skyddet till.
- Efter: Önskad position för skyddets lutning.
- Motivering: Gör målvärdet och dess funktion tydliga.

### `component::cover::services::set_cover_tilt_position::fields::tilt_position::name`
- Engelska: Tilt position
- Före: Lutningsposition
- Efter: Lutning
- Motivering: Kortare och naturligare namn på inställningen.

### `component::cover::services::set_cover_tilt_position::name`
- Engelska: Set cover tilt position
- Före: Ställ in lutningsposition
- Efter: Ställ in skyddets lutning
- Motivering: Anger objektet och inställningen som åtgärden ändrar.

### `component::cover::services::stop_cover::name`
- Engelska: Stop cover
- Före: Stoppa
- Efter: Stoppa skyddet
- Motivering: Anger vilket objekts rörelse som stoppas.

### `component::cover::services::stop_cover_tilt::description`
- Engelska: Stops a tilting cover movement.
- Före: Stoppar rörelsen av ett skydds lutning.
- Efter: Stoppar rörelsen när skyddet vinklas.
- Motivering: Ersätter den otydliga konstruktionen ”ett skydds lutning”.

### `component::cover::services::stop_cover_tilt::name`
- Engelska: Stop cover tilt
- Före: Stoppa lutning
- Efter: Stoppa skyddets vinkling
- Motivering: Anger vilken rörelse som stoppas.

### `component::cover::services::toggle::description`
- Engelska: Toggles a cover open/closed.
- Före: Växlar ett skydd öppet/stängt.
- Efter: Växlar skyddets läge mellan öppet och stängt.
- Motivering: Skriver ut alternativen tydligt i stället för med snedstreck.

### `component::cover::services::toggle::name`
- Engelska: Toggle cover
- Före: Växla
- Efter: Växla skyddets läge
- Motivering: Anger vad som växlas.

### `component::cover::services::toggle_cover_tilt::description`
- Engelska: Toggles a cover tilt open/closed.
- Före: Växlar ett skydds lutning öppet/stängt.
- Efter: Växlar skyddets lutning mellan öppet och stängt läge.
- Motivering: Gör de två möjliga lägena tydliga.

### `component::cover::services::toggle_cover_tilt::name`
- Engelska: Toggle cover tilt
- Före: Växla lutning
- Efter: Växla skyddets lutning
- Motivering: Anger vilken egenskap som växlas.

### `component::siren::services::toggle::description`
- Engelska: Toggles a siren on/off.
- Före: Växlar sirenen på/av.
- Efter: Slår på eller av sirenen.
- Motivering: Skriver ut till/från-slagen som en naturlig svensk fras.

### `component::siren::services::toggle::name`
- Engelska: Toggle siren
- Före: Växla siren
- Efter: Slå på eller av sirenen
- Motivering: Anger åtgärden och behåller objektet.

### `component::siren::services::turn_off::name`
- Engelska: Turn off siren
- Före: Slå av siren
- Efter: Stäng av sirenen
- Motivering: Lägger till bestämd form och använder enhetlig avstängningsterminologi.

### `component::siren::services::turn_on::fields::tone::description`
- Engelska: The tone to emit. When `available_tones` property is a map, either the key or the value can be used. Must be supported by the integration.
- Före: Den ton som ska avges. När egenskapen `available_tones` är en mappning kan antingen nyckeln eller värdet användas. Måste stödjas av integrationen.
- Efter: Tonen som ska spelas upp. När egenskapen `available_tones` är en mappning kan du använda antingen nyckeln eller värdet. Värdet måste stödjas av integrationen.
- Motivering: Gör instruktionen direkt och skiljer mellan nyckel och värde.

### `component::siren::services::turn_on::fields::volume_level::description`
- Engelska: The volume. 0 is inaudible, 1 is the maximum volume. Must be supported by the integration.
- Före: Volymen. 0 är ohörbart, 1 är maxvolymen. Måste stödjas av integrationen.
- Efter: Volymen. 0 innebär att ljudet inte hörs och 1 är den högsta volymen. Måste stödjas av integrationen.
- Motivering: Gör värdenas betydelse grammatiskt tydlig.

### `component::matter::services::open_commissioning_window::description`
- Engelska: Allows adding one of your devices to another Matter network by opening the commissioning window for this Matter device for 60 seconds.
- Före: Tillåter att du lägger till en av dina enheter i ett annat Matter-nätverk genom att öppna driftsättningsfönstret för denna Matter-enhet i 60 sekunder.
- Efter: Gör det möjligt att lägga till en av dina enheter i ett annat Matter-nätverk genom att öppna driftsättningsfönstret för enheten i 60 sekunder.
- Motivering: Ersätter den oidiomatiska inledningen ”Tillåter att du”.

### `component::gardena_bluetooth::config::step::confirm::description`
- Engelska: Do you want to set up {name} ({identifier})?

Before you continue, make sure the device is in pairing mode.
- Före: Vill du ställa in {name} ({identifier})?

Innan du fortsätter, se till att enheten är i parkopplingsläge.
- Efter: Vill du konfigurera {name} ({identifier})?

Kontrollera att enheten är i parkopplingsläge innan du fortsätter.
- Motivering: Använder enhetlig konfigureringsterminologi och en direkt instruktion.

## Granskade nycklar utan ändring

- `component::lametric::selector::sound::options::alarm13` — `Alarm 13` → `Larm 13`
- `component::lametric::selector::sound::options::alarm2` — `Alarm 2` → `Larm 2`
- `component::lametric::selector::sound::options::alarm3` — `Alarm 3` → `Larm 3`
- `component::lametric::selector::sound::options::alarm4` — `Alarm 4` → `Larm 4`
- `component::lametric::selector::sound::options::alarm5` — `Alarm 5` → `Larm 5`
- `component::lametric::selector::sound::options::alarm7` — `Alarm 7` → `Larm 7`
- `component::lametric::selector::sound::options::alarm8` — `Alarm 8` → `Larm 8`
- `component::lametric::selector::sound::options::alarm9` — `Alarm 9` → `Larm 9`
- `component::lametric::selector::sound::options::bicycle` — `Bicycle` → `Cykel`
- `component::lametric::selector::sound::options::car` — `Car` → `Bil`
- `component::lametric::selector::sound::options::cash` — `Cash` → `Pengar`
- `component::lametric::selector::sound::options::cat` — `Cat` → `Katt`
- `component::lametric::selector::sound::options::dog` — `Dog 1` → `Hund 1`
- `component::lametric::selector::sound::options::dog2` — `Dog 2` → `Hund 2`
- `component::lametric::selector::sound::options::energy` — `Energy` → `Energi`
- `component::lametric::selector::sound::options::knock-knock` — `Knock knock` → `Knack-knack`
- `component::lametric::selector::sound::options::negative1` — `Negative 1` → `Negativ 1`
- `component::lametric::selector::sound::options::negative2` — `Negative 2` → `Negativ 2`
- `component::lametric::selector::sound::options::negative3` — `Negative 3` → `Negativ 3`
- `component::lametric::selector::sound::options::negative4` — `Negative 4` → `Negativ 4`
- `component::lametric::selector::sound::options::negative5` — `Negative 5` → `Negativ 5`
- `component::lametric::selector::sound::options::notification` — `Notification 1` → `Avisering 1`
- `component::lametric::selector::sound::options::notification2` — `Notification 2` → `Avisering 2`
- `component::lametric::selector::sound::options::notification3` — `Notification 3` → `Avisering 3`
- `component::lametric::selector::sound::options::notification4` — `Notification 4` → `Avisering 4`
- `component::lametric::selector::sound::options::open_door` — `Open door` → `Öppen dörr`
- `component::lametric::selector::sound::options::positive1` — `Positive 1` → `Positiv 1`
- `component::lametric::selector::sound::options::positive2` — `Positive 2` → `Positiv 2`
- `component::lametric::selector::sound::options::positive3` — `Positive 3` → `Positiv 3`
- `component::lametric::selector::sound::options::positive4` — `Positive 4` → `Positiv 4`
- `component::lametric::selector::sound::options::positive5` — `Positive 5` → `Positiv 5`
- `component::lametric::selector::sound::options::positive6` — `Positive 6` → `Positiv 6`
- `component::lametric::selector::sound::options::statistic` — `Statistic` → `Statistik`
- `component::lametric::selector::sound::options::thunder` — `Thunder` → `Åska`
- `component::lametric::selector::sound::options::water1` — `Water 1` → `Vatten 1`
- `component::lametric::selector::sound::options::water2` — `Water 2` → `Vatten 2`
- `component::lametric::selector::sound::options::win` — `Win 1` → `Vinst 1`
- `component::lametric::selector::sound::options::wind` — `Wind` → `Vind`
- `component::lametric::services::chart::description` — `Displays a chart on a LaMetric device.` → `Visar ett diagram på en LaMetric-enhet.`
- `component::lametric::services::chart::fields::data::description` — `The list of data points in the chart.` → `Listan över datapunkter i diagrammet.`
- `component::lametric::services::chart::fields::data::name` — `Data` → `Data`
- `component::lametric::services::chart::fields::device_id::description` — `The LaMetric device to display the chart on.` → `LaMetric-enheten att visa diagrammet på.`
- `component::lametric::services::chart::fields::device_id::name` — `Device` → `Enhet`
- `component::lametric::services::chart::fields::icon_type::description` — `The type of icon to display, indicating the nature of the notification.` → `Typen av ikon som ska visas, som anger vilken typ av meddelande det rör sig om.`
- `component::lametric::services::chart::fields::icon_type::name` — `Icon type` → `Typ av ikon`
- `component::lametric::services::chart::fields::priority::description` — `The priority of the notification. When the device is running in screensaver or kiosk mode, only critical priority notifications will be accepted.` → `Meddelandets prioritet. När enheten körs i skärmsläckar- eller kioskläge accepteras endast meddelanden med kritisk prioritet.`
- `component::lametric::services::chart::fields::priority::name` — `Priority` → `Prioritet`
- `component::lametric::services::chart::fields::sound::description` — `The notification sound to play.` → `Det meddelandeljud som ska spelas upp.`
- `component::lametric::services::chart::fields::sound::name` — `Sound` → `Ljud`
- `component::lametric::services::chart::name` — `Display a chart` → `Visa ett diagram`
- `component::lametric::services::message::description` — `Displays a message with an optional icon on a LaMetric device.` → `Visar ett meddelande med en valfri ikon på en LaMetric-enhet.`
- `component::lametric::services::message::fields::cycles::description` — `The number of times to display the message. When set to 0, the message will be displayed until dismissed.` → `Antalet gånger meddelandet ska visas. Om värdet är 0 visas meddelandet tills det stängs.`
- `component::lametric::services::message::fields::cycles::name` — `Cycles` → `Antal visningar`
- `component::lametric::services::message::fields::device_id::description` — `The LaMetric device to display the message on.` → `LaMetric-enheten att visa meddelandet på.`
- `component::lametric::services::message::fields::device_id::name` — `Device` → `Enhet`
- `component::lametric::services::message::fields::icon::description` — `The ID number of the icon or animation to display. List of all icons and their IDs can be found at: {icons_url}.` → `ID-numret för den ikon eller animering som ska visas. En lista över alla ikoner och deras ID-nummer finns på {icons_url}.`
- `component::lametric::services::message::fields::icon::name` — `Icon ID` → `Ikon-ID`
- `component::lametric::services::message::fields::icon_type::description` — `The type of icon to display, indicating the nature of the notification.` → `Typen av ikon som ska visas, som anger vilken typ av meddelande det rör sig om.`
- `component::lametric::services::message::fields::icon_type::name` — `Icon type` → `Typ av ikon`
- `component::lametric::services::message::fields::message::description` — `The message to display.` → `Det meddelande som ska visas.`
- `component::lametric::services::message::fields::message::name` — `Message` → `Meddelande`
- `component::lametric::services::message::fields::priority::description` — `The priority of the notification. When the device is running in screensaver or kiosk mode, only critical priority notifications will be accepted.` → `Meddelandets prioritet. När enheten körs i skärmsläckar- eller kioskläge accepteras endast meddelanden med kritisk prioritet.`
- `component::lametric::services::message::fields::priority::name` — `Priority` → `Prioritet`
- `component::lametric::services::message::fields::sound::description` — `The notification sound to play.` → `Det meddelandeljud som ska spelas upp.`
- `component::lametric::services::message::fields::sound::name` — `Sound` → `Ljud`
- `component::lametric::services::message::name` — `Display a message` → `Visa ett meddelande`
- `component::intent_script::services::reload::description` — `Reloads the intent script from the YAML-configuration.` → `Laddar om intent-skriptet från YAML-konfigurationen.`
- `component::intent_script::services::reload::name` — `Reload` → `Ladda om`
- `component::matter::services::open_commissioning_window::fields::device_id::description` — `The Matter device to add to the other Matter network.` → `Den Matter-enhet som ska läggas till i det andra Matter-nätverket.`
- `component::matter::services::open_commissioning_window::fields::device_id::name` — `Device` → `Enhet`
- `component::matter::services::open_commissioning_window::name` — `Open commissioning window` → `Öppna driftsättningsfönstret`
- `component::gardena_bluetooth::config::abort::already_configured` — `Device is already configured` → `Enheten är redan konfigurerad`
- `component::gardena_bluetooth::config::error::cannot_connect` — `Failed to connect: {error}` → `Det gick inte att ansluta: {error}`
- `component::gardena_bluetooth::config::step::user::data::address` — `Device` → `Enhet`
- `component::gardena_bluetooth::config::step::user::description` — `Choose a device to set up` → `Välj en enhet att konfigurera`
- `component::gardena_bluetooth::entity::switch::state::name` — `Open` → `Öppen`
- `component::cover::services::close_cover::description` — `Closes a cover.` → `Stänger ett skydd.`
- `component::cover::services::open_cover::description` — `Opens a cover.` → `Öppnar ett skydd.`
- `component::cover::services::set_cover_position::description` — `Moves a cover to a specific position.` → `Flyttar ett skydd till en specifik position.`
- `component::cover::services::set_cover_position::fields::position::description` — `Target position.` → `Position att flytta skyddet till.`
- `component::cover::services::set_cover_position::fields::position::name` — `Position` → `Position`
- `component::cover::services::stop_cover::description` — `Stops a cover's movement.` → `Stoppar ett skydds rörelse.`
- `component::siren::services::turn_off::description` — `Turns off a siren.` → `Stänger av sirenen.`
- `component::siren::services::turn_on::description` — `Turns on a siren.` → `Slår på sirenen.`
- `component::siren::services::turn_on::fields::duration::description` — `Number of seconds the sound is played. Must be supported by the integration.` → `Antal sekunder som ljudet spelas upp. Måste stödjas av integrationen.`
- `component::siren::services::turn_on::fields::duration::name` — `Duration` → `Varaktighet`
- `component::siren::services::turn_on::fields::tone::name` — `Tone` → `Ton`
- `component::siren::services::turn_on::fields::volume_level::name` — `Volume` → `Volym`

## Verktyg och osäkerheter

`svlang skrivregler` rapporterade inga fel. Naturlighetskontrollen av de 32 reviderade texterna gav i genomsnitt 10,0/10. Hunspell flaggade det etablerade HA-uttrycket `intent-skriptet`; ordlistan och regressionstesterna kompletterades. En kombinerad kontroll av hela katalogblocket gav brus från LaMetric-varumärket, kodnamn och tekniska identifierare; dessa har inte lagts till som svenska ord.

Ljudalternativen `Cash`, `Letter email`, `Lose 1/2` och `Wind short` saknar beskrivande metadata i Core-källan. De är översatta efter ordens sannolika funktion, men den exakta avsedda betydelsen bör kontrolleras mot själva LaMetric-ljuden. `Cash` har behållits som `Pengar`. Den generiska HA-domänen `cover` kan representera jalusier, luckor och andra skydd; ”skydd” har behållits för att inte begränsa åtgärderna till en viss enhetstyp.

## TMX och fortsättning

Kanonisk TMX före batchen: 54535 poster, SHA-256 `db5f69f8e86a822f43ca3b0f0f4b679f4e7a226302199a3987b2a09a25634202`. TMX efter append: 54653 poster, 118 tillagda och 2 befintliga poster uppdaterade/återverifierade; SHA-256 `f63b472267ac156d89880605d5cda123c56de6579643d3beef7b294aacfce5be`. Nästa position efter TMX-validering: **14918**. Lokalise kan inte sätta granskningsflaggan `is_reviewed` via API (HTTP 403 i tidigare försök); textvärdena är sparade och GET-lästa tillbaka. Core-granskningen fortsätter.
