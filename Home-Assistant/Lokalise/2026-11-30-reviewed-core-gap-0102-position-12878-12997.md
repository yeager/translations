# Home Assistant Core, batch 102: position 12878–12997

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 104 direkta källmatchningar, 10 referenser och sex äldre Rain Bird-regnfördröjningsnycklar utan aktiv källväg. De sex Rain Bird-nycklarna och två Python Script-rader hade tidigare fullnyckelrapporter. Alla tidigare rapporter kontrollerades så att befintliga arbeten inte upprepades.

23 ändringar sparades i Lokalise och API-lästes tillbaka. 91 aktiva värden behölls. Alla 10 aliasreferenser matchar efter livekontroll sina fyra ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell gav bara träff på den kvarhållna engelska menyvägen `Settings` och accepterar nu de saknade produkt-, väder- och hydrologitermerna. Hunspell-sv-testsviten passerade 20 tester och 323 delkontroller; ändringar pushades i commit `c015ca6`. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 12878. `component::ps4::services::send_command::fields::command::description`
- Engelska: Button to press.
- Befintlig svenska: Knapp att trycka på.
- Granskad svenska: Knapp att trycka på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12879. `component::ps4::services::send_command::fields::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12880. `component::ps4::services::send_command::fields::entity_id::description`
- Engelska: Name of entity to send command.
- Befintlig svenska: Namnet på entiteten som kommandot ska skickas till.
- Granskad svenska: Namnet på entiteten som kommandot ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12881. `component::ps4::services::send_command::fields::entity_id::name`
- Engelska: Entity
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12882. `component::ps4::services::send_command::name`
- Engelska: Send command
- Befintlig svenska: Skicka kommando
- Granskad svenska: Skicka kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12883. `component::python_script::services::reload::description`
- Engelska: Reloads all available Python scripts.
- Befintlig svenska: Laddar om alla tillgängliga Python-skript.
- Granskad svenska: Laddar om alla tillgängliga Python-skript.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12884. `component::python_script::services::reload::name`
- Engelska: Reload
- Befintlig svenska: Ladda om
- Granskad svenska: Ladda om
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12885. `component::qvr_pro::services::start_record::description`
- Engelska: Starts QVR Pro recording on specified channel.
- Befintlig svenska: Startar QVR Pro-inspelning på angiven kanal.
- Granskad svenska: Startar QVR Pro-inspelning på angiven kanal.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12886. `component::qvr_pro::services::start_record::fields::guid::description`
- Engelska: GUID of the channel to start recording.
- Befintlig svenska: GUID för den kanal där inspelningen ska startas.
- Granskad svenska: GUID för den kanal där inspelningen ska startas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12887. `component::qvr_pro::services::start_record::fields::guid::name`
- Engelska: GUID
- Befintlig svenska: GUID
- Granskad svenska: GUID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12888. `component::qvr_pro::services::start_record::name`
- Engelska: Start record
- Befintlig svenska: Starta inspelning
- Granskad svenska: Starta inspelning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12889. `component::qvr_pro::services::stop_record::description`
- Engelska: Stops QVR Pro recording on specified channel.
- Befintlig svenska: Stoppar QVR Pro-inspelning på angiven kanal.
- Granskad svenska: Stoppar QVR Pro-inspelning på angiven kanal.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12890. `component::qvr_pro::services::stop_record::fields::guid::description`
- Engelska: GUID of the channel to stop recording.
- Befintlig svenska: GUID för den kanal där inspelningen ska stoppas.
- Granskad svenska: GUID för den kanal där inspelningen ska stoppas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12891. `component::qvr_pro::services::stop_record::fields::guid::name`
- Engelska: GUID
- Befintlig svenska: GUID
- Granskad svenska: GUID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12892. `component::qvr_pro::services::stop_record::name`
- Engelska: Stop record
- Befintlig svenska: Stoppa inspelning
- Granskad svenska: Stoppa inspelning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12893. `component::rachio::services::pause_watering::description`
- Engelska: Pauses any currently running zones or schedules.
- Befintlig svenska: Pausar aktuella zoner eller scheman.
- Granskad svenska: Pausar alla zoner eller scheman som körs.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt att det är körande bevattningszoner eller scheman som pausas.

### 12894. `component::rachio::services::pause_watering::fields::devices::description`
- Engelska: Name of controllers to pause. Defaults to all controllers on the account if not provided.
- Befintlig svenska: Namn på styrenheter som ska pausas. Standardvärdet är alla styrenheter på kontot om inget anges.
- Granskad svenska: Namn på de styrenheter som ska pausas. Om inget anges pausas alla styrenheter på kontot.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar logiken: utan val pausas alla styrenheter på kontot.

### 12895. `component::rachio::services::pause_watering::fields::devices::name`
- Engelska: Devices
- Befintlig svenska: Enheter
- Granskad svenska: Enheter
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12896. `component::rachio::services::pause_watering::fields::duration::description`
- Engelska: The time to pause running schedules.
- Befintlig svenska: Hur länge körscheman ska pausas.
- Granskad svenska: Hur länge körscheman ska pausas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12897. `component::rachio::services::pause_watering::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12898. `component::rachio::services::pause_watering::name`
- Engelska: Pause watering
- Befintlig svenska: Pausa bevattning
- Granskad svenska: Pausa bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12899. `component::rachio::services::resume_watering::description`
- Engelska: Resumes any paused zone runs or schedules.
- Befintlig svenska: Återupptar pausade zonkörningar eller scheman.
- Granskad svenska: Återupptar bevattningen i pausade zoner och scheman.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att bevattningen återupptas i zoner och scheman.

