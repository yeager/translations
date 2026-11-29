# Home Assistant Core, batch 103: position 12998–13117

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 101 direkta källmatchningar, fem referenser och 14 historiska nycklar utan aktiv källväg. Alla 14 inaktiva nycklar och tre aktiva poster var tidigare rapporterade; befintliga ändringar upprepades inte.

38 ändringar sparades i Lokalise och API-lästes tillbaka. 68 aktiva värden behölls. Alla fem aliasreferenser matchar efter livekontroll sina tre ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell markerade inga svenska målord efter att saknade HA-produktnamn och facktermer lagts till; Hunspell-sv-testsviten passerade 20 tester och ändringarna pushades i commit `45f8a26`. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 12998. `component::rainmachine::services::unrestrict_watering::name`
- Engelska: Unrestrict all watering
- Befintlig svenska: Ta bort restriktioner för bevattning
- Granskad svenska: Ta bort alla begränsningar för bevattning
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återger att tjänsten tar bort samtliga bevattningsbegränsningar.

### 12999. `component::remember_the_milk::services::complete_task::description`
- Engelska: Completes a task that was previously created.
- Befintlig svenska: Slutför en uppgift som har skapats tidigare.
- Granskad svenska: Slutför en uppgift som har skapats tidigare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13000. `component::remember_the_milk::services::complete_task::fields::id::description`
- Engelska: Identifier that was defined when creating the task.
- Befintlig svenska: ID som tilldelades uppgiften när den skapades.
- Granskad svenska: ID som tilldelades uppgiften när den skapades.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13001. `component::remember_the_milk::services::complete_task::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13002. `component::remember_the_milk::services::complete_task::name`
- Engelska: Complete task
- Befintlig svenska: Slutför uppgift
- Granskad svenska: Slutför uppgift
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13003. `component::remember_the_milk::services::create_task::description`
- Engelska: Creates a new task in your Remember The Milk account or updates an existing one. If you want to update a task later on, you have to set an "ID" when creating the task. Note: Updating a task does not support the smart syntax.
- Befintlig svenska: Skapar en ny uppgift i ditt Remember The Milk-konto, eller uppdaterar en befintlig. Om du vill uppdatera en uppgift senare måste du ange ett "ID" när du skapar uppgiften. Uppdatering av en uppgift har inte stöd för smart syntax.
- Granskad svenska: Skapar en ny uppgift i ditt konto hos Remember The Milk eller uppdaterar en befintlig. Om du vill uppdatera en uppgift senare måste du ange ett ”ID” när du skapar den. Obs! Det går inte att använda smart syntax när en uppgift uppdateras.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Undviker den svårbildade sammansättningen ”Remember The Milk-konto”, förbättrar meningsbyggnaden och följer källans ID-krav.

### 13004. `component::remember_the_milk::services::create_task::fields::id::description`
- Engelska: Identifier for the task you're creating, can be used to update or complete the task later on.
- Befintlig svenska: ID för den uppgift som skapas. Kan användas för att uppdatera eller slutföra uppgiften vid ett senare tillfälle.
- Granskad svenska: ID för den uppgift som skapas. Kan användas för att uppdatera eller slutföra uppgiften vid ett senare tillfälle.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13005. `component::remember_the_milk::services::create_task::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13006. `component::remember_the_milk::services::create_task::fields::name::description`
- Engelska: Name of the new task, you can use the smart syntax here.
- Befintlig svenska: Namn på den nya uppgiften. Du kan använda smart syntax här.
- Granskad svenska: Namn på den nya uppgiften. Här kan du använda den smarta syntaxen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör instruktionen idiomatisk på svenska; smart syntax är en funktion i Remember The Milk.

