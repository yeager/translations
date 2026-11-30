# Home Assistant Core, batch 113: position 14198–14317

## Omfattning och kontroller

Granskade samtliga 120 Lokalise-positioner mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 84 direkta källmatchningar, 12 referenser och 24 äldre poster utan aktiv källväg. Alla 24 poster utan aktiv källväg var redan rapporterade; totalt 27 poster hade tidigare rapportspår. 93 aktiva poster är nygranskade och tre aktiva poster hade granskats tidigare.

Alla 120 poster saknar platshållarmismatch; tomma mål 0 och pluralposter 0. Samtliga 12 referenser stämmer mot 10 ägarsträngar. Guardian-ägaren `component::guardian::entity::valve::valve_controller::name` rättades från ”Ventilkontroll” till ”Ventilstyrenhet”; Lokalise synkade tre referensposter och de verifierades på nytt.

## Ändringar sparade i Lokalise

### `component::google::services::create_event::fields::in::name`
- Engelska: In
- Före: i
- Efter: Om
- Motivering: Fältet anger hur långt fram i tiden en händelse ska skapas. Svensk etikett ‘Om’ fungerar med ett angivet antal dagar eller veckor och motsvarar fältets funktion.
- Sparad och återläst via Lokalise-API.

### `component::google_mail::services::set_vacation::description`
- Engelska: Sets vacation responder settings for Google Mail.
- Före: Ställer in inställningarna för frånvarosvar i Google Mail.
- Efter: Konfigurerar frånvarosvaret i Google Mail.
- Motivering: Tar bort upprepningen ‘ställer in inställningarna’ och återger vacation responder som frånvarosvar.
- Sparad och återläst via Lokalise-API.