### 12900. `component::rachio::services::resume_watering::fields::devices::description`
- Engelska: Name of controllers to resume. Defaults to all controllers on the account if not provided.
- Befintlig svenska: Namn på styrenheter som ska återupptas. Standardvärdet är alla styrenheter på kontot om inget anges.
- Granskad svenska: Namn på de styrenheter där bevattningen ska återupptas. Om inget anges gäller alla styrenheter på kontot.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Styrenheterna återupptas inte i sig; det är bevattningen som återupptas där.

### 12901. `component::rachio::services::resume_watering::fields::devices::name`
- Engelska: Devices
- Befintlig svenska: Enheter
- Granskad svenska: Enheter
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12902. `component::rachio::services::resume_watering::name`
- Engelska: Resume watering
- Befintlig svenska: Återuppta bevattning
- Granskad svenska: Återuppta bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12903. `component::rachio::services::set_zone_moisture_percent::description`
- Engelska: Sets the moisture percentage of a zone or list of zones.
- Befintlig svenska: Ställer in fuktprocenten för en zon eller en lista med zoner.
- Granskad svenska: Ställer in markfuktigheten i procent för en eller flera zoner.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rachios zonvärde avser beräknad markfuktighet; använder etablerad svensk term.

### 12904. `component::rachio::services::set_zone_moisture_percent::fields::percent::description`
- Engelska: Set the desired zone moisture percentage.
- Befintlig svenska: Ställ in önskad fuktprocent för zonen.
- Granskad svenska: Önskad markfuktighet i procent för zonen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Säger uttryckligen att det är zonens önskade markfuktighet i procent.

### 12905. `component::rachio::services::set_zone_moisture_percent::fields::percent::name`
- Engelska: Percent
- Befintlig svenska: Procent
- Granskad svenska: Procent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12906. `component::rachio::services::set_zone_moisture_percent::name`
- Engelska: Set zone moisture percent
- Befintlig svenska: Ställ in zonens fuktprocent
- Granskad svenska: Ställ in zonens fuktprocent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12907. `component::rachio::services::start_multiple_zone_schedule::description`
- Engelska: Creates a custom schedule of zones and runtimes. Note that all zones should be on the same controller to avoid issues.
- Befintlig svenska: Skapar ett anpassat schema med zoner och körtider. Observera att alla zoner bör vara på samma styrenhet för att undvika problem.
- Granskad svenska: Skapar ett anpassat schema med zoner och körtider. Se till att alla zoner är kopplade till samma styrenhet för att undvika problem.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att zonerna ska höra till samma styrenhet.

