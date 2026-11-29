# Home Assistant Core, batch 99: position 12518–12637

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 99 direkta källmatchningar, 17 referenser och fyra äldre Modbus-nycklar utan aktiv källväg. Alla fyra saknade källvägar är redan dokumenterade i tidigare full-core-granskning. De 116 aktiva raderna saknade tidigare fullnyckelrapport.

34 översättningar ändrades i Lokalise och API-lästes tillbaka. 82 aktiva värden behölls. Alla 17 aliasreferenser matchar efter livekontroll sina 14 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` utan fynd. Hunspell-sv fick svenska Modbus-/MotionEye-termer och källbelagda namn för Modbus, MotionEye, Neato, Netatmo, Botvac, TDBU och Welcome; alla batchsträngar godkänns efter att registerkoderna undantagits, och testsviten passerade 20/20. Ordlistan pushades i commit `9aebdaa`; ingen release skapades.

## Aktuella nycklar

### 12518. `component::minio::services::put::fields::file_path::description`
- Engelska: File path on local filesystem.
- Befintlig svenska: Filens sökväg på det lokala filsystemet.
- Granskad svenska: Filens sökväg på det lokala filsystemet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12519. `component::minio::services::put::fields::file_path::name`
- Engelska: File path
- Befintlig svenska: Filsökväg
- Granskad svenska: Filsökväg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12520. `component::minio::services::put::fields::key::description`
- Engelska: Object key of the file.
- Befintlig svenska: Filens objektnyckel.
- Granskad svenska: Filens objektnyckel.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12521. `component::minio::services::put::fields::key::name`
- Engelska: Key
- Befintlig svenska: Nyckel
- Granskad svenska: Nyckel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12522. `component::minio::services::put::name`
- Engelska: Put
- Befintlig svenska: Ladda upp
- Granskad svenska: Ladda upp
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12523. `component::minio::services::remove::description`
- Engelska: Deletes file from Minio.
- Befintlig svenska: Tar bort fil från Minio.
- Granskad svenska: Tar bort en fil från MinIO.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar varumärkets officiella stavning och lägger till svensk artikel.

### 12524. `component::minio::services::remove::fields::bucket::description`
- Engelska: Bucket to use.
- Befintlig svenska: Bucket som ska användas.
- Granskad svenska: Bucket som ska användas.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12525. `component::minio::services::remove::fields::bucket::name`
- Engelska: Bucket
- Befintlig svenska: Bucket
- Granskad svenska: Bucket
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12526. `component::minio::services::remove::fields::key::description`
- Engelska: Object key of the file.
- Befintlig svenska: Filens objektnyckel.
- Granskad svenska: Filens objektnyckel.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12527. `component::minio::services::remove::fields::key::name`
- Engelska: Key
- Befintlig svenska: Nyckel
- Granskad svenska: Nyckel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12528. `component::minio::services::remove::name`
- Engelska: Remove
- Befintlig svenska: Ta bort
- Granskad svenska: Ta bort
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12529. `component::modbus::services::reload::description`
- Engelska: Reloads all Modbus entities.
- Befintlig svenska: Laddar om alla Modbus-entiteter.
- Granskad svenska: Laddar om alla Modbus-entiteter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12530. `component::modbus::services::reload::name`
- Engelska: Reload
- Befintlig svenska: Ladda om
- Granskad svenska: Ladda om
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12535. `component::modbus::services::stop::description`
- Engelska: Stops a Modbus hub.
- Befintlig svenska: Stoppar Modbus-hubben.
- Granskad svenska: Stoppar Modbus-hubben.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12536. `component::modbus::services::stop::fields::hub::description`
- Engelska: Modbus hub name.
- Befintlig svenska: Namn på Modbus-hubben.
- Granskad svenska: Namn på Modbus-hubben.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12537. `component::modbus::services::stop::fields::hub::name`
- Engelska: Hub
- Befintlig svenska: Hubb
- Granskad svenska: Hubb
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12538. `component::modbus::services::stop::name`
- Engelska: Stop
- Befintlig svenska: Stoppa
- Granskad svenska: Stoppa
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12539. `component::modbus::services::write_coil::description`
- Engelska: Writes to a Modbus coil.
- Befintlig svenska: Skriver till en Modbus-spole.
- Granskad svenska: Skriver till en Modbus-spole.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12540. `component::modbus::services::write_coil::fields::address::description`
- Engelska: Address of the register to write to.
- Befintlig svenska: Adress för det register som ska skrivas till.
- Granskad svenska: Adress för det register som ska skrivas till.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12541. `component::modbus::services::write_coil::fields::address::name`
- Engelska: Address
- Befintlig svenska: Adress
- Granskad svenska: Adress
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12542. `component::modbus::services::write_coil::fields::hub::description`
- Engelska: Modbus hub name.
- Befintlig svenska: Namn på Modbus-hubben.
- Granskad svenska: Namn på Modbus-hubben.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12543. `component::modbus::services::write_coil::fields::hub::name`
- Engelska: Hub
- Befintlig svenska: Hubb
- Granskad svenska: Hubb
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12544. `component::modbus::services::write_coil::fields::slave::description`
- Engelska: Address of the Modbus unit/server.
- Befintlig svenska: Adress till Modbus-enheten/servern.
- Granskad svenska: Adress till Modbus-enheten/servern.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12545. `component::modbus::services::write_coil::fields::slave::name`
- Engelska: Server
- Befintlig svenska: Server
- Granskad svenska: Server
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12546. `component::modbus::services::write_coil::fields::state::description`
- Engelska: State to write.
- Befintlig svenska: Tillstånd som ska skrivas.
- Granskad svenska: Tillstånd som ska skrivas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12547. `component::modbus::services::write_coil::fields::state::name`
- Engelska: State
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12548. `component::modbus::services::write_coil::name`
- Engelska: Write coil
- Befintlig svenska: Skriv spole
- Granskad svenska: Skriv till spole
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänstens åtgärd naturlig på svenska.

### 12549. `component::modbus::services::write_register::description`
- Engelska: Writes to a Modbus holding register.
- Befintlig svenska: Skriver till ett Modbus-hållregister.
- Granskad svenska: Skriver till ett Modbus-hållregister.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12550. `component::modbus::services::write_register::fields::address::description`
- Engelska: Address of the holding register to write to.
- Befintlig svenska: Adress till hållregistret som ska skrivas till.
- Granskad svenska: Adressen till hållregistret som ska skrivas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar bestämd form och gör fältbeskrivningen idiomatisk.

### 12551. `component::modbus::services::write_register::fields::address::name`
- Engelska: Address
- Befintlig svenska: Adress
- Granskad svenska: Adress
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12552. `component::modbus::services::write_register::fields::hub::description`
- Engelska: Modbus hub name.
- Befintlig svenska: Namn på Modbus-hubben.
- Granskad svenska: Namn på Modbus-hubben.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12553. `component::modbus::services::write_register::fields::hub::name`
- Engelska: Hub
- Befintlig svenska: Hubb
- Granskad svenska: Hubb
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12554. `component::modbus::services::write_register::fields::slave::description`
- Engelska: Address of the Modbus unit/server.
- Befintlig svenska: Adress till Modbus-enheten/servern.
- Granskad svenska: Adress till Modbus-enheten/servern.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12555. `component::modbus::services::write_register::fields::slave::name`
- Engelska: Server
- Befintlig svenska: Server
- Granskad svenska: Server
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12556. `component::modbus::services::write_register::fields::value::description`
- Engelska: Value (single value or array) to write.
- Befintlig svenska: Värde (enskilt värde eller matris) som ska skrivas.
- Granskad svenska: Värde som ska skrivas (ett enskilt värde eller en lista).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Array motsvarar här listan i källans exempel [4, 0], inte en matris.

### 12557. `component::modbus::services::write_register::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12558. `component::modbus::services::write_register::name`
- Engelska: Write register
- Befintlig svenska: Skriv register
- Granskad svenska: Skriv till register
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänsteetiketten idiomatisk på svenska.