### 13007. `component::remember_the_milk::services::create_task::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13008. `component::remember_the_milk::services::create_task::name`
- Engelska: Create task
- Befintlig svenska: Skapa uppgift
- Granskad svenska: Skapa uppgift
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13009. `component::renault::services::ac_cancel::description`
- Engelska: Cancels A/C on vehicle.
- Befintlig svenska: Avbryter luftkonditioneringen i fordonet.
- Granskad svenska: Avbryter luftkonditioneringen i fordonet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13010. `component::renault::services::ac_cancel::fields::vehicle::description`
- Engelska: The vehicle to send the command to.
- Befintlig svenska: Fordonet som kommandot ska skickas till.
- Granskad svenska: Fordonet som kommandot ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13011. `component::renault::services::ac_cancel::fields::vehicle::name`
- Engelska: Vehicle
- Befintlig svenska: Fordon
- Granskad svenska: Fordon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13012. `component::renault::services::ac_cancel::name`
- Engelska: Cancel A/C
- Befintlig svenska: Stäng av luftkonditionering
- Granskad svenska: Stäng av luftkonditionering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13013. `component::renault::services::ac_start::description`
- Engelska: Starts A/C on vehicle.
- Befintlig svenska: Startar fordonets luftkonditionering.
- Granskad svenska: Startar fordonets luftkonditionering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13014. `component::renault::services::ac_start::fields::temperature::description`
- Engelska: Target A/C temperature in °C.
- Befintlig svenska: Måltemperatur i °C för luftkonditionering.
- Granskad svenska: Måltemperatur i °C för luftkonditionering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13015. `component::renault::services::ac_start::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13016. `component::renault::services::ac_start::fields::vehicle::description`
- Engelska: The vehicle to send the command to.
- Befintlig svenska: Fordonet som kommandot ska skickas till.
- Granskad svenska: Fordonet som kommandot ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13017. `component::renault::services::ac_start::fields::vehicle::name`
- Engelska: Vehicle
- Befintlig svenska: Fordon
- Granskad svenska: Fordon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13018. `component::renault::services::ac_start::fields::when::description`
- Engelska: Timestamp for the start of the A/C (optional - defaults to now).
- Befintlig svenska: Tidsstämpel för start av luftkonditioneringen (valfritt; standardvärdet är nuvarande tidpunkt).
- Granskad svenska: Tidsstämpel för när luftkonditioneringen ska starta (valfritt; standardvärdet är nu).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tidsreferensen och standardvärdet tydliga och naturliga.

### 13019. `component::renault::services::ac_start::fields::when::name`
- Engelska: When
- Befintlig svenska: När
- Granskad svenska: När
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13020. `component::renault::services::ac_start::name`
- Engelska: Start A/C
- Befintlig svenska: Starta luftkonditionering
- Granskad svenska: Starta luftkonditionering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13021. `component::renault::services::charge_set_schedules::description`
- Engelska: Updates charge schedule on vehicle.
- Befintlig svenska: Uppdaterar laddningsschemat på fordonet.
- Granskad svenska: Uppdaterar laddningsschemat på fordonet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13022. `component::renault::services::charge_set_schedules::fields::schedules::description`
- Engelska: Schedule details.
- Befintlig svenska: Detaljer om schemat.
- Granskad svenska: Detaljer om schemat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13023. `component::renault::services::charge_set_schedules::fields::schedules::name`
- Engelska: Schedules
- Befintlig svenska: Scheman
- Granskad svenska: Scheman
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13024. `component::renault::services::charge_set_schedules::fields::vehicle::description`
- Engelska: The vehicle to send the command to.
- Befintlig svenska: Fordonet som kommandot ska skickas till.
- Granskad svenska: Fordonet som kommandot ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13025. `component::renault::services::charge_set_schedules::fields::vehicle::name`
- Engelska: Vehicle
- Befintlig svenska: Fordon
- Granskad svenska: Fordon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13026. `component::renault::services::charge_set_schedules::name`
- Engelska: Update charge schedule
- Befintlig svenska: Uppdatera laddningsschemat
- Granskad svenska: Uppdatera laddningsschemat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13027. `component::rest::services::reload::description`
- Engelska: Reloads REST entities from the YAML-configuration.
- Befintlig svenska: Laddar om REST-entiteter från YAML-konfigurationen.
- Granskad svenska: Laddar om REST-entiteter från YAML-konfigurationen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13028. `component::rest::services::reload::name`
- Engelska: Reload
- Befintlig svenska: Ladda om
- Granskad svenska: Ladda om
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13029. `component::rflink::services::send_command::description`
- Engelska: Sends device command through RFLink.
- Befintlig svenska: Skickar enhetskommando via RFLink.
- Granskad svenska: Skickar enhetskommando via RFLink.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13030. `component::rflink::services::send_command::fields::command::description`
- Engelska: The command to be sent.
- Befintlig svenska: Kommandot som ska skickas.
- Granskad svenska: Kommandot som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13031. `component::rflink::services::send_command::fields::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13032. `component::rflink::services::send_command::fields::device_id::description`
- Engelska: RFLink device ID.
- Befintlig svenska: RFLink-enhets-ID.
- Granskad svenska: RFLink-enhets-ID.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13033. `component::rflink::services::send_command::fields::device_id::name`
- Engelska: Device ID
- Befintlig svenska: Enhets-ID
- Granskad svenska: Enhets-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13034. `component::rflink::services::send_command::name`
- Engelska: Send command
- Befintlig svenska: Skicka kommando
- Granskad svenska: Skicka kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13035. `component::rfxtrx::services::send::description`
- Engelska: Sends a raw event on radio.
- Befintlig svenska: Sänder en rå händelse över radio.
- Granskad svenska: Sänder en rå händelse över radio.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13036. `component::rfxtrx::services::send::fields::event::description`
- Engelska: A hexadecimal string to send.
- Befintlig svenska: En hexadecimal sträng som ska skickas.
- Granskad svenska: En hexadecimal sträng som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13037. `component::rfxtrx::services::send::fields::event::name`
- Engelska: Event
- Befintlig svenska: Händelse
- Granskad svenska: Händelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13038. `component::rfxtrx::services::send::name`
- Engelska: Send
- Befintlig svenska: Skicka
- Granskad svenska: Skicka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13039. `component::roku::services::search::description`
- Engelska: Emulates opening the search screen and entering the search keyword.
- Befintlig svenska: Simulerar att sökskärmen öppnas och att sökordet anges.
- Granskad svenska: Simulerar att sökskärmen öppnas och att sökordet anges.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13040. `component::roku::services::search::fields::keyword::description`
- Engelska: The keyword to search for.
- Befintlig svenska: Sökordet att söka efter.
- Granskad svenska: Sökordet som ska användas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Undviker den tautologiska formuleringen ”sökordet att söka efter”.