### 12908. `component::rachio::services::start_multiple_zone_schedule::fields::duration::description`
- Engelska: Number of minutes to run the zone(s). If only 1 duration is given, that time will be used for all zones. If given a list of durations, the durations will apply to the respective zones listed above.
- Befintlig svenska: Antal minuter som zonen/zonerna ska köras. Om endast en tidsangivelse anges, kommer den tiden att användas för alla zoner. Om en lista med tidsangivelser anges, kommer tiderna att gälla för respektive zon som anges ovan.
- Granskad svenska: Antal minuter som zonen eller zonerna ska köras. Om bara en tidslängd anges används den för alla zoner. Om en lista med tidslängder anges kopplas varje längd till motsvarande zon ovan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort snedstreck och förklarar hur en enskild tid respektive en tidslista kopplas till zonerna.

### 12909. `component::rachio::services::start_multiple_zone_schedule::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12910. `component::rachio::services::start_multiple_zone_schedule::name`
- Engelska: Start multiple zones
- Befintlig svenska: Starta flera zoner
- Granskad svenska: Starta flera zoner
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12911. `component::rachio::services::stop_watering::description`
- Engelska: Stops any currently running zones or schedules.
- Befintlig svenska: Stoppar aktuella zoner eller scheman.
- Granskad svenska: Stoppar alla zoner eller scheman som körs.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att det är zoner eller scheman som körs som stoppas.

### 12912. `component::rachio::services::stop_watering::fields::devices::description`
- Engelska: Name of controllers to stop. Defaults to all controllers on the account if not provided.
- Befintlig svenska: Namn på styrenheter som ska stoppas. Standardvärdet är alla styrenheter på kontot om inget anges.
- Granskad svenska: Namn på de styrenheter där bevattningen ska stoppas. Om inget anges gäller alla styrenheter på kontot.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att bevattningen stoppas på de angivna styrenheterna.

### 12913. `component::rachio::services::stop_watering::fields::devices::name`
- Engelska: Devices
- Befintlig svenska: Enheter
- Granskad svenska: Enheter
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12914. `component::rachio::services::stop_watering::name`
- Engelska: Stop watering
- Befintlig svenska: Stoppa bevattning
- Granskad svenska: Stoppa bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12921. `component::rainbird::services::start_irrigation::description`
- Engelska: Starts the irrigation.
- Befintlig svenska: Startar bevattningen.
- Granskad svenska: Startar bevattningen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12922. `component::rainbird::services::start_irrigation::fields::duration::description`
- Engelska: Duration for this sprinkler to be turned on.
- Befintlig svenska: Hur länge sprinklern ska vara påslagen.
- Granskad svenska: Hur länge sprinklern ska vara påslagen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12923. `component::rainbird::services::start_irrigation::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12924. `component::rainbird::services::start_irrigation::name`
- Engelska: Start irrigation
- Befintlig svenska: Starta bevattning
- Granskad svenska: Starta bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12925. `component::rainmachine::services::pause_watering::description`
- Engelska: Pauses all watering activities for a number of seconds.
- Befintlig svenska: Pausar alla bevattningsaktiviteter under ett antal sekunder.
- Granskad svenska: Pausar all bevattning i ett angivet antal sekunder.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tidsangivelsen naturlig och tydlig.

### 12926. `component::rainmachine::services::pause_watering::fields::device_id::description`
- Engelska: The controller whose watering activities should be paused.
- Befintlig svenska: Den styrenhet vars bevattningsaktiviteter kommer att pausas.
- Granskad svenska: Styrenheten vars bevattning ska pausas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort en missvisande framtidsform.

### 12927. `component::rainmachine::services::pause_watering::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12928. `component::rainmachine::services::pause_watering::fields::seconds::description`
- Engelska: The amount of time (in seconds) to pause watering.
- Befintlig svenska: Hur lång tid (i sekunder) som bevattningen ska pausas.
- Granskad svenska: Hur lång tid (i sekunder) som bevattningen ska pausas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12929. `component::rainmachine::services::pause_watering::fields::seconds::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12930. `component::rainmachine::services::pause_watering::name`
- Engelska: Pause all watering
- Befintlig svenska: Pausa all bevattning
- Granskad svenska: Pausa all bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12931. `component::rainmachine::services::push_flow_meter_data::description`
- Engelska: Sends flow meter data from Home Assistant to the RainMachine device.
- Befintlig svenska: Skickar flödesmätardata från Home Assistant till RainMachine-enheten.
- Granskad svenska: Skickar flödesmätardata från Home Assistant till RainMachine-enheten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12932. `component::rainmachine::services::push_flow_meter_data::fields::device_id::description`
- Engelska: The controller to send flow meter data to.
- Befintlig svenska: Den styrenhet som flödesmätardata ska skickas till.
- Granskad svenska: Den styrenhet som flödesmätardata ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12933. `component::rainmachine::services::push_flow_meter_data::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12934. `component::rainmachine::services::push_flow_meter_data::fields::unit_of_measurement::description`
- Engelska: The flow meter units to send.
- Befintlig svenska: Flödesmätarens enheter som ska skickas.
- Granskad svenska: Måttenheter för flödesmätaren som ska skickas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att fältet gäller måttenheterna.