### `component::google_sheets::services::append_sheet::description`
- Engelska: Appends data to a worksheet in Google Sheets.
- Före: Lägger till data till ett kalkylark i Google Sheets.
- Efter: Lägger till data i ett kalkylark i Google Sheets.
- Motivering: Korrigerar prepositionsvalet; data läggs till i kalkylarket.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::pair_sensor::description`
- Engelska: Adds a new paired sensor to the valve controller.
- Före: Lägger till en ny parad sensor till ventilstyrenheten.
- Efter: Parkopplar en ny sensor med ventilstyrenheten.
- Motivering: Återger pairing som parkoppling och rättar konstruktionen ‘lägger till … till’.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::pair_sensor::fields::device_id::description`
- Engelska: The valve controller to add the sensor to.
- Före: Den ventilstyrenhet som sensorn ska läggas till.
- Efter: Ventilstyrenheten som sensorn ska parkopplas med.
- Motivering: Klargör att sensorn parkopplas med styrenheten.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::unpair_sensor::description`
- Engelska: Removes a paired sensor from the valve controller.
- Före: Tar bort en parad sensor från ventilstyrenheten.
- Efter: Tar bort en parkopplad sensor från ventilstyrenheten.
- Motivering: Använder tydligare svensk term för en sensor som är paired.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::unpair_sensor::fields::device_id::description`
- Engelska: The valve controller to remove the sensor from.
- Före: Den ventilstyrenhet som sensorn ska tas bort från.
- Efter: Ventilstyrenheten som sensorn ska kopplas bort från.
- Motivering: Anpassar fälttexten till åtgärden att koppla bort sensorn.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::description`
- Engelska: Upgrades the device firmware.
- Före: Uppdaterar enhetens firmware.
- Efter: Uppgraderar enhetens fasta programvara.
- Motivering: Följer svensk fackterm ‘fast programvara’ och återger upgrade konsekvent som uppgradera.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::fields::device_id::description`
- Engelska: The valve controller whose firmware should be upgraded.
- Före: Ventilstyrenheten vars firmware ska uppdateras.
- Efter: Ventilstyrenheten vars fasta programvara ska uppgraderas.
- Motivering: Följer svensk fackterm och källans upgrade.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::fields::filename::description`
- Engelska: The firmware filename.
- Före: Filnamn för firmware.
- Efter: Filnamn för den fasta programvaran.
- Motivering: Följer svensk fackterm och gör nominalfrasen idiomatisk.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::fields::port::description`
- Engelska: The port on which the firmware file is served.
- Före: Porten där firmwarefilen tillhandahålls.
- Efter: Porten där filen med den fasta programvaran görs tillgänglig.
- Motivering: Följer svensk fackterm och tydliggör vad servern tillhandahåller.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::fields::url::description`
- Engelska: The URL of the server hosting the firmware file.
- Före: Den URL-adress som firmware-filen tillhandahålls på.
- Efter: URL-adressen till servern där filen med den fasta programvaran finns.
- Motivering: Tar bort redundant ‘URL-adress’ och onaturlig konstruktion; följer svensk fackterm.
- Sparad och återläst via Lokalise-API.

### `component::guardian::services::upgrade_firmware::name`
- Engelska: Upgrade firmware
- Före: Uppdatera firmware
- Efter: Uppgradera fast programvara
- Motivering: Kort åtgärdsetikett med svensk fackterm och samma verb som källan.
- Sparad och återläst via Lokalise-API.

### `component::guardian::entity::valve::valve_controller::name`
- Engelska: Valve controller
- Före: Ventilkontroll
- Efter: Ventilstyrenhet
- Motivering: Rättar den delade referensägaren. Valve controller är styrenheten som hanterar ventilen; termen finns också i tidigare HA-granskning.
- Sparad och återläst via Lokalise-API.

## Granskade aktiva nycklar utan ändring

- `component::time::services::set_value::fields::time::name` — `Time` → `Tid`
- `component::time::services::set_value::name` — `Set time` → `Ställ in tid`
- `component::geniushub::services::set_switch_override::description` — `Overrides switch for a given duration.` → `Överstyr brytaren under en viss tid.`
- `component::geniushub::services::set_switch_override::fields::duration::description` — `The duration of the override. Optional, default 1 hour, maximum 24 hours.` → `Överstyrningens varaktighet. Valfritt. Standardvärdet är 1 timme, högst 24 timmar.`
- `component::geniushub::services::set_switch_override::fields::duration::name` — `Duration` → `Varaktighet`
- `component::geniushub::services::set_switch_override::name` — `Set switch override` → `Ställ in överstyrning av brytare`
- `component::geniushub::services::set_zone_mode::description` — `Sets the zone to an operating mode.` → `Ställer in zonens driftläge.`
- `component::geniushub::services::set_zone_mode::fields::entity_id::description` — `The zone's entity ID.` → `Zonens entitets-ID.`
- `component::geniushub::services::set_zone_mode::fields::entity_id::name` — `Entity` → `Entitet`
- `component::geniushub::services::set_zone_mode::fields::mode::description` — `The zone's operating mode.` → `Zonens driftläge.`
- `component::geniushub::services::set_zone_mode::fields::mode::name` — `Mode` → `Läge`
- `component::geniushub::services::set_zone_mode::name` — `Set zone mode` → `Ställ in zonläge`
- `component::geniushub::services::set_zone_override::description` — `Overrides the zone's setpoint for a given duration.` → `Överstyr zonens börvärde under en viss tid.`
- `component::geniushub::services::set_zone_override::fields::duration::description` — `The duration of the override. Optional, default 1 hour, maximum 24 hours.` → `Överstyrningens varaktighet. Valfritt. Standardvärdet är 1 timme, högst 24 timmar.`
- `component::geniushub::services::set_zone_override::fields::duration::name` — `Duration` → `Varaktighet`
- `component::geniushub::services::set_zone_override::fields::entity_id::description` — `The zone's entity ID.` → `Zonens entitets-ID.`
- `component::geniushub::services::set_zone_override::fields::entity_id::name` — `Entity` → `Entitet`
- `component::geniushub::services::set_zone_override::fields::temperature::description` — `The target temperature.` → `Måltemperatur.`
- `component::geniushub::services::set_zone_override::fields::temperature::name` — `Temperature` → `Temperatur`
- `component::geniushub::services::set_zone_override::name` — `Set zone override` → `Ställ in zonöverstyrning`
- `component::google::services::create_event::description` — `Adds a new event to a Google calendar.` → `Lägger till en ny händelse i en Google-kalender.`
- `component::google::services::create_event::fields::description::description` — `The description of the event. Optional.` → `Beskrivning av händelsen. Valfritt.`
- `component::google::services::create_event::fields::description::name` — `Description` → `Beskrivning`
- `component::google::services::create_event::fields::end_date::description` — `The date the whole day event should end.` → `Det datum då heldagshändelsen ska avslutas.`
- `component::google::services::create_event::fields::end_date::name` — `End date` → `Slutdatum`
- `component::google::services::create_event::fields::end_date_time::description` — `The date and time the event should end.` → `Datum och tid då händelsen ska sluta.`
- `component::google::services::create_event::fields::end_date_time::name` — `End time` → `Sluttid`
- `component::google::services::create_event::fields::in::description` — `Days or weeks that you want to create the event in.` → `Antal dagar eller veckor tills händelsen ska skapas.`
- `component::google::services::create_event::fields::location::description` — `The location of the event. Optional.` → `Plats för händelsen. Valfritt.`
- `component::google::services::create_event::fields::location::name` — `Location` → `Plats`
- `component::google::services::create_event::fields::start_date::description` — `The date the whole day event should start.` → `Det datum då heldagshändelsen ska börja.`
- `component::google::services::create_event::fields::start_date::name` — `Start date` → `Startdatum`
- `component::google::services::create_event::fields::start_date_time::description` — `The date and time the event should start.` → `Datum och tid då händelsen ska starta.`
- `component::google::services::create_event::fields::start_date_time::name` — `Start time` → `Starttid`
- `component::google::services::create_event::fields::summary::description` — `Acts as the title of the event.` → `Fungerar som titel för händelsen.`
- `component::google::services::create_event::fields::summary::name` — `Summary` → `Rubrik`
- `component::google::services::create_event::name` — `Create event in Google Calendar` → `Skapa händelse i Google Kalender`
- `component::google_assistant::services::request_sync::description` — `Sends a request_sync command to Google.` → `Skickar ett request_sync-kommando till Google.`
- `component::google_assistant::services::request_sync::fields::agent_user_id::description` — `Only needed for automations. Specific Home Assistant user ID (not username, ID in Settings > People > Users > under username) to sync with Google Home. Not needed when you use this action through Home Assistant frontend or API. Used in automation, script or other place where context.user_id is missing.` → `Behövs endast för automatiseringar. Det specifika användar-ID:t för Home Assistant (inte användarnamnet; ID:t finns under Inställningar > Personer > Användare > användarnamn) som ska synkroniseras med Google Home. Behövs inte när du använder åtgärden via Home Assistant-gränssnittet eller API:t. Används i automatiseringar, skript eller andra sammanhang där context.user_id saknas.`
- `component::google_assistant::services::request_sync::fields::agent_user_id::name` — `Agent user ID` → `Användar-ID för agent`
- `component::google_assistant::services::request_sync::name` — `Request sync` → `Begär synkronisering`
- `component::google_assistant_sdk::services::send_text_command::description` — `Sends a command as a text query to Google Assistant.` → `Skickar ett kommando som en textfråga till Google Assistant.`
- `component::google_assistant_sdk::services::send_text_command::fields::command::description` — `Command(s) to send to Google Assistant.` → `Ett eller flera kommandon att skicka till Google Assistant.`
- `component::google_assistant_sdk::services::send_text_command::fields::command::name` — `Command` → `Kommando`
- `component::google_assistant_sdk::services::send_text_command::fields::media_player::description` — `Name(s) of media player entities to play the Google Assistant's audio response on. This does not target the device for the command itself.` → `Namn på den eller de mediaspelarentiteter där Google Assistants ljudsvar ska spelas upp. Detta anger inte vilken enhet som ska utföra själva kommandot.`
- `component::google_assistant_sdk::services::send_text_command::fields::media_player::name` — `Media player entity` → `Mediaspelarentitet`
- `component::google_assistant_sdk::services::send_text_command::name` — `Send text command` → `Skicka textkommando`
- `component::google_mail::services::set_vacation::fields::enabled::description` — `Turn this off to end vacation responses.` → `Stäng av det här för att avsluta frånvarosvar.`
- `component::google_mail::services::set_vacation::fields::enabled::name` — `Enabled` → `Aktiverad`
- `component::google_mail::services::set_vacation::fields::end::description` — `Last day of the vacation.` → `Sista dagen på semestern.`
- `component::google_mail::services::set_vacation::fields::end::name` — `End` → `Slut`
- `component::google_mail::services::set_vacation::fields::message::description` — `Body of the email.` → `Meddelandetext i e-postmeddelandet.`
- `component::google_mail::services::set_vacation::fields::message::name` — `Message` → `Meddelande`
- `component::google_mail::services::set_vacation::fields::plain_text::description` — `Choose to send message in plain text or HTML.` → `Välj om meddelandet ska skickas i oformaterad text eller HTML.`
- `component::google_mail::services::set_vacation::fields::plain_text::name` — `Plain text` → `Oformaterad text`
- `component::google_mail::services::set_vacation::fields::restrict_contacts::description` — `Restrict automatic reply to contacts.` → `Begränsar automatiska svar till kontakter.`
- `component::google_mail::services::set_vacation::fields::restrict_contacts::name` — `Restrict to contacts` → `Begränsa till kontakter`
- `component::google_mail::services::set_vacation::fields::restrict_domain::description` — `Restrict automatic reply to domain. This only affects Google Workspace accounts.` → `Begränsar automatiska svar till domänen. Detta påverkar endast Google Workspace-konton.`
- `component::google_mail::services::set_vacation::fields::restrict_domain::name` — `Restrict to domain` → `Begränsa till domän`
- `component::google_mail::services::set_vacation::fields::start::description` — `First day of the vacation.` → `Första dagen på semestern.`
- `component::google_mail::services::set_vacation::fields::start::name` — `Start` → `Start`
- `component::google_mail::services::set_vacation::fields::title::description` — `The subject for the email.` → `Ämnesrad för e-postmeddelandet.`
- `component::google_mail::services::set_vacation::fields::title::name` — `Title` → `Ämne`
- `component::google_mail::services::set_vacation::name` — `Set vacation` → `Ställ in frånvarosvar`
- `component::google_sheets::services::append_sheet::fields::config_entry::description` — `The sheet to add data to.` → `Det kalkylark som data ska läggas till i.`
- `component::google_sheets::services::append_sheet::fields::config_entry::name` — `Sheet` → `Kalkylark`
- `component::google_sheets::services::append_sheet::fields::data::description` — `Data to be appended to the worksheet. This puts the values on new rows underneath the matching column (key). Any new key is placed on the top of a new column.` → `Data som ska läggas till i kalkylarket. Detta placerar värdena på en ny rad under den matchande kolumnen (nyckeln). Varje ny nyckel placeras överst i en ny kolumn.`
- `component::google_sheets::services::append_sheet::fields::data::name` — `Data` → `Data`
- `component::google_sheets::services::append_sheet::fields::worksheet::description` — `Name of the worksheet. Defaults to the first one in the document.` → `Namn på arbetsbladet. Som standard används det första i dokumentet.`
- `component::google_sheets::services::append_sheet::fields::worksheet::name` — `Worksheet` → `Arbetsblad`
- `component::google_sheets::services::append_sheet::name` — `Append data to Google sheet` → `Lägg till data i ett Google-kalkylark`
- `component::guardian::services::pair_sensor::fields::device_id::name` — `Valve controller` → `Ventilstyrenhet`
- `component::guardian::services::pair_sensor::fields::uid::description` — `The UID of the paired sensor.` → `UID för den parade sensorn.`
- `component::guardian::services::pair_sensor::fields::uid::name` — `UID` → `UID`
- `component::guardian::services::pair_sensor::name` — `Pair sensor` → `Para ihop sensor`
- `component::guardian::services::unpair_sensor::fields::device_id::name` — `Valve controller` → `Ventilstyrenhet`
- `component::guardian::services::unpair_sensor::fields::uid::description` — `The UID of the paired sensor.` → `UID för den parade sensorn.`
- `component::guardian::services::unpair_sensor::fields::uid::name` — `UID` → `UID`
- `component::guardian::services::unpair_sensor::name` — `Unpair sensor` → `Koppla bort sensorn`
- `component::guardian::services::upgrade_firmware::fields::device_id::name` — `Valve controller` → `Ventilstyrenhet`
- `component::guardian::services::upgrade_firmware::fields::filename::name` — `Filename` → `Filnamn`
- `component::guardian::services::upgrade_firmware::fields::port::name` — `Port` → `Port`
- `component::guardian::services::upgrade_firmware::fields::url::name` — `URL` → `URL`