### 13041. `component::roku::services::search::fields::keyword::name`
- Engelska: Keyword
- Befintlig svenska: Nyckelord
- Granskad svenska: Nyckelord
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13042. `component::roku::services::search::name`
- Engelska: Search
- Befintlig svenska: Sök
- Granskad svenska: Sök
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13043. `component::roon::services::transfer::description`
- Engelska: Transfers playback from one player to another.
- Befintlig svenska: Överför uppspelning från en spelare till en annan.
- Granskad svenska: Överför uppspelningen från en spelare till en annan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd form för naturligare svenska.

### 13044. `component::roon::services::transfer::fields::transfer_id::description`
- Engelska: ID of the destination player.
- Befintlig svenska: ID för destinationsspelaren.
- Granskad svenska: ID för destinationsspelaren.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13045. `component::roon::services::transfer::fields::transfer_id::name`
- Engelska: Transfer ID
- Befintlig svenska: Överförings-ID
- Granskad svenska: Överförings-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13046. `component::roon::services::transfer::name`
- Engelska: Transfer
- Befintlig svenska: Överför
- Granskad svenska: Överför
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13047. `component::route53::services::update_records::description`
- Engelska: Triggers update of records.
- Befintlig svenska: Utlöser uppdatering av poster.
- Granskad svenska: Utlöser uppdatering av poster.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13048. `component::route53::services::update_records::name`
- Engelska: Update records
- Befintlig svenska: Uppdatera poster
- Granskad svenska: Uppdatera poster
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13063. `component::screenlogic::services::set_color_mode::description`
- Engelska: Sets the color mode for all color-capable lights attached to this ScreenLogic gateway.
- Befintlig svenska: Ställer in färgläget för alla färgkompatibla lampor som är anslutna till denna ScreenLogic-gateway.
- Granskad svenska: Ställer in färgläget för alla färgkompatibla lampor som är anslutna till ScreenLogic-gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kortar den onödigt demonstrativa ”denna” och gör produktreferensen naturlig.