### 12559. `component::modern_forms::services::clear_fan_sleep_timer::description`
- Engelska: Clears the sleep timer on a Modern Forms fan.
- Befintlig svenska: Rensar insomningstimern på en Modern Forms-fläkt.
- Granskad svenska: Rensar insomningstimern på en Modern Forms-fläkt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12560. `component::modern_forms::services::clear_fan_sleep_timer::name`
- Engelska: Clear fan sleep timer
- Befintlig svenska: Rensa fläktens insomningstimer
- Granskad svenska: Rensa fläktens insomningstimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12561. `component::modern_forms::services::clear_light_sleep_timer::description`
- Engelska: Clears the sleep timer on a Modern Forms light.
- Befintlig svenska: Rensar insomningstimern på en Modern Forms-lampa.
- Granskad svenska: Rensar insomningstimern på en Modern Forms-lampa.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12562. `component::modern_forms::services::clear_light_sleep_timer::name`
- Engelska: Clear light sleep timer
- Befintlig svenska: Rensa lampans insomningstimer
- Granskad svenska: Rensa lampans insomningstimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12563. `component::modern_forms::services::set_fan_sleep_timer::description`
- Engelska: Sets a sleep timer on a Modern Forms fan.
- Befintlig svenska: Ställer in en insomningstimer på en Modern Forms-fläkt.
- Granskad svenska: Ställer in en insomningstimer på en Modern Forms-fläkt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12564. `component::modern_forms::services::set_fan_sleep_timer::fields::sleep_time::description`
- Engelska: Number of minutes to set the timer.
- Befintlig svenska: Antal minuter som timern ska ställas in på.
- Granskad svenska: Antal minuter som timern ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12565. `component::modern_forms::services::set_fan_sleep_timer::fields::sleep_time::name`
- Engelska: Sleep time
- Befintlig svenska: Insomningstid
- Granskad svenska: Insomningstid
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12566. `component::modern_forms::services::set_fan_sleep_timer::name`
- Engelska: Set fan sleep timer
- Befintlig svenska: Ställ in fläktens insomningstimer
- Granskad svenska: Ställ in fläktens insomningstimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12567. `component::modern_forms::services::set_light_sleep_timer::description`
- Engelska: Sets a sleep timer on a Modern Forms light.
- Befintlig svenska: Ställer in en insomningstimer på en Modern Forms-lampa.
- Granskad svenska: Ställer in en insomningstimer på en Modern Forms-lampa.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12568. `component::modern_forms::services::set_light_sleep_timer::fields::sleep_time::description`
- Engelska: Number of minutes to set the timer.
- Befintlig svenska: Antal minuter som timern ska ställas in på.
- Granskad svenska: Antal minuter som timern ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12569. `component::modern_forms::services::set_light_sleep_timer::fields::sleep_time::name`
- Engelska: Sleep time
- Befintlig svenska: Insomningstid
- Granskad svenska: Insomningstid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12570. `component::modern_forms::services::set_light_sleep_timer::name`
- Engelska: Set light sleep timer
- Befintlig svenska: Ställ in lampans insomningstimer
- Granskad svenska: Ställ in lampans insomningstimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12571. `component::monoprice::services::restore::description`
- Engelska: Restores a snapshot of the media player zone.
- Befintlig svenska: Återställer en ögonblicksbild av mediaspelarens zon.
- Granskad svenska: Återställer en ögonblicksbild av mediaspelarens zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12572. `component::monoprice::services::restore::name`
- Engelska: Restore
- Befintlig svenska: Återställ
- Granskad svenska: Återställ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12573. `component::monoprice::services::snapshot::description`
- Engelska: Takes a snapshot of the media player zone.
- Befintlig svenska: Tar en ögonblicksbild av mediaspelarens zon.
- Granskad svenska: Tar en ögonblicksbild av mediaspelarens zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12574. `component::monoprice::services::snapshot::name`
- Engelska: Snapshot
- Befintlig svenska: Ögonblicksbild
- Granskad svenska: Ögonblicksbild
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12575. `component::motion_blinds::services::set_absolute_position::description`
- Engelska: Sets the absolute position of a cover.
- Befintlig svenska: Ställer in ett solskydds absoluta position.
- Granskad svenska: Ställer in ett solskydds absoluta position.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12576. `component::motion_blinds::services::set_absolute_position::fields::absolute_position::description`
- Engelska: Absolute position to move to.
- Befintlig svenska: Absolut position att flytta till.
- Granskad svenska: Absolut position som solskyddet ska flyttas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt vilket objekt som flyttas.