### 12935. `component::rainmachine::services::push_flow_meter_data::fields::unit_of_measurement::name`
- Engelska: Unit of measurement
- Befintlig svenska: Måttenhet
- Granskad svenska: Måttenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12936. `component::rainmachine::services::push_flow_meter_data::fields::value::description`
- Engelska: The flow meter value to send.
- Befintlig svenska: Flödesmätarens värde som ska skickas.
- Granskad svenska: Värdet från flödesmätaren som ska skickas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt att värdet kommer från flödesmätaren.

### 12937. `component::rainmachine::services::push_flow_meter_data::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12938. `component::rainmachine::services::push_flow_meter_data::name`
- Engelska: Push flow meter data
- Befintlig svenska: Skicka flödesmätardata
- Granskad svenska: Skicka flödesmätardata
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12939. `component::rainmachine::services::push_weather_data::description`
- Engelska: Sends weather data from Home Assistant to the RainMachine device.
Local Weather Push service should be enabled from Settings > Weather > Developer tab for RainMachine to consider the values being sent. Units must be sent in metric; no conversions are performed by the integration.
See details of RainMachine API here: {api_url}
- Befintlig svenska: Skickar väderdata från Home Assistant till RainMachine-enheten.
Tjänsten Local Weather Push ska vara aktiverad via Settings > Weather > Developer för att RainMachine ska ta hänsyn till de värden som skickas. Enheter måste skickas i metriskt format; integrationen utför inga omvandlingar.
Information om RainMachine-API:et finns här: {api_url}
- Granskad svenska: Skickar väderdata från Home Assistant till RainMachine-enheten.
Tjänsten Local Weather Push ska vara aktiverad via Settings > Weather > Developer för att RainMachine ska ta hänsyn till de värden som skickas. Enheter måste skickas i metriskt format; integrationen utför inga omvandlingar.
Information om RainMachine-API:et finns här: {api_url}
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12940. `component::rainmachine::services::push_weather_data::fields::condition::description`
- Engelska: Current weather condition code (WNUM).
- Befintlig svenska: Kod för aktuellt väderförhållande (WNUM).
- Granskad svenska: Kod för aktuellt väderförhållande (WNUM).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12941. `component::rainmachine::services::push_weather_data::fields::condition::name`
- Engelska: Weather condition code
- Befintlig svenska: Kod för väderförhållande
- Granskad svenska: Kod för väderförhållande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12942. `component::rainmachine::services::push_weather_data::fields::device_id::description`
- Engelska: The controller for the weather data to be pushed.
- Befintlig svenska: Den styrenhet som väderdata ska skickas till.
- Granskad svenska: Den styrenhet som väderdata ska skickas till.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12943. `component::rainmachine::services::push_weather_data::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12944. `component::rainmachine::services::push_weather_data::fields::dewpoint::description`
- Engelska: Current dew point (°C).
- Befintlig svenska: Aktuell daggpunkt (°C).
- Granskad svenska: Aktuell daggpunkt (°C).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12945. `component::rainmachine::services::push_weather_data::fields::dewpoint::name`
- Engelska: Dew point
- Befintlig svenska: Daggpunkt
- Granskad svenska: Daggpunkt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12946. `component::rainmachine::services::push_weather_data::fields::et::description`
- Engelska: Evapotranspiration (mm).
- Befintlig svenska: Evapotranspiration (mm).
- Granskad svenska: Evapotranspiration (mm).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12947. `component::rainmachine::services::push_weather_data::fields::et::name`
- Engelska: Evapotranspiration
- Befintlig svenska: Evapotranspiration
- Granskad svenska: Evapotranspiration
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12948. `component::rainmachine::services::push_weather_data::fields::maxrh::description`
- Engelska: Maximum relative humidity in current period (%RH).
- Befintlig svenska: Högsta relativa luftfuktighet under aktuell period (%RH).
- Granskad svenska: Högsta relativa luftfuktighet under aktuell period (%RH).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12949. `component::rainmachine::services::push_weather_data::fields::maxrh::name`
- Engelska: Max relative humidity
- Befintlig svenska: Högsta relativa luftfuktighet
- Granskad svenska: Högsta relativa luftfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12950. `component::rainmachine::services::push_weather_data::fields::maxtemp::description`
- Engelska: Maximum temperature in current period (°C).
- Befintlig svenska: Högsta temperatur under aktuell period (°C).
- Granskad svenska: Högsta temperatur under aktuell period (°C).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12951. `component::rainmachine::services::push_weather_data::fields::maxtemp::name`
- Engelska: Max temperature
- Befintlig svenska: Högsta temperatur
- Granskad svenska: Högsta temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12952. `component::rainmachine::services::push_weather_data::fields::minrh::description`
- Engelska: Minimum relative humidity in current period (%RH).
- Befintlig svenska: Minsta relativa luftfuktighet under aktuell period (%RH).
- Granskad svenska: Minsta relativa luftfuktighet under aktuell period (%RH).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12953. `component::rainmachine::services::push_weather_data::fields::minrh::name`
- Engelska: Min relative humidity
- Befintlig svenska: Minsta relativa luftfuktighet
- Granskad svenska: Minsta relativa luftfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12954. `component::rainmachine::services::push_weather_data::fields::mintemp::description`
- Engelska: Minimum temperature in current period (°C).
- Befintlig svenska: Minsta temperatur (°C).
- Granskad svenska: Lägsta temperaturen under den aktuella perioden (°C).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återställer den saknade uppgiften om aktuell period.

### 12955. `component::rainmachine::services::push_weather_data::fields::mintemp::name`
- Engelska: Min temperature
- Befintlig svenska: Minsta temperatur
- Granskad svenska: Minsta temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12956. `component::rainmachine::services::push_weather_data::fields::pressure::description`
- Engelska: Current barometric pressure (kPa).
- Befintlig svenska: Nuvarande Lufttryck (kPa).
- Granskad svenska: Aktuellt lufttryck (kPa).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar felaktig versalisering och använder idiomatisk svensk term.

### 12957. `component::rainmachine::services::push_weather_data::fields::pressure::name`
- Engelska: Barometric pressure
- Befintlig svenska: Lufttryck
- Granskad svenska: Lufttryck
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12958. `component::rainmachine::services::push_weather_data::fields::qpf::description`
- Engelska: Quantitative Precipitation Forecast (mm), or QPF. Note: QPF values shouldn't be send as cumulative values but the measured/forecasted values for each hour or day. The RainMachine Mixer will sum all QPF values in the current day to have the day total QPF.
- Befintlig svenska: Kvantitativ nederbördsprognos (mm), eller QPF. Observera: QPF-värden ska inte skickas som kumulativa värden utan som uppmätta/prognostiserade värden för varje timme eller dag. RainMachine Mixer summerar alla QPF-värden under den aktuella dagen för att få dagens totala QPF.
- Granskad svenska: Kvantitativ nederbördsprognos (mm), eller QPF. Observera: QPF-värden ska inte skickas kumulativt, utan som uppmätta eller prognostiserade värden för varje timme eller dag. RainMachine Mixer summerar alla QPF-värden för den aktuella dagen till dagens totalsumma.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förbättrar meningsbyggnaden och gör tydlig skillnad mellan kumulativa och periodvisa värden.

### 12959. `component::rainmachine::services::push_weather_data::fields::qpf::name`
- Engelska: Quantitative Precipitation Forecast
- Befintlig svenska: Kvantitativ nederbördsprognos
- Granskad svenska: Kvantitativ nederbördsprognos
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12960. `component::rainmachine::services::push_weather_data::fields::rain::description`
- Engelska: Measured rainfail (mm). Note: RAIN values shouldn't be send as cumulative values but the measured/forecasted values for each hour or day. The RainMachine Mixer will sum all RAIN values in the current day to have the day total RAIN.
- Befintlig svenska: Uppmätt regnmängd (mm). Observera: RAIN-värden ska inte skickas som kumulativa värden utan som uppmätta/prognostiserade värden för varje timme eller dag. RainMachine Mixer kommer att summera alla RAIN-värden under den aktuella dagen för att få dagens totala RAIN.
- Granskad svenska: Uppmätt regnmängd (mm). Observera: RAIN-värden ska inte skickas kumulativt, utan som uppmätta eller prognostiserade värden för varje timme eller dag. RainMachine Mixer summerar alla RAIN-värden för den aktuella dagen till dagens totalsumma.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förbättrar meningsbyggnaden och gör tydlig skillnad mellan kumulativa och periodvisa värden.

### 12961. `component::rainmachine::services::push_weather_data::fields::rain::name`
- Engelska: Measured rainfall
- Befintlig svenska: Uppmätt nederbörd
- Granskad svenska: Uppmätt nederbörd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12962. `component::rainmachine::services::push_weather_data::fields::solarrad::description`
- Engelska: Daily solar radiation (MJ/m²/d).
- Befintlig svenska: Daglig solinstrålning (MJ/m²/d).
- Granskad svenska: Daglig solinstrålning (MJ/m²/d).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12963. `component::rainmachine::services::push_weather_data::fields::solarrad::name`
- Engelska: Solar radiation
- Befintlig svenska: Solstrålning
- Granskad svenska: Solstrålning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12964. `component::rainmachine::services::push_weather_data::fields::temperature::description`
- Engelska: Current temperature (°C).
- Befintlig svenska: Aktuell temperatur (°C).
- Granskad svenska: Aktuell temperatur (°C).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12965. `component::rainmachine::services::push_weather_data::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12966. `component::rainmachine::services::push_weather_data::fields::timestamp::description`
- Engelska: UNIX timestamp for the weather data. If omitted, the RainMachine device's local time at the time of the call is used.
- Befintlig svenska: UNIX-tidsstämpel för väderdata. Om den utelämnas används RainMachine-enhetens lokala tid vid tidpunkten för anropet.
- Granskad svenska: UNIX-tidsstämpel för väderdata. Om den utelämnas används RainMachine-enhetens lokala tid vid tidpunkten för anropet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12967. `component::rainmachine::services::push_weather_data::fields::timestamp::name`
- Engelska: Timestamp
- Befintlig svenska: Tidsstämpel
- Granskad svenska: Tidsstämpel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12968. `component::rainmachine::services::push_weather_data::fields::wind::description`
- Engelska: Current wind speed (m/s).
- Befintlig svenska: Aktuell vindhastighet (m/s).
- Granskad svenska: Aktuell vindhastighet (m/s).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12969. `component::rainmachine::services::push_weather_data::fields::wind::name`
- Engelska: Wind speed
- Befintlig svenska: Vindhastighet
- Granskad svenska: Vindhastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12970. `component::rainmachine::services::push_weather_data::name`
- Engelska: Push weather data
- Befintlig svenska: Skicka väderdata
- Granskad svenska: Skicka väderdata
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12971. `component::rainmachine::services::restrict_watering::description`
- Engelska: Restricts all watering activities from starting for a time period.
- Befintlig svenska: Hindrar alla bevattningsaktiviteter från att starta under en viss tidsperiod.
- Granskad svenska: Begränsar bevattningen så att inga aktiviteter startar under en viss tidsperiod.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör det tydligt att inga bevattningsaktiviteter får starta under perioden.