### 13064. `component::screenlogic::services::set_color_mode::fields::color_mode::description`
- Engelska: The ScreenLogic color mode to set.
- Befintlig svenska: ScreenLogic-färgläge att ställa in.
- Granskad svenska: ScreenLogic-färgläget som ska ställas in.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att färgläget är ett värde som ska väljas.

### 13065. `component::screenlogic::services::set_color_mode::fields::color_mode::name`
- Engelska: Color mode
- Befintlig svenska: Färgläge
- Granskad svenska: Färgläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13066. `component::screenlogic::services::set_color_mode::name`
- Engelska: Set color mode
- Befintlig svenska: Ställ in färgläge
- Granskad svenska: Ställ in färgläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13067. `component::sensibo::services::assume_state::description`
- Engelska: Sets Sensibo device to external state.
- Befintlig svenska: Ställer in Sensibo-enheten på ett externt tillstånd.
- Granskad svenska: Ställer in Sensibo-enhetens tillstånd.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Källtexten beskriver att tjänsten anger enhetens tillstånd; ”externt tillstånd” blir missvisande på svenska.

### 13068. `component::sensibo::services::assume_state::fields::state::description`
- Engelska: State to set.
- Befintlig svenska: Tillstånd att ställa in.
- Granskad svenska: Tillståndet som ska anges.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare instruktion för fältet.

### 13069. `component::sensibo::services::assume_state::fields::state::name`
- Engelska: State
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13070. `component::sensibo::services::assume_state::name`
- Engelska: Assume state
- Befintlig svenska: Ställ in tillstånd
- Granskad svenska: Ange tillstånd
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare och tydligare imperativ för tjänstens funktion.

### 13071. `component::sensibo::services::enable_climate_react::description`
- Engelska: Enables and configures Climate React.
- Befintlig svenska: Aktiverar och konfigurerar Climate React.
- Granskad svenska: Aktiverar och konfigurerar Climate React.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13072. `component::sensibo::services::enable_climate_react::fields::high_temperature_state::description`
- Engelska: What should happen at high threshold. Requires full state.
- Befintlig svenska: Vad som ska hända vid högt tröskelvärde. Kräver fullt tillstånd.
- Granskad svenska: Vad som ska hända när det övre gränsvärdet överskrids. Kräver att hela tillståndet anges.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar hög temperaturgräns och vad ”full state” betyder i detta objektfält.

### 13073. `component::sensibo::services::enable_climate_react::fields::high_temperature_state::name`
- Engelska: State high threshold
- Befintlig svenska: Tillstånd vid hög tröskel
- Granskad svenska: Tillstånd vid övre temperaturgräns
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar vilken hög temperaturgräns som avses.

### 13074. `component::sensibo::services::enable_climate_react::fields::high_temperature_threshold::description`
- Engelska: When temp/humidity goes above.
- Befintlig svenska: När temperaturen/fuktigheten stiger över.
- Granskad svenska: När temperaturen eller luftfuktigheten överskrider gränsvärdet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk samordning och komplett objektreferens.

### 13075. `component::sensibo::services::enable_climate_react::fields::high_temperature_threshold::name`
- Engelska: Threshold high
- Befintlig svenska: Hög tröskel
- Granskad svenska: Övre gränsvärde
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kort och idiomatisk fältetikett.

### 13076. `component::sensibo::services::enable_climate_react::fields::low_temperature_state::description`
- Engelska: What should happen at low threshold. Requires full state.
- Befintlig svenska: Vad som ska hända vid lågt tröskelvärde. Kräver fullt tillstånd.
- Granskad svenska: Vad som ska hända när det undre gränsvärdet underskrids. Kräver att hela tillståndet anges.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Parallell och tydlig formulering för den lägre temperaturgränsen.

### 13077. `component::sensibo::services::enable_climate_react::fields::low_temperature_state::name`
- Engelska: State low threshold
- Befintlig svenska: Tillstånd vid låg tröskel
- Granskad svenska: Tillstånd vid undre temperaturgräns
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar vilken låg temperaturgräns som avses.

### 13078. `component::sensibo::services::enable_climate_react::fields::low_temperature_threshold::description`
- Engelska: When temp/humidity goes below.
- Befintlig svenska: När temperaturen/fuktigheten sjunker under.
- Granskad svenska: När temperaturen eller luftfuktigheten underskrider gränsvärdet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk samordning och komplett objektreferens.