### 12577. `component::motion_blinds::services::set_absolute_position::fields::absolute_position::name`
- Engelska: Absolute position
- Befintlig svenska: Absolut position
- Granskad svenska: Absolut position
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12578. `component::motion_blinds::services::set_absolute_position::fields::tilt_position::description`
- Engelska: Tilt position to move to.
- Befintlig svenska: Lutningsläge att flytta till.
- Granskad svenska: Lutningsposition som solskyddet ska flyttas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att fältet anger solskyddets lutningsposition.

### 12579. `component::motion_blinds::services::set_absolute_position::fields::tilt_position::name`
- Engelska: Tilt position
- Befintlig svenska: Lutningsläge
- Granskad svenska: Lutningsposition
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lutningsposition beskriver ett värde bättre än lutningsläge.

### 12580. `component::motion_blinds::services::set_absolute_position::fields::width::description`
- Engelska: Specify the width that is covered, only for TDBU Combined entities.
- Befintlig svenska: Ange den bredd som ska täckas. Endast för TDBU kombinerade entiteter.
- Granskad svenska: Ange hur stor bredd som ska täckas. Gäller endast kombinerade TDBU-entiteter.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar meningsbyggnaden och placerar TDBU som bestämning till kombinerade entiteter.

### 12581. `component::motion_blinds::services::set_absolute_position::fields::width::name`
- Engelska: Width
- Befintlig svenska: Bredd
- Granskad svenska: Bredd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12582. `component::motion_blinds::services::set_absolute_position::name`
- Engelska: Set absolute position
- Befintlig svenska: Ställ in absolut position
- Granskad svenska: Ställ in absolut position
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12583. `component::motioneye::services::action::description`
- Engelska: Triggers a motionEye action.
- Befintlig svenska: Utlöser en motionEye-åtgärd.
- Granskad svenska: Utlöser en motionEye-åtgärd.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12584. `component::motioneye::services::action::fields::action::description`
- Engelska: Action to trigger.
- Befintlig svenska: Åtgärd att utlösa.
- Granskad svenska: Åtgärd att utlösa.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12585. `component::motioneye::services::action::fields::action::name`
- Engelska: Action
- Befintlig svenska: Åtgärd
- Granskad svenska: Åtgärd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12586. `component::motioneye::services::action::name`
- Engelska: Action
- Befintlig svenska: Åtgärd
- Granskad svenska: Åtgärd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12587. `component::motioneye::services::set_text_overlay::description`
- Engelska: Sets the text overlay for a camera.
- Befintlig svenska: Ställer in textöverlagring för en kamera.
- Granskad svenska: Ställer in textöverlägget för en kamera.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den naturliga svenska termen textöverlägg.