## Äldre poster utan aktiv källväg

- Position 14218: `component::google::services::add_event::description` — `Adds a new calendar event.` → `Lägger till en ny kalenderhändelse.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14219: `component::google::services::add_event::fields::calendar_id::description` — `The id of the calendar you want.` → `ID:t för kalendern som du vill använda.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14220: `component::google::services::add_event::fields::calendar_id::name` — `Calendar ID` → `Kalender-ID`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14221: `component::google::services::add_event::fields::description::description` — `The description of the event. Optional.` → `Beskrivning av händelsen. Valfritt.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14222: `component::google::services::add_event::fields::description::name` — `Description` → `Beskrivning`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14223: `component::google::services::add_event::fields::end_date::description` — `The date the whole day event should end.` → `Det datum då heldagshändelsen ska avslutas.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14224: `component::google::services::add_event::fields::end_date::name` — `End date` → `Slutdatum`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14225: `component::google::services::add_event::fields::end_date_time::description` — `The date and time the event should end.` → `Datum och tid då händelsen ska avslutas.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14226: `component::google::services::add_event::fields::end_date_time::name` — `End time` → `Sluttid`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14227: `component::google::services::add_event::fields::in::description` — `Days or weeks that you want to create the event in.` → `Antal dagar eller veckor tills händelsen ska skapas.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14228: `component::google::services::add_event::fields::in::name` — `In` → `I`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14229: `component::google::services::add_event::fields::start_date::description` — `The date the whole day event should start.` → `Det datum då heldagshändelsen ska börja.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14230: `component::google::services::add_event::fields::start_date::name` — `Start date` → `Startdatum`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14231: `component::google::services::add_event::fields::start_date_time::description` — `The date and time the event should start.` → `Datum och tid då händelsen ska starta.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14232: `component::google::services::add_event::fields::start_date_time::name` — `Start time` → `Starttid`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14233: `component::google::services::add_event::fields::summary::description` — `Acts as the title of the event.` → `Fungerar som titel för händelsen.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14234: `component::google::services::add_event::fields::summary::name` — `Summary` → `Rubrik`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14235: `component::google::services::add_event::name` — `Add event` → `Lägg till händelse`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14312: `component::habitica::services::api_call::description` — `Calls Habitica API.` → `Anropar Habitica API.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14313: `component::habitica::services::api_call::fields::args::description` — `Any additional JSON or URL parameter arguments. See apidoc mentioned for path. Example uses same API endpoint.` → `Ytterligare JSON- eller URL-parameterargument. Se API-dokumentation för mer information. Exemplet använder samma API-slutpunkt.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14314: `component::habitica::services::api_call::fields::args::name` — `Args` → `Argument`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14315: `component::habitica::services::api_call::fields::name::description` — `Habitica's username to call for.` → `Habitica-användarnamnet som ska användas för anropet.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14316: `component::habitica::services::api_call::fields::name::name` — `Name` → `Namn`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14317: `component::habitica::services::api_call::fields::path::description` — `Items from API URL in form of an array with method attached at the end. Consult https://habitica.com/apidoc/. Example uses https://habitica.com/apidoc/#api-Task-CreateUserTasks.` → `Delar av API-URL:en i form av en matris, med metoden sist. Se https://habitica.com/apidoc/. Exemplet använder https://habitica.com/apidoc/#api-Task-CreateUserTasks.`. Tidigare rapporterad; ingen motsvarande aktiv nyckel i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Verktyg och terminologi

svlang gav 10,0/10 i naturlighet och inga skrivregelträffar. Frekvenskontrollen flaggade `Sheets` som ej frekvensbedömt; det är produktnamn och godkänns av Hunspell. Hunspell markerade `Mail` i produktnamnet Google Mail; den korrekta egennamnsformen `Mail` lades därför till i båda Hunspell-ordlistorna med regressionstest. Hunspell-SV:s 20 tester passerade; commit `032e445` pushad till arbetsgrenen. Övriga ord i förslagen gav inga stavningsflaggor.

## TMX och kvarstående hinder

Kanoniskt HA Core-TMX validerad med 54 130 poster, SHA-256 `6b0f0c1cfef74c26a02088ebf958583a0b7806b660a52e07877de6942242cfb9`. Historiska poster utan aktiv källväg behålls med status `source-path-follow-up`. Lokalise-API:t nekar fortsatt `is_reviewed`-statusändringar med HTTP 403; samtliga textändringar har sparats och lästs tillbaka.

Nästa position: **14318**. Core-granskningen fortsätter; omfattningen är inte färdig.