### 13079. `component::sensibo::services::enable_climate_react::fields::low_temperature_threshold::name`
- Engelska: Threshold low
- Befintlig svenska: Låg tröskel
- Granskad svenska: Undre gränsvärde
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kort och idiomatisk fältetikett.

### 13080. `component::sensibo::services::enable_climate_react::fields::smart_type::description`
- Engelska: Choose between temperature/feels like/humidity.
- Befintlig svenska: Välj mellan temperatur, upplevd temperatur och luftfuktighet.
- Granskad svenska: Välj mellan temperatur, upplevd temperatur och luftfuktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13081. `component::sensibo::services::enable_climate_react::fields::smart_type::name`
- Engelska: Trigger type
- Befintlig svenska: Aktiveringstyp
- Granskad svenska: Typ av utlösare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tydligare och naturligare svensk fältetikett än ”aktiveringstyp”.

### 13082. `component::sensibo::services::enable_climate_react::name`
- Engelska: Enable Climate React
- Befintlig svenska: Aktivera Climate React
- Granskad svenska: Aktivera Climate React
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13083. `component::sensibo::services::enable_pure_boost::description`
- Engelska: Enables and configures Pure Boost settings.
- Befintlig svenska: Aktiverar och konfigurerar Pure Boost-inställningar.
- Granskad svenska: Aktiverar och konfigurerar Pure Boost-inställningar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13084. `component::sensibo::services::enable_pure_boost::fields::ac_integration::description`
- Engelska: Integrate with air conditioner.
- Befintlig svenska: Integrera med luftkonditionering.
- Granskad svenska: Integrera med luftkonditioneringen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör fältinstruktionen idiomatisk och bestämd.

### 13085. `component::sensibo::services::enable_pure_boost::fields::ac_integration::name`
- Engelska: AC integration
- Befintlig svenska: AC-integration
- Granskad svenska: Integration med luftkonditioneringen
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk benämning i stället för den onödiga förkortningen AC.

### 13086. `component::sensibo::services::enable_pure_boost::fields::geo_integration::description`
- Engelska: Integrate with presence.
- Befintlig svenska: Integrera med närvaro.
- Granskad svenska: Integrera med närvarodetektering.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att inställningen gäller geolokaliserad närvaro.

### 13087. `component::sensibo::services::enable_pure_boost::fields::geo_integration::name`
- Engelska: Geo integration
- Befintlig svenska: Geo-integration
- Granskad svenska: Integration med närvarodetektering
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk benämning av geo-/närvarointegrationen.

### 13088. `component::sensibo::services::enable_pure_boost::fields::indoor_integration::description`
- Engelska: Integrate with checking indoor air quality.
- Befintlig svenska: Integrera med kontroll av inomhusluftens kvalitet.
- Granskad svenska: Integrera mätning av inomhusluftens kvalitet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den onaturliga konstruktionen ”integrera med kontroll”.

### 13089. `component::sensibo::services::enable_pure_boost::fields::indoor_integration::name`
- Engelska: Indoor air quality
- Befintlig svenska: Luftkvalitet inomhus
- Granskad svenska: Inomhusluftens kvalitet
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare svensk ordledsföljd.

### 13090. `component::sensibo::services::enable_pure_boost::fields::outdoor_integration::description`
- Engelska: Integrate with checking outdoor air quality.
- Befintlig svenska: Integrera med kontroll av utomhusluftens kvalitet.
- Granskad svenska: Integrera mätning av utomhusluftens kvalitet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den onaturliga konstruktionen ”integrera med kontroll”.

### 13091. `component::sensibo::services::enable_pure_boost::fields::outdoor_integration::name`
- Engelska: Outdoor air quality
- Befintlig svenska: Luftkvalitet utomhus
- Granskad svenska: Utomhusluftens kvalitet
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare svensk ordledsföljd.

