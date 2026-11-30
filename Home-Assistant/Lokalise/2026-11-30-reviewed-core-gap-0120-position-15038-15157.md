# Home Assistant Core, batch 120: position 15038–15157

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 95 direkta källmatchningar och 25 referenser; inga nycklar saknar aktiv källväg. Tre nycklar hade tidigare rapportspår och 117 är nygranskade. Alla 25 referenser matchar sina 13 ägare efter att ett Insteon-alias synkades med dess gemensamma ägare. Platshållare 120/120, tomma mål 0 och pluralposter 0. 48 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::alarm_control_panel::services::alarm_disarm::description`
- Engelska: Disarms an alarm.
- Före: Larmar av ett larm.
- Efter: Avaktiverar larmet.
- Motivering: Undviker den upprepade konstruktionen ”larmar av ett larm”.

### `component::alarm_control_panel::services::alarm_disarm::fields::code::description`
- Engelska: Code to disarm the alarm.
- Före: Kod för att larma av larmet.
- Efter: Kod för att avaktivera larmet.
- Motivering: Gör kodens funktion tydlig utan att upprepa ordet larm.

### `component::alarm_control_panel::services::alarm_disarm::name`
- Engelska: Disarm alarm
- Före: Larma av
- Efter: Avaktivera larmet
- Motivering: Gör åtgärdsetiketten fullständig.

### `component::icloud::services::update::fields::account::description`
- Engelska: Your Apple Account username/email.
- Före: Ditt användarnamn/e-postadress för Apple-kontot.
- Efter: Ditt Apple-kontos användarnamn eller e-postadress.
- Motivering: Skriver Apple-konto idiomatiskt och ersätter snedstrecket med ett tydligt alternativ.

### `component::icloud::services::display_message::fields::sound::description`
- Engelska: To make a sound when displaying the message.
- Före: För att avge ett ljud på enheten när meddelandet visas.
- Efter: Aktivera om enheten ska spela upp ett ljud när meddelandet visas.
- Motivering: Återger fältets booleska funktion i stället för en lös infinitivfras.

### `component::icloud::services::lost_device::description`
- Engelska: Puts an Apple device in lost state.
- Före: Sätter en Apple-enhet i borttappat läge.
- Efter: Markerar en Apple-enhet som borttappad.
- Motivering: Gör funktionen tydlig och undviker ”sätter … i läge”.

### `component::icloud::services::lost_device::fields::device_name::description`
- Engelska: The name of the Apple device to set lost.
- Före: Namnet på den Apple-enhet som ska ställas in som borttappad.
- Efter: Namnet på Apple-enheten som ska markeras som borttappad.
- Motivering: Återger åtgärden som markering, inte som inställning.

### `component::icloud::services::lost_device::fields::number::description`
- Engelska: The phone number to call in lost mode. Must contain country code.
- Före: Det telefonnummer att ringa i borttappat läge. Måste innehålla landskod.
- Efter: Telefonnumret som ska ringas upp i borttappat läge. Ange landskod.
- Motivering: Rättar den ogrammatiska ”Det telefonnummer att ringa”.

### `component::icloud::services::play_sound::description`
- Engelska: Plays the Lost device sound on an Apple device.
- Före: Spelar upp ljudet för borttappad enhet på en Apple-enhet.
- Efter: Spelar upp ljudet för ”Borttappad enhet” på en Apple-enhet.
- Motivering: Gör egennamnet på Hitta-ljudet begripligt som titel.

### `component::icloud::services::update::description`
- Engelska: Asks for a state update of all devices linked to an Apple Account.
- Före: Ber om en tillståndsuppdatering av alla enheter kopplade till ett iCloud-konto.
- Efter: Begär en tillståndsuppdatering för alla enheter som är kopplade till ett Apple-konto.
- Motivering: Följer källans Apple Account; ”iCloud-konto” är föråldrad produktterminologi.

### `component::ifttt::services::push_alarm_state::name`
- Engelska: Push alarm state
- Före: Pusha tillstånd för larm
- Efter: Skicka larmtillstånd
- Motivering: Ersätter anglicismen ”pusha” med en svensk åtgärd.

### `component::ifttt::services::push_alarm_state::fields::entity_id::description`
- Engelska: Name of the alarm control panel which state has to be updated.
- Före: Namn på larmkontrollpanelen vars tillstånd ska uppdateras.
- Efter: Namnet på larmkontrollpanelen vars tillstånd ska uppdateras.
- Motivering: Lägger till bestämd form i fältbeskrivningen.

### `component::ifttt::services::trigger::description`
- Engelska: Triggers the configured IFTTT webhook.
- Före: Trigga den konfigurerade IFTTT-webhooken.
- Efter: Aktiverar den konfigurerade IFTTT-webhooken.
- Motivering: Använder en naturlig svensk verbform.

### `component::ifttt::services::trigger::fields::event::description`
- Engelska: The name of the event to send.
- Före: Namnet på det händelse som ska skickas.
- Efter: Namnet på händelsen som ska skickas.
- Motivering: Rättar genusfelet ”det händelse”.

### `component::ifttt::services::trigger::fields::value1::description`
- Engelska: Generic field to send data via the event.
- Före: Generiskt fält för att skicka data via händelsen.
- Efter: Generiskt fält för data som skickas via händelsen.
- Motivering: Gör fältets funktion naturlig och tydlig.

### `component::ifttt::services::trigger::name`
- Engelska: Trigger
- Före: Utlös
- Efter: Utlös IFTTT-händelse
- Motivering: Gör den korta etiketten begriplig i sitt service-sammanhang.

### `component::ihc::services::pulse::description`
- Engelska: Pulses an input on the IHC controller.
- Före: Pulsar en ingång på IHC-kontrollern.
- Efter: Skickar en puls till en ingång på IHC-styrenheten.
- Motivering: Återger pulsen som åtgärd och använder svensk term för controller.

### `component::ihc::services::pulse::name`
- Engelska: Pulse
- Före: Puls
- Efter: Skicka puls
- Motivering: Gör serviceetiketten till en tydlig åtgärd.

### `component::ihc::services::set_runtime_value_bool::fields::controller_id::description`
- Engelska: If you have multiple controllers, this is the index of your controller, starting with 0.
- Före: Detta är ditt index för dina styrenheter, om du har flera. Börjar på 0
- Efter: Om du har flera styrenheter anger det här indexet för den aktuella styrenheten. Indexeringen börjar på 0.
- Motivering: Tar bort upprepningen ”ditt … dina” och gör nollbaseringen tydlig.

### `component::ihc::services::set_runtime_value_bool::fields::controller_id::name`
- Engelska: Controller ID
- Före: Kontroller-ID
- Efter: Styrenhets-ID
- Motivering: Använder etablerad svensk term för controller.

### `component::ihc::services::set_runtime_value_bool::fields::ihc_id::description`
- Engelska: The integer IHC resource ID.
- Före: ID för IHC-resurs
- Efter: Heltals-ID för IHC-resursen.
- Motivering: Gör sammansättningen idiomatisk.

### `component::ihc::services::set_runtime_value_bool::fields::ihc_id::name`
- Engelska: IHC ID
- Före: IHC-ID
- Efter: IHC-resursens ID
- Motivering: Förtydligar vad ID:t identifierar.

### `component::ihc::services::set_runtime_value_bool::description`
- Engelska: Sets a boolean runtime value on the IHC controller.
- Före: Ställer in ett booleskt runtime-värde på IHC-kontrollern.
- Efter: Ställer in ett booleskt körtidsvärde på IHC-styrenheten.
- Motivering: Översätter runtime med en svensk term.

### `component::ihc::services::set_runtime_value_bool::name`
- Engelska: Set runtime value boolean
- Före: Ställ in booleskt runtime-värde
- Efter: Ställ in booleskt körtidsvärde
- Motivering: Tar bort den onödiga engelsk-svenska blandningen.

### `component::ihc::services::set_runtime_value_float::description`
- Engelska: Sets a float runtime value on the IHC controller.
- Före: Ställer in ett runtime-värde (float) på IHC-kontrollern.
- Efter: Ställer in ett flyttalsvärde vid körning på IHC-styrenheten.
- Motivering: Skriver float som flyttal och runtime som körning.

### `component::ihc::services::set_runtime_value_float::fields::value::description`
- Engelska: The float value to set.
- Före: Det flyttals-värde som ska ställas in.
- Efter: Flyttalsvärdet som ska ställas in.
- Motivering: Använder korrekt sammansättning för float value.

### `component::ihc::services::set_runtime_value_float::name`
- Engelska: Set runtime value float
- Före: Ställ in flyttal för runtime-värde
- Efter: Ställ in flyttalsvärde vid körning
- Motivering: Skriver ut datatypen på svenska.

### `component::ihc::services::set_runtime_value_int::description`
- Engelska: Sets an integer runtime value on the IHC controller.
- Före: Ställer in ett runtime-värde (integer) på IHC-kontrollern.
- Efter: Ställer in ett heltalsvärde vid körning på IHC-styrenheten.
- Motivering: Skriver integer som heltal och runtime som körning.

### `component::ihc::services::set_runtime_value_int::fields::value::description`
- Engelska: The integer value to set.
- Före: Det heltals-värde som ska ställas in.
- Efter: Heltalsvärdet som ska ställas in.
- Motivering: Använder korrekt sammansättning för integer value.

### `component::ihc::services::set_runtime_value_int::name`
- Engelska: Set runtime value integer
- Före: Ställ in heltal för runtime-värde
- Efter: Ställ in heltalsvärde vid körning
- Motivering: Skriver ut datatypen på svenska.

### `component::insteon::services::add_all_link::description`
- Engelska: Tells the Insteon Modem (IM) start All-Linking mode. Once the IM is in All-Linking mode, press the link button on the device to complete All-Linking.
- Före: Anger för Insteon-modemet (IM) att starta läget för All-Linking. När modemet är i det läget trycker du på länkknappen på enheten för att slutföra processen.
- Efter: Startar All-Link-länkning på Insteon-modemet (IM). När modemet är i länkningsläge trycker du på länkningsknappen på enheten för att slutföra länkningen.
- Motivering: Rättar ”Anger … att starta” och gör instruktionen direkt.

### `component::insteon::services::add_all_link::fields::group::description`
- Engelska: All-Link group number.
- Före: All-Link gruppnummer.
- Efter: Gruppnummer för All-Link.
- Motivering: Rättar den felaktiga sammansättningen ”All-Link gruppnummer”.

### `component::insteon::services::add_all_link::name`
- Engelska: Add All-Link
- Före: Lägg till All-Link
- Efter: Starta All-Link-länkning
- Motivering: Förklarar vad serviceåtgärden faktiskt gör.

### `component::insteon::services::add_default_links::name`
- Engelska: Add default links
- Före: Lägg till standardlänkar
- Efter: Lägg till standardlänkningar
- Motivering: Gör pluralformen tydlig.

### `component::insteon::services::add_default_links::fields::entity_id::description`
- Engelska: Name of the device to load. Use "all" to load the database of all devices.
- Före: Namnet på enheten som ska läsas in. Använd "all" för att läsa in databasen med alla enheter.
- Efter: Enheten vars databas ska läsas in. Använd ”all” för att läsa in databasen för alla enheter.
- Motivering: Synkar referensaliaset med den gemensamma källnyckelns svenska värde.

### `component::insteon::services::delete_all_link::description`
- Engelska: Tells the Insteon Modem (IM) to remove an All-Link record from the All-Link database of the IM and a device. Once the IM is set to delete the link, press the link button on the corresponding device to complete the process.
- Före: Anger för Insteon-modemet (IM) att ta bort en länkning mellan IM och en enhet från All-Link-databasen. När IM är inställd på att ta bort länken trycker du på länkknappen på motsvarande enhet för att slutföra processen.
- Efter: Instruerar Insteon-modemet (IM) att ta bort en All-Link-post ur All-Link-databasen i både modemet och enheten. När borttagningen har startats trycker du på länkningsknappen på enheten för att slutföra processen.
- Motivering: Återger båda databaserna och gör sekvensen begriplig.

### `component::insteon::services::delete_all_link::fields::group::description`
- Engelska: All-Link group number.
- Före: All-Link gruppnummer.
- Efter: Gruppnummer för All-Link.
- Motivering: Rättar den felaktiga sammansättningen ”All-Link gruppnummer”.

### `component::insteon::services::delete_all_link::name`
- Engelska: Delete All-Link
- Före: Ta bort All-Link
- Efter: Ta bort All-Link-länkning
- Motivering: Gör det klart vad som tas bort.

### `component::insteon::services::load_all_link_database::fields::entity_id::description`
- Engelska: Name of the device to load. Use "all" to load the database of all devices.
- Före: Namnet på enheten som ska läsas in. Använd "all" för att läsa in databasen med alla enheter.
- Efter: Enheten vars databas ska läsas in. Använd ”all” för att läsa in databasen för alla enheter.
- Motivering: Skriver instruktionen naturligt och tydliggör specialvärdet all.

### `component::insteon::services::load_all_link_database::fields::reload::description`
- Engelska: If enabled, all current records are cleared from memory (does not affect the device) and reloaded. Otherwise the existing records are left in place and only missing records are added.
- Före: Om den är aktiverad rensas alla aktuella poster från minnet (påverkar inte enheten) och laddas om på nytt. I annat fall lämnas de befintliga posterna kvar och endast saknade poster läggs till.
- Efter: Om det här alternativet aktiveras rensas alla befintliga poster i minnet (enheten påverkas inte) och databasen läses in på nytt. Annars behålls de befintliga posterna och endast de som saknas läggs till.
- Motivering: Tar bort upprepningen ”laddas om på nytt” och gör konsekvensen tydlig.

### `component::insteon::services::print_all_link_database::description`
- Engelska: Prints the All-Link database for a device. Requires that the All-Link database is loaded into memory.
- Före: Skriver ut All-Link-databasen för en enhet. Kräver att All-Link-databasen har lästs in i minnet.
- Efter: Skriver All-Link-databasen för en enhet till loggen. Databasen måste först ha lästs in i minnet.
- Motivering: Förklarar att Print skriver till loggen, inte till en skrivare.

### `component::insteon::services::print_all_link_database::fields::entity_id::description`
- Engelska: Name of the device to print.
- Före: Namnet på enheten som ska skrivas ut.
- Efter: Enheten vars databas ska skrivas till loggen.
- Motivering: Gör fältets funktion tydlig.

### `component::insteon::services::print_all_link_database::name`
- Engelska: Print All-Link database
- Före: Skriv ut All-Link-databas
- Efter: Skriv All-Link-databasen till loggen
- Motivering: Klargör vart utskriften går.

### `component::insteon::services::print_im_all_link_database::description`
- Engelska: Prints the All-Link database for the INSTEON Modem (IM).
- Före: Skriver ut All-Link-databasen för Insteon-modemet (IM).
- Efter: Skriver All-Link-databasen för Insteon-modemet (IM) till loggen.
- Motivering: Förklarar att Print skriver till loggen.

### `component::insteon::services::print_im_all_link_database::name`
- Engelska: Print IM All-Link database
- Före: Skriv ut IM All-Link-databas
- Efter: Skriv IM:s All-Link-databas till loggen
- Motivering: Klargör vart utskriften går.

### `component::insteon::services::scene_off::name`
- Engelska: Scene off
- Före: Scen av
- Efter: Stäng av scen
- Motivering: Gör scenåtgärden idiomatisk.

### `component::insteon::services::scene_on::name`
- Engelska: Scene on
- Före: Scen på
- Efter: Slå på scen
- Motivering: Gör scenåtgärden idiomatisk.

### `component::insteon::services::scene_on::fields::group::description`
- Engelska: INSTEON group or scene number.
- Före: Insteon grupp- eller scennummer
- Efter: Gruppnummer eller scennummer för Insteon.
- Motivering: Tar bort den avstavade konstruktionen ”Insteon grupp- eller” och rättar sammansättningen.

## Granskade nycklar utan ändring

- `component::alarm_control_panel::services::alarm_arm_vacation::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_arm_vacation::name` — `Arm alarm vacation` → `Larma på i semesterläge`
- `component::alarm_control_panel::services::alarm_disarm::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_trigger::description` — `Triggers an alarm manually.` → `Utlöser ett larm manuellt.`
- `component::alarm_control_panel::services::alarm_trigger::fields::code::description` — `Code to arm the alarm.` → `Kod för att aktivera larmet.`
- `component::alarm_control_panel::services::alarm_trigger::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_trigger::name` — `Trigger alarm` → `Utlös larm`
- `component::icloud::services::display_message::description` — `Displays a message on an Apple device.` → `Visar ett meddelande på en Apple-enhet.`
- `component::icloud::services::display_message::fields::account::description` — `Your Apple Account username/email.` → `Ditt Apple-kontos användarnamn eller e-postadress.`
- `component::icloud::services::display_message::fields::account::name` — `Account` → `Konto`
- `component::icloud::services::display_message::fields::device_name::description` — `The name of the Apple device to display the message.` → `Namnet på den Apple-enhet som meddelandet ska visas på.`
- `component::icloud::services::display_message::fields::device_name::name` — `Device name` → `Enhetens namn`
- `component::icloud::services::display_message::fields::message::description` — `The content of your message.` → `Innehållet i ditt meddelande.`
- `component::icloud::services::display_message::fields::message::name` — `Message` → `Meddelande`
- `component::icloud::services::display_message::fields::sound::name` — `Sound` → `Ljud`
- `component::icloud::services::display_message::name` — `Display message` → `Visa meddelande`
- `component::icloud::services::lost_device::fields::account::description` — `Your Apple Account username/email.` → `Ditt Apple-kontos användarnamn eller e-postadress.`
- `component::icloud::services::lost_device::fields::account::name` — `Account` → `Konto`
- `component::icloud::services::lost_device::fields::device_name::name` — `Device name` → `Enhetens namn`
- `component::icloud::services::lost_device::fields::message::description` — `The message to display in lost mode.` → `Meddelandet som ska visas i borttappat läge.`
- `component::icloud::services::lost_device::fields::message::name` — `Message` → `Meddelande`
- `component::icloud::services::lost_device::fields::number::name` — `Number` → `Telefonnummer`
- `component::icloud::services::lost_device::name` — `Lost device` → `Borttappad enhet`
- `component::icloud::services::play_sound::fields::account::description` — `Your Apple Account username/email.` → `Ditt Apple-kontos användarnamn eller e-postadress.`
- `component::icloud::services::play_sound::fields::account::name` — `Account` → `Konto`
- `component::icloud::services::play_sound::fields::device_name::description` — `The name of the Apple device to play the sound.` → `Namnet på den Apple-enhet som ljudet ska spelas upp på.`
- `component::icloud::services::play_sound::fields::device_name::name` — `Device name` → `Enhetens namn`
- `component::icloud::services::play_sound::name` — `Play sound` → `Spela upp ljud`
- `component::icloud::services::update::fields::account::name` — `Account` → `Konto`
- `component::icloud::services::update::name` — `Update` → `Uppdatera`
- `component::ifttt::services::push_alarm_state::description` — `Updates the alarm state to the specified value.` → `Uppdaterar larmets tillstånd till det angivna värdet.`
- `component::ifttt::services::push_alarm_state::fields::entity_id::name` — `Entity ID` → `Entitets-ID`
- `component::ifttt::services::push_alarm_state::fields::state::description` — `The state to which the alarm control panel has to be set.` → `Det tillstånd som larmkontrollpanelen ska ställas in på.`
- `component::ifttt::services::push_alarm_state::fields::state::name` — `State` → `Tillstånd`
- `component::ifttt::services::trigger::fields::event::name` — `Event` → `Händelse`
- `component::ifttt::services::trigger::fields::value1::name` — `Value 1` → `Värde 1`
- `component::ifttt::services::trigger::fields::value2::description` — `Generic field to send data via the event.` → `Generiskt fält för data som skickas via händelsen.`
- `component::ifttt::services::trigger::fields::value2::name` — `Value 2` → `Värde 2`
- `component::ifttt::services::trigger::fields::value3::description` — `Generic field to send data via the event.` → `Generiskt fält för data som skickas via händelsen.`
- `component::ifttt::services::trigger::fields::value3::name` — `Value 3` → `Värde 3`
- `component::ihc::services::pulse::fields::controller_id::description` — `If you have multiple controllers, this is the index of your controller, starting with 0.` → `Om du har flera styrenheter anger det här indexet för den aktuella styrenheten. Indexeringen börjar på 0.`
- `component::ihc::services::pulse::fields::controller_id::name` — `Controller ID` → `Styrenhets-ID`
- `component::ihc::services::pulse::fields::ihc_id::description` — `The integer IHC resource ID.` → `Heltals-ID för IHC-resursen.`
- `component::ihc::services::pulse::fields::ihc_id::name` — `IHC ID` → `IHC-resursens ID`
- `component::ihc::services::set_runtime_value_bool::fields::value::description` — `The boolean value to set.` → `Det booleska värdet som ska ställas in.`
- `component::ihc::services::set_runtime_value_bool::fields::value::name` — `Value` → `Värde`
- `component::ihc::services::set_runtime_value_float::fields::controller_id::description` — `If you have multiple controllers, this is the index of your controller, starting with 0.` → `Om du har flera styrenheter anger det här indexet för den aktuella styrenheten. Indexeringen börjar på 0.`
- `component::ihc::services::set_runtime_value_float::fields::controller_id::name` — `Controller ID` → `Styrenhets-ID`
- `component::ihc::services::set_runtime_value_float::fields::ihc_id::description` — `The integer IHC resource ID.` → `Heltals-ID för IHC-resursen.`
- `component::ihc::services::set_runtime_value_float::fields::ihc_id::name` — `IHC ID` → `IHC-resursens ID`
- `component::ihc::services::set_runtime_value_float::fields::value::name` — `Value` → `Värde`
- `component::ihc::services::set_runtime_value_int::fields::controller_id::description` — `If you have multiple controllers, this is the index of your controller, starting with 0.` → `Om du har flera styrenheter anger det här indexet för den aktuella styrenheten. Indexeringen börjar på 0.`
- `component::ihc::services::set_runtime_value_int::fields::controller_id::name` — `Controller ID` → `Styrenhets-ID`
- `component::ihc::services::set_runtime_value_int::fields::ihc_id::description` — `The integer IHC resource ID.` → `Heltals-ID för IHC-resursen.`
- `component::ihc::services::set_runtime_value_int::fields::ihc_id::name` — `IHC ID` → `IHC-resursens ID`
- `component::ihc::services::set_runtime_value_int::fields::value::name` — `Value` → `Värde`
- `component::insteon::services::add_all_link::fields::group::name` — `Group` → `Grupp`
- `component::insteon::services::add_all_link::fields::mode::description` — `Linking mode of the Insteon Modem.` → `Länkningsläge för Insteon-modemet.`
- `component::insteon::services::add_all_link::fields::mode::name` — `Mode` → `Läge`
- `component::insteon::services::add_default_links::description` — `Adds the default links between the device and the Insteon Modem (IM).` → `Lägger till standardlänkarna mellan enheten och Insteon-modemet (IM).`
- `component::insteon::services::add_default_links::fields::entity_id::name` — `Entity` → `Entitet`
- `component::insteon::services::delete_all_link::fields::group::name` — `Group` → `Grupp`
- `component::insteon::services::load_all_link_database::description` — `Loads the All-Link database for a device. WARNING - Loading a device All-Link database is very time consuming and inconsistent. This may take a LONG time and may need to be repeated to obtain all records.` → `Läser in All-Link-databasen för en enhet. VARNING: Att läsa in en enhets All-Link-databas är mycket tidskrävande och kan ge inkonsekventa resultat. Detta kan ta lång tid och kan behöva upprepas flera gånger för att få med alla poster.`
- `component::insteon::services::load_all_link_database::fields::entity_id::name` — `Entity` → `Entitet`
- `component::insteon::services::load_all_link_database::fields::reload::name` — `Reload` → `Ladda om`
- `component::insteon::services::load_all_link_database::name` — `Load All-Link database` → `Läs in All-Link-databasen`
- `component::insteon::services::print_all_link_database::fields::entity_id::name` — `Entity` → `Entitet`
- `component::insteon::services::scene_off::description` — `Triggers an INSTEON scene to turn OFF.` → `Stänger av en Insteon-scen.`
- `component::insteon::services::scene_off::fields::group::description` — `INSTEON group or scene number.` → `Gruppnummer eller scennummer för Insteon.`
- `component::insteon::services::scene_off::fields::group::name` — `Group` → `Grupp`
- `component::insteon::services::scene_on::description` — `Triggers an INSTEON scene to turn ON.` → `Slår på en Insteon-scen.`
- `component::insteon::services::scene_on::fields::group::name` — `Group` → `Grupp`

## Verktyg och uppföljning

`svlang skrivregler` rapporterade inga fel; naturlighetskontrollen av de 48 ändrade strängarna gav i genomsnitt 10,0/10. Hunspell-SV kompletterades med `IFTTT-händelse`, `IFTTT-webhook`, `IHC-resurs`, `IHC-styrenhet` och `IM`-böjningar. 11 tester och 10 deltester passerade; inga svenska ord flaggas kvar i intervallet.

## TMX och fortsättning

Kanonisk TMX före batchen: 54 765 poster, SHA-256 `20fa1fc43feb3d00b63fb0adeb7c175a3fd1747e9087c2dca08fb0f772250501`. TMX efter batchen: 54883 poster, 118 nya och 2 befintliga poster uppdaterade/återverifierade; SHA-256 `09106432c0994a70526b898e23b9acb373950fb4c7e2afb643b08cc61b7f13bb`. Nästa position: **15158**. Lokalise tillåter inte `is_reviewed`-flaggan via API (HTTP 403 i tidigare försök); alla textvärden är sparade och verifierade med GET. Granskningen fortsätter.