### 12588. `component::motioneye::services::set_text_overlay::fields::custom_left_text::description`
- Engelska: Custom text to display on the left.
- Befintlig svenska: Anpassad text att visa till vänster.
- Granskad svenska: Anpassad text att visa till vänster.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12589. `component::motioneye::services::set_text_overlay::fields::custom_left_text::name`
- Engelska: Left custom text
- Befintlig svenska: Anpassad vänstertext
- Granskad svenska: Anpassad text till vänster
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör etiketten naturlig och tydlig.

### 12590. `component::motioneye::services::set_text_overlay::fields::custom_right_text::description`
- Engelska: Custom text to display on the right.
- Befintlig svenska: Anpassad text att visa till höger.
- Granskad svenska: Anpassad text att visa till höger.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12591. `component::motioneye::services::set_text_overlay::fields::custom_right_text::name`
- Engelska: Right custom text
- Befintlig svenska: Anpassad högertext
- Granskad svenska: Anpassad text till höger
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör etiketten naturlig och tydlig.

### 12592. `component::motioneye::services::set_text_overlay::fields::left_text::description`
- Engelska: Text to display on the left.
- Befintlig svenska: Text som ska visas till vänster.
- Granskad svenska: Text som ska visas till vänster.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12593. `component::motioneye::services::set_text_overlay::fields::left_text::name`
- Engelska: Left text overlay
- Befintlig svenska: Vänster textöverlagring
- Granskad svenska: Vänster textöverlägg
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den svenska termen textöverlägg.