### 13092. `component::sensibo::services::enable_pure_boost::fields::sensitivity::description`
- Engelska: Set the sensitivity for Pure Boost.
- Befintlig svenska: Ställ in känsligheten för Pure Boost.
- Granskad svenska: Ställ in känsligheten för Pure Boost.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13093. `component::sensibo::services::enable_pure_boost::fields::sensitivity::name`
- Engelska: Sensitivity
- Befintlig svenska: Känslighet
- Granskad svenska: Känslighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13094. `component::sensibo::services::enable_pure_boost::name`
- Engelska: Enable Pure Boost
- Befintlig svenska: Aktivera Pure Boost
- Granskad svenska: Aktivera Pure Boost
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13095. `component::sensibo::services::enable_timer::description`
- Engelska: Enables the timer with custom time.
- Befintlig svenska: Aktiverar timern med anpassad tid.
- Granskad svenska: Aktiverar timern med anpassad tid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13096. `component::sensibo::services::enable_timer::fields::minutes::description`
- Engelska: Countdown for timer (for timer state on).
- Befintlig svenska: Nedräkning för timern (när timern är på).
- Granskad svenska: Nedräkning för timern (när timern är på).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13097. `component::sensibo::services::enable_timer::fields::minutes::name`
- Engelska: Minutes
- Befintlig svenska: Minuter
- Granskad svenska: Minuter
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13098. `component::sensibo::services::enable_timer::name`
- Engelska: Enable timer
- Befintlig svenska: Aktivera timer
- Granskad svenska: Aktivera timer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13099. `component::sensibo::services::full_state::description`
- Engelska: Sets full state for Sensibo device.
- Befintlig svenska: Ställer in fullständigt tillstånd för Sensibo-enheten.
- Granskad svenska: Ställer in hela tillståndet för Sensibo-enheten.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Hela tillståndet” är tydligare än den engelsknära ”fullständigt tillstånd”.

### 13100. `component::sensibo::services::full_state::fields::fan_mode::description`
- Engelska: Set fan mode.
- Befintlig svenska: Ställ in fläktläge.
- Granskad svenska: Ställ in fläktläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13101. `component::sensibo::services::full_state::fields::fan_mode::name`
- Engelska: Fan mode
- Befintlig svenska: Fläktläge
- Granskad svenska: Fläktläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13102. `component::sensibo::services::full_state::fields::horizontal_swing_mode::description`
- Engelska: Set horizontal swing mode.
- Befintlig svenska: Ställ in horisontellt svepläge.
- Granskad svenska: Ställ in det horisontella svängläget.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder etablerat HA-TM:s ”svängläge”; ”svepläge” är olämpligt här.

### 13103. `component::sensibo::services::full_state::fields::horizontal_swing_mode::name`
- Engelska: Horizontal swing mode
- Befintlig svenska: Horisontellt svepläge
- Granskad svenska: Horisontellt svängläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer Home Assistant-minnets etablerade översättning av swing mode.

### 13104. `component::sensibo::services::full_state::fields::light::description`
- Engelska: Set light on or off.
- Befintlig svenska: Tänd eller släck lampan.
- Granskad svenska: Tänd eller släck lampan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13105. `component::sensibo::services::full_state::fields::light::name`
- Engelska: Light
- Befintlig svenska: Lampa
- Granskad svenska: Lampa
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13106. `component::sensibo::services::full_state::fields::mode::description`
- Engelska: HVAC mode to set.
- Befintlig svenska: HVAC-läge att ställa in.
- Granskad svenska: HVAC-läge att ställa in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13107. `component::sensibo::services::full_state::fields::mode::name`
- Engelska: HVAC mode
- Befintlig svenska: HVAC-läge
- Granskad svenska: HVAC-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13108. `component::sensibo::services::full_state::fields::swing_mode::description`
- Engelska: Set swing mode.
- Befintlig svenska: Ställ in svepläge.
- Granskad svenska: Ställ in svängläget.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer Home Assistant-minnets etablerade term ”svängläge”.

### 13109. `component::sensibo::services::full_state::fields::swing_mode::name`
- Engelska: Swing mode
- Befintlig svenska: Svepläge
- Granskad svenska: Svängläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer Home Assistant-minnets etablerade term.