### 12972. `component::rainmachine::services::restrict_watering::fields::device_id::description`
- Engelska: The controller whose watering activities should be restricted.
- Befintlig svenska: Den styrenhet vars bevattningsaktiviteter kommer att begränsas.
- Granskad svenska: Styrenheten vars bevattning ska begränsas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar framtidsform och kortar meningen.

### 12973. `component::rainmachine::services::restrict_watering::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12974. `component::rainmachine::services::restrict_watering::fields::duration::description`
- Engelska: The time period to restrict watering activities from starting.
- Befintlig svenska: Hur länge bevattningsaktiviteter hindras från att starta.
- Granskad svenska: Hur länge bevattningsaktiviteter hindras från att starta.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12975. `component::rainmachine::services::restrict_watering::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12976. `component::rainmachine::services::restrict_watering::name`
- Engelska: Restrict all watering
- Befintlig svenska: Hindra all bevattning
- Granskad svenska: Begränsa all bevattning
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder ett naturligt svenskt verb för restriktionen.

### 12977. `component::rainmachine::services::start_program::description`
- Engelska: Starts a program.
- Befintlig svenska: Startar ett program.
- Granskad svenska: Startar ett program.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12978. `component::rainmachine::services::start_program::name`
- Engelska: Start program
- Befintlig svenska: Starta program
- Granskad svenska: Starta program
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12979. `component::rainmachine::services::start_zone::description`
- Engelska: Starts a zone.
- Befintlig svenska: Startar en zon.
- Granskad svenska: Startar en zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12980. `component::rainmachine::services::start_zone::fields::zone_run_time::description`
- Engelska: The amount of time (in seconds) to run the zone.
- Befintlig svenska: Den tid (i sekunder) som zonen ska köras.
- Granskad svenska: Den tid (i sekunder) som zonen ska köras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12981. `component::rainmachine::services::start_zone::fields::zone_run_time::name`
- Engelska: Run time
- Befintlig svenska: Körtid
- Granskad svenska: Körtid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12982. `component::rainmachine::services::start_zone::name`
- Engelska: Start zone
- Befintlig svenska: Starta zon
- Granskad svenska: Starta zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12983. `component::rainmachine::services::stop_all::description`
- Engelska: Stops all watering activities.
- Befintlig svenska: Stoppar alla bevattningsaktiviteter.
- Granskad svenska: Stoppar alla bevattningsaktiviteter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12984. `component::rainmachine::services::stop_all::fields::device_id::description`
- Engelska: The controller whose watering activities should be stopped.
- Befintlig svenska: Den styrenhet vars bevattningsaktiviteter kommer att stoppas.
- Granskad svenska: Styrenheten vars bevattning ska stoppas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort framtidsform och förenklar formuleringen.

### 12985. `component::rainmachine::services::stop_all::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12986. `component::rainmachine::services::stop_all::name`
- Engelska: Stop all watering
- Befintlig svenska: Stoppa all bevattning
- Granskad svenska: Stoppa all bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12987. `component::rainmachine::services::stop_program::description`
- Engelska: Stops a program.
- Befintlig svenska: Stoppar ett program.
- Granskad svenska: Stoppar ett program.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12988. `component::rainmachine::services::stop_program::name`
- Engelska: Stop program
- Befintlig svenska: Stoppa program
- Granskad svenska: Stoppa program
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12989. `component::rainmachine::services::stop_zone::description`
- Engelska: Stops a zone.
- Befintlig svenska: Stoppar en zon.
- Granskad svenska: Stoppar en zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12990. `component::rainmachine::services::stop_zone::name`
- Engelska: Stop zone
- Befintlig svenska: Stoppa zon
- Granskad svenska: Stoppa zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12991. `component::rainmachine::services::unpause_watering::description`
- Engelska: Resumes all paused watering activities.
- Befintlig svenska: Återupptar alla pausade bevattningsaktiviteter.
- Granskad svenska: Återupptar alla pausade bevattningsaktiviteter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12992. `component::rainmachine::services::unpause_watering::fields::device_id::description`
- Engelska: The controller whose watering activities should be unpaused.
- Befintlig svenska: Den styrenhet vars bevattningsaktiviteter kommer att återupptas.
- Granskad svenska: Styrenheten där den pausade bevattningen ska återupptas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt var den pausade bevattningen återupptas.