### 12594. `component::motioneye::services::set_text_overlay::fields::right_text::description`
- Engelska: Text to display on the right.
- Befintlig svenska: Text som ska visas till höger.
- Granskad svenska: Text som ska visas till höger.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12595. `component::motioneye::services::set_text_overlay::fields::right_text::name`
- Engelska: Right text overlay
- Befintlig svenska: Höger textöverlagring
- Granskad svenska: Höger textöverlägg
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den svenska termen textöverlägg.

### 12596. `component::motioneye::services::set_text_overlay::name`
- Engelska: Set text overlay
- Befintlig svenska: Ställ in textöverlagring
- Granskad svenska: Ställ in textöverlägg
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den svenska termen textöverlägg.

### 12597. `component::motioneye::services::snapshot::description`
- Engelska: Triggers a motionEye still snapshot.
- Befintlig svenska: Utlöser en motionEye-stillbild.
- Granskad svenska: Begär att motionEye sparar en stillbild.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återger vad koden gör: begär att stillbilden sparas.

### 12598. `component::motioneye::services::snapshot::name`
- Engelska: Snapshot
- Befintlig svenska: Ögonblicksbild
- Granskad svenska: Ta stillbild
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder en handlingsetikett som motsvarar tjänsten.

### 12599. `component::neato::services::custom_cleaning::description`
- Engelska: Starts a custom cleaning of your house.
- Befintlig svenska: Startar en anpassad städning av ditt hus.
- Granskad svenska: Startar en anpassad städning i ditt hem.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Väljer det naturliga svenska ordet hem.

### 12600. `component::neato::services::custom_cleaning::fields::category::description`
- Engelska: Whether to use a persistent map or not for cleaning (i.e. No go lines): 2 for no map, 4 for map. Default to using map if not set (and fallback to no map if no map is found).
- Befintlig svenska: Anger om en beständig karta ska användas för rengöring (t.ex. No-go-linjer): 2 för ingen karta, 4 för karta. Som standard används karta om inget anges; om ingen karta hittas används i stället ingen karta.
- Granskad svenska: Anger om en karta ska användas vid städningen: 2 för utan karta, 4 för med karta. Om inget anges används en karta om det finns, annars städar roboten utan karta.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar numeriska val och reservbeteendet när ingen karta finns.

### 12601. `component::neato::services::custom_cleaning::fields::category::name`
- Engelska: Use cleaning map
- Befintlig svenska: Använd städkarta
- Granskad svenska: Använd städkarta
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12602. `component::neato::services::custom_cleaning::fields::mode::description`
- Engelska: Sets the cleaning mode: 1 for eco and 2 for turbo. Defaults to turbo if not set.
- Befintlig svenska: Ställer in rengöringsläge: 1 för eco och 2 för turbo. Standardinställningen är turbo.
- Granskad svenska: Ställer in städläget: 1 för ekoläge och 2 för turboläge. Om inget värde anges används turboläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter eco/turbo till svenska lägesnamn och behåller kodvärdena.