### 13110. `component::sensibo::services::full_state::fields::target_temperature::description`
- Engelska: Set target temperature.
- Befintlig svenska: Ställ in måltemperatur.
- Granskad svenska: Ställ in måltemperatur.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13111. `component::sensibo::services::full_state::fields::target_temperature::name`
- Engelska: Target temperature
- Befintlig svenska: Måltemperatur
- Granskad svenska: Måltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13112. `component::sensibo::services::full_state::name`
- Engelska: Set full state
- Befintlig svenska: Ställ in fullständigt tillstånd
- Granskad svenska: Ställ in hela tillståndet
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent med tjänstebeskrivningen.

### 13113. `component::shopping_list::services::add_item::description`
- Engelska: Adds an item to the shopping list.
- Befintlig svenska: Lägger till en artikel i inköpslistan.
- Granskad svenska: Lägger till en vara i inköpslistan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Vara” är naturligare än ”artikel” för inköpslistans poster.

### 13114. `component::shopping_list::services::add_item::fields::name::description`
- Engelska: The name of the item to add.
- Befintlig svenska: Namnet på den artikel som ska läggas till.
- Granskad svenska: Namnet på varan som ska läggas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent med den svenska termen ”vara” i inköpslista.

### 13115. `component::shopping_list::services::add_item::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13116. `component::shopping_list::services::add_item::name`
- Engelska: Add shopping list item
- Befintlig svenska: Lägg till objekt i inköpslistan
- Granskad svenska: Lägg till vara i inköpslistan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent fältnamn för shoppinglistans post.

### 13117. `component::shopping_list::services::clear_completed_items::description`
- Engelska: Removes completed items from the shopping list.
- Befintlig svenska: Rensar färdiga artiklar från inköpslistan.
- Granskad svenska: Tar bort avklarade varor från inköpslistan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Avklarade varor” beskriver statusen tydligare i en inköpslista.

## Historiska nycklar utan aktuell källväg

- Position 13049: `component::sabnzbd::services::pause::description` — `Pauses downloads.` → `Pausar nedladdningar.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13050: `component::sabnzbd::services::pause::fields::api_key::description` — `The SABnzbd API key to pause downloads.` → `SABnzbd API-nyckeln för att pausa nedladdningar.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13051: `component::sabnzbd::services::pause::fields::api_key::name` — `SABnzbd API key` → `SABnzbd API-nyckel`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13052: `component::sabnzbd::services::pause::name` — `Pause` → `Pausa`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13053: `component::sabnzbd::services::resume::description` — `Resumes downloads.` → `Återupptar nedladdningar.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13054: `component::sabnzbd::services::resume::fields::api_key::description` — `The SABnzbd API key to resume downloads.` → `SABnzbd API-nyckeln för att återuppta nedladdningar.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13055: `component::sabnzbd::services::resume::fields::api_key::name` — `SABnzbd API key` → `SABnzbd API-nyckel`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13056: `component::sabnzbd::services::resume::name` — `Resume` → `Återuppta`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13057: `component::sabnzbd::services::set_speed::description` — `Sets the download speed limit.` → `Ställer in gränsen för nedladdningshastighet.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13058: `component::sabnzbd::services::set_speed::fields::api_key::description` — `The SABnzbd API key to set speed limit.` → `SABnzbd API-nyckel för att ställa in hastighetsgräns.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13059: `component::sabnzbd::services::set_speed::fields::api_key::name` — `SABnzbd API key` → `SABnzbd API-nyckel`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13060: `component::sabnzbd::services::set_speed::fields::speed::description` — `Speed limit. If specified as a number with no units, will be interpreted as a percent. If units are provided (e.g., 500K) will be interpreted absolutely.` → `Hastighetsbegränsning. Om det anges som ett tal utan enheter tolkas det som procent. Om enheter anges (t.ex. 500K) tolkas det som ett absolut värde.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13061: `component::sabnzbd::services::set_speed::fields::speed::name` — `Speed` → `Hastighet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13062: `component::sabnzbd::services::set_speed::name` — `Set speed` → `Ställ in hastighet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Ingen av de fem aktiva referenserna behövde ändras.

## TMX och fortsatt status

TMX: 53248 poster (94 nya och 26 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `f1c15608ffdeda6c20e19e86235f35962aa3558fadde8c64496d36848fe653f0`.

Nästa position: **13118**. Core-granskningen fortsätter; omfattningen är inte färdig.