### 12993. `component::rainmachine::services::unpause_watering::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12994. `component::rainmachine::services::unpause_watering::name`
- Engelska: Unpause all watering
- Befintlig svenska: Återuppta all bevattning
- Granskad svenska: Återuppta all bevattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12995. `component::rainmachine::services::unrestrict_watering::description`
- Engelska: Removes all watering restrictions.
- Befintlig svenska: Tar bort alla bevattningsrestriktioner.
- Granskad svenska: Tar bort alla bevattningsrestriktioner.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12996. `component::rainmachine::services::unrestrict_watering::fields::device_id::description`
- Engelska: The controller whose watering activities should be unrestricted.
- Befintlig svenska: Styrenheten där bevattningsbegränsningarna ska tas bort.
- Granskad svenska: Styrenheten där bevattningsbegränsningarna ska tas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12997. `component::rainmachine::services::unrestrict_watering::fields::device_id::name`
- Engelska: Controller
- Befintlig svenska: Styrenhet
- Granskad svenska: Styrenhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

## Historiska nycklar utan aktuell källväg

- Position 12915: `component::rainbird::services::set_rain_delay::description` — `Sets how long automatic irrigation is turned off.` → `Anger hur länge automatisk bevattning ska vara avstängd.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12916: `component::rainbird::services::set_rain_delay::fields::config_entry_id::description` — `The configuration entry of the controller to adjust the setting.` → `Konfigurationsposten för styrenheten som inställningen ska justeras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12917: `component::rainbird::services::set_rain_delay::fields::config_entry_id::name` — `Rain Bird controller` → `Rain Bird-styrenhet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12918: `component::rainbird::services::set_rain_delay::fields::duration::description` — `Duration for this system to be turned off.` → `Hur länge systemet ska vara avstängt.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12919: `component::rainbird::services::set_rain_delay::fields::duration::name` — `Duration` → `Varaktighet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12920: `component::rainbird::services::set_rain_delay::name` — `Set rain delay` → `Ställ in regnfördröjning`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

`Settings > Weather > Developer` behölls som RainMachine-appens engelska menyväg. Kontrollera etiketten mot enheten eller aktuell RainMachine-app innan den översätts.

Rachios procentvärde avser zonens markfuktighet enligt produktens dokumentation/användarvägledning. Svensk hydrologisk terminologi bekräftar `evapotranspiration` som etablerad term: [SMHI, Vattenbalans och vattnets kretslopp](https://www.smhi.se/kunskapsbanken/hydrologi/vattenbalans-och-vattnets-kretslopp).

## TMX och fortsatt status

TMX: 53154 poster (98 nya och 22 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `39327afad72aed96330b43e449a69bd84c01915531a996882f562ad88f1b6a37`.

Nästa position: **12998**. Core-granskningen fortsätter; omfattningen är inte färdig.