### 12603. `component::neato::services::custom_cleaning::fields::mode::name`
- Engelska: Cleaning mode
- Befintlig svenska: Rengöringsläge
- Granskad svenska: Rengöringsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12604. `component::neato::services::custom_cleaning::fields::navigation::description`
- Engelska: Sets the navigation mode: 1 for normal, 2 for extra care, 3 for deep. Defaults to normal if not set.
- Befintlig svenska: Ställer in navigeringsläge: 1 för normal, 2 för extra omsorg, 3 för djup. Standardinställningen är normal.
- Granskad svenska: Ställer in navigeringsläget: 1 för normal rengöring, 2 för extra varsam rengöring och 3 för djuprengöring. Om inget värde anges används normalt läge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter deep som djuprengöring och förtydligar navigeringsvalen.

### 12605. `component::neato::services::custom_cleaning::fields::navigation::name`
- Engelska: Navigation mode
- Befintlig svenska: Navigeringsläge
- Granskad svenska: Navigeringsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12606. `component::neato::services::custom_cleaning::fields::zone::description`
- Engelska: Name of the zone to clean (only supported on the Botvac D7). Defaults to no zone i.e. complete house cleanup.
- Befintlig svenska: Namn på den zon som ska rengöras (stöds endast på Botvac D7). Standardvärdet är ingen zon, dvs. fullständig städning av huset.
- Granskad svenska: Namn på zonen som ska städas (stöds endast på Botvac D7). Om ingen zon anges städas hela bostaden.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör standardbeteendet naturligt och entydigt.

### 12607. `component::neato::services::custom_cleaning::fields::zone::name`
- Engelska: Zone
- Befintlig svenska: Zon
- Granskad svenska: Zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12608. `component::neato::services::custom_cleaning::name`
- Engelska: Custom cleaning
- Befintlig svenska: Anpassad städning
- Granskad svenska: Anpassad städning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12609. `component::ness_alarm::services::aux::description`
- Engelska: Changes the state of an aux output.
- Befintlig svenska: Ändrar tillståndet för en aux-utgång.
- Granskad svenska: Ändrar tillståndet för en hjälputgång.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter förkortningen aux till hjälputgång.

### 12610. `component::ness_alarm::services::aux::fields::output_id::description`
- Engelska: The aux output you wish to change.
- Befintlig svenska: Den aux-utgång som du vill växla.
- Granskad svenska: Hjälputgången du vill ändra.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma term för utgången som tjänsten.

### 12611. `component::ness_alarm::services::aux::fields::output_id::name`
- Engelska: Output ID
- Befintlig svenska: Utgångs-ID
- Granskad svenska: Utgångs-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12612. `component::ness_alarm::services::aux::fields::state::description`
- Engelska: The on/off state of the output. If P14xE 8E is enabled then turning on will pulse the output for the time specified in P14(x+4)E.
- Befintlig svenska: Utgångens på/av-läge. Om P14xE 8E är aktiverad kommer påslagning att pulsera utgången under den tid som anges i P14(x+4)E.
- Granskad svenska: Utgångens på/av-läge. Om P14xE 8E är aktiverad ger ett tillslag en puls på utgången under den tid som anges i P14(x+4)E.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör pulsbeteendet naturligt och behåller registerreferenserna.

### 12613. `component::ness_alarm::services::aux::fields::state::name`
- Engelska: State
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12614. `component::ness_alarm::services::aux::name`
- Engelska: Aux
- Befintlig svenska: Aux
- Granskad svenska: Hjälputgång
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter förkortningen aux till hjälputgång.

### 12615. `component::ness_alarm::services::panic::description`
- Engelska: Triggers a panic alarm.
- Befintlig svenska: Utlöser ett paniklarm.
- Granskad svenska: Utlöser ett paniklarm.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12616. `component::ness_alarm::services::panic::fields::code::description`
- Engelska: The user code to use to trigger the panic alarm.
- Befintlig svenska: Användarkoden som ska användas för att utlösa paniklarmet.
- Granskad svenska: Användarkoden som ska användas för att utlösa paniklarmet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12617. `component::ness_alarm::services::panic::fields::code::name`
- Engelska: Code
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12618. `component::ness_alarm::services::panic::name`
- Engelska: Panic
- Befintlig svenska: Utlös paniklarm
- Granskad svenska: Utlös paniklarm
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12619. `component::netatmo::services::register_webhook::description`
- Engelska: Registers the webhook to the Netatmo backend. Deprecated: the webhook is managed automatically and this action will be removed in 2027.2.0.
- Befintlig svenska: Registrerar webhooken hos Netatmos backend. Utfasad: webhooken hanteras automatiskt och den här åtgärden tas bort i version 2027.2.0.
- Granskad svenska: Registrerar webhooken hos Netatmos serverdel. Utfasad: webhooken hanteras automatiskt och åtgärden tas bort i version 2027.2.0.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter backend som serverdel och behåller utfasningsinformationen.

### 12620. `component::netatmo::services::register_webhook::name`
- Engelska: Register webhook
- Befintlig svenska: Registrera webhook
- Granskad svenska: Registrera webhook
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12621. `component::netatmo::services::set_camera_light::description`
- Engelska: Sets the light mode for a Netatmo Outdoor camera light.
- Befintlig svenska: Ställer in ljusläget för en Netatmo Outdoor-kameralampa.
- Granskad svenska: Ställer in ljusläget för Netatmos utomhuskamera.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter Outdoor-beskrivningen och klargör att ljuset tillhör utomhuskameran.

### 12622. `component::netatmo::services::set_camera_light::fields::camera_light_mode::description`
- Engelska: Outdoor camera light mode.
- Befintlig svenska: Ljusläge för utomhuskamera.
- Granskad svenska: Ljusläge för utomhuskamera.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12623. `component::netatmo::services::set_camera_light::fields::camera_light_mode::name`
- Engelska: Camera light mode
- Befintlig svenska: Kamerans ljusläge
- Granskad svenska: Kamerans ljusläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12624. `component::netatmo::services::set_camera_light::name`
- Engelska: Set camera light mode
- Befintlig svenska: Ställ in kamerans ljusläge
- Granskad svenska: Ställ in kamerans ljusläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12625. `component::netatmo::services::set_person_away::description`
- Engelska: Sets a person as away. If no person is set the home will be marked as empty. Person's name must match a name known by the Netatmo Indoor (Welcome) Camera.
- Befintlig svenska: Markerar en person som borta. Om ingen person anges markeras hemmet som tomt. Personens namn måste matcha ett namn som är känt av Netatmo Indoor (Welcome) Camera.
- Granskad svenska: Markerar en person som borta. Om ingen person anges markeras hemmet som tomt. Personens namn måste matcha ett namn som Netatmos inomhuskamera (Welcome) känner till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör kameraprodukten begriplig på svenska och behåller Welcome som modellnamn.

### 12626. `component::netatmo::services::set_person_away::fields::person::description`
- Engelska: Person's name.
- Befintlig svenska: Personens namn.
- Granskad svenska: Personens namn.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12627. `component::netatmo::services::set_person_away::fields::person::name`
- Engelska: Person
- Befintlig svenska: Person
- Granskad svenska: Person
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12628. `component::netatmo::services::set_person_away::name`
- Engelska: Set person away
- Befintlig svenska: Markera person som borta
- Granskad svenska: Markera personen som borta
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd artikel i etiketten.

### 12629. `component::netatmo::services::set_persons_home::description`
- Engelska: Sets a list of persons as at home. Person's name must match a name known by the Netatmo Indoor (Welcome) Camera.
- Befintlig svenska: Markerar en lista med personer som hemma. Personernas namn måste matcha namn som är kända av Netatmo Indoor (Welcome) Camera.
- Granskad svenska: Markerar personerna på listan som hemma. Namnen måste matcha personer som Netatmos inomhuskamera (Welcome) känner till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att personerna i listan markeras som hemma.

### 12630. `component::netatmo::services::set_persons_home::fields::persons::description`
- Engelska: List of names.
- Befintlig svenska: Lista med namn.
- Granskad svenska: Lista med namn.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12631. `component::netatmo::services::set_persons_home::fields::persons::name`
- Engelska: Persons
- Befintlig svenska: Personer
- Granskad svenska: Personer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12632. `component::netatmo::services::set_persons_home::name`
- Engelska: Set persons at home
- Befintlig svenska: Markera personer som hemma
- Granskad svenska: Markera personerna som hemma
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör liståtgärden tydlig och naturlig.

### 12633. `component::netatmo::services::set_schedule::description`
- Engelska: Sets the heating schedule for Netatmo climate device. The schedule name must match a schedule configured at Netatmo.
- Befintlig svenska: Ställer in uppvärmningsschemat för Netatmos klimatenhet. Schemats namn måste matcha ett schema som konfigurerats på Netatmo.
- Granskad svenska: Ställer in uppvärmningsschemat för Netatmos klimatenhet. Schemanamnet måste matcha ett schema som har konfigurerats i Netatmo.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör compounden schemanamn tydlig och idiomatisk.

### 12634. `component::netatmo::services::set_schedule::fields::schedule_name::description`
- Engelska: Schedule name.
- Befintlig svenska: Schemats namn.
- Granskad svenska: Schemats namn.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12635. `component::netatmo::services::set_schedule::fields::schedule_name::name`
- Engelska: Schedule
- Befintlig svenska: Schema
- Granskad svenska: Schema
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12636. `component::netatmo::services::set_schedule::name`
- Engelska: Set heating schedule
- Befintlig svenska: Ställ in uppvärmningsschema
- Granskad svenska: Ställ in uppvärmningsschema
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12637. `component::netatmo::services::unregister_webhook::description`
- Engelska: Unregisters the webhook from the Netatmo backend. Deprecated: the webhook is managed automatically and this action will be removed in 2027.2.0.
- Befintlig svenska: Avregistrerar webhooken från Netatmos backend. Utfasad: webhooken hanteras automatiskt och den här åtgärden tas bort i version 2027.2.0.
- Granskad svenska: Avregistrerar webhooken från Netatmos serverdel. Utfasad: webhooken hanteras automatiskt och åtgärden tas bort i version 2027.2.0.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter backend som serverdel och behåller utfasningsinformationen.

## Historiska nycklar utan aktuell källväg

- Position 12531: `component::modbus::services::restart::description` — `Restarts a Modbus hub (if running, stops then starts).` → `Startar om Modbus-hubben (om den körs stoppas den och startas sedan).`. Tidigare rapporterad; aktuell Core har ingen aktiv källsträng.
- Position 12532: `component::modbus::services::restart::fields::hub::description` — `Modbus hub name.` → `Namn på Modbus-hubben.`. Tidigare rapporterad; aktuell Core har ingen aktiv källsträng.
- Position 12533: `component::modbus::services::restart::fields::hub::name` — `Hub` → `Hubb`. Tidigare rapporterad; aktuell Core har ingen aktiv källsträng.
- Position 12534: `component::modbus::services::restart::name` — `Restart` → `Starta om`. Tidigare rapporterad; aktuell Core har ingen aktiv källsträng.

## TMX och fortsatt status

TMX: 52899 poster (91 nya och 29 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `d2fb690c36bbdd509577ed3266a03e90c43b125413d9632c74394befece8f825`.

Nästa position: **12638**. Core-granskningen fortsätter; omfattningen är inte färdig.
