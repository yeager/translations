# Home Assistant Core – batch 192 (Lokalise-positioner 23 558–23 677)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 92 poster har direkt källmatchning, 26 är referenser och 2 saknar källväg i aktuell Core-revision. Samtliga 26 referenskanter matchar ägarposternas engelska och svenska. Båda posterna utan aktuell källväg finns dokumenterade sedan tidigare. Fem rader hade äldre rapportspår och kontrollerades igen.

35 ändringar sparades via Lokalise API och lästes tillbaka. 57 direktmatchade svenska värden verifierades och lämnades oförändrade. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0.

Reviewed-flaggan lämnades orörd eftersom kontot saknar granskningsbehörighet (`review: 0`), vilket användaren bekräftade. Ingen begäran om flaggändring gjordes. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::incomfort::entity::water_heater::boiler::state::shortcut_outside_sensor_temperature_e27`

- Engelska: Shortcut outside temperature sensor
- Före: Kortslutning utomhustemperatursensor
- Efter: Kortslutning i utomhustemperaturgivaren
- Motivering: Gör felstatusen begriplig: kortslutning avser utomhustemperaturgivaren.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::tapwater`

- Engelska: Tap water
- Före: Kranvatten
- Efter: Tappvatten
- Motivering: Använder etablerad term för varmvatten som tappas ur en kran.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::water_heater::boiler::state::tapwater_int`

- Engelska: Tap water internal
- Före: Kranvatten internt
- Efter: Internt tappvatten
- Motivering: Gör statusen idiomatisk och behåller skillnaden mellan intern och extern tappvattenfunktion.
- Status: sparad och återläst via Lokalise API.

### `component::qbittorrent::exceptions::cannot_connect::message`

- Engelska: Can't connect to qBittorrent, please check your configuration.
- Före: Kan inte ansluta till qBittorrent, kontrollera din konfiguration.
- Efter: Det går inte att ansluta till qBittorrent. Kontrollera konfigurationen.
- Motivering: Delar upp två huvudsatser och använder idiomatisk svensk meningsbyggnad.
- Status: sparad och återläst via Lokalise API.

### `component::lamarzocco::issues::unsupported_gateway_firmware::description`

- Engelska: Gateway firmware {gateway_version} of "{name}" is no longer supported by this integration, please update.
- Före: Gatewayens firmware {gateway_version} för ”{name}” stöds inte längre av denna integration. Uppdatera den.
- Efter: Gatewayens inbyggda programvara {gateway_version} för ”{name}” stöds inte längre av integrationen. Uppdatera programvaran.
- Motivering: Följer termminnets rekommenderade ”inbyggd programvara”, rättar meningsbyggnaden och gör uppmaningens syftning tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::lamarzocco::issues::unsupported_gateway_firmware::title`

- Engelska: Unsupported gateway firmware
- Före: Firmware för gateway som inte stöds
- Efter: Gatewayens inbyggda programvara stöds inte
- Motivering: Ersätter den engelskpåverkade frasen ”Firmware för gateway” med en tydlig svensk mening.
- Status: sparad och återläst via Lokalise API.

### `component::osoenergy::entity::sensor::temperature_low::name`

- Engelska: Temperature bottom
- Före: Temperatur botten
- Efter: Temperatur längst ner
- Motivering: Gör sensorns position i varmvattenberedaren tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::osoenergy::entity::sensor::temperature_mid::name`

- Engelska: Temperature middle
- Före: Temperatur mitten
- Efter: Temperatur i mitten
- Motivering: Gör sensorns position i varmvattenberedaren tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::osoenergy::entity::sensor::temperature_one::name`

- Engelska: Temperature one
- Före: Temperatur ett
- Efter: Temperatur 1
- Motivering: Återger sensorbeteckningen One som ett numrerat sensorvärde.
- Status: sparad och återläst via Lokalise API.

### `component::osoenergy::entity::sensor::temperature_top::name`

- Engelska: Temperature top
- Före: Temperatur topp
- Efter: Temperatur längst upp
- Motivering: Gör sensorns position i varmvattenberedaren tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::enigma2::options::step::init::data::deep_standby`

- Engelska: Turn off to Deep Standby
- Före: Stäng av till Deep Standby
- Efter: Stäng av till djupviloläge
- Motivering: Översätter receiverläget i stället för att lämna det engelska lägesnamnet.
- Status: sparad och återläst via Lokalise API.

### `component::enigma2::options::step::init::data::source_bouquet`

- Engelska: Bouquet to use as media source
- Före: Bouquet att använda som mediakälla
- Efter: Kanallista som ska användas som mediekälla
- Motivering: Förklarar att bouquet är en lista/gruppering av tv-kanaler.
- Status: sparad och återläst via Lokalise API.

### `component::enigma2::options::step::init::data_description::deep_standby`

- Engelska: Turn off the device to Deep Standby (shutdown) instead of standby mode.
- Före: Stäng av enheten till Deep Standby (avstängning) i stället för standby-läge.
- Efter: Stäng av enheten helt (djupviloläge) i stället för att försätta den i viloläge.
- Motivering: Översätter Enigma2:s Deep Standby-läge och skiljer det från vanligt viloläge.
- Status: sparad och återläst via Lokalise API.

### `component::tibber::services::get_prices::fields::end::description`

- Engelska: Specifies the date and time until which to retrieve prices. Defaults to the last hour of today if omitted.
- Före: Anger det datum och den tid fram till vilket priser ska hämtas. Standardvärdet är den sista timmen i dag om det utelämnas.
- Efter: Anger slutdatum och sluttid för hämtningen. Om värdet utelämnas hämtas priser till och med dagens sista timme.
- Motivering: Rättar grammatiken och gör tidsintervallets slut tydligt.
- Status: sparad och återläst via Lokalise API.

### `component::tibber::services::get_prices::fields::start::description`

- Engelska: Specifies the date and time from which to retrieve prices. Defaults to today if omitted.
- Före: Anger det datum och den tid som priserna ska hämtas från. Standardvärdet är i dag om det utelämnas.
- Efter: Anger startdatum och starttid för hämtningen. Om värdet utelämnas hämtas priser från dagens början.
- Motivering: Rättar ordföljden och återger standardvärdet enligt källkoden.
- Status: sparad och återläst via Lokalise API.

### `component::azure_data_explorer::config::step::user::data_description::cluster_ingest_uri`

- Engelska: Ingestion URI of the cluster
- Före: Inmatnings-URI för klustret
- Efter: URI för klusterinmatning
- Motivering: Använder samma granskade klusterinmatningsterminologi som fältets etikett.
- Status: sparad och återläst via Lokalise API.

### `component::azure_data_explorer::config::step::user::data_description::use_queued_ingestion`

- Engelska: Must be enabled when using ADX free cluster
- Före: Måste vara aktiverat när ADX Free Cluster används
- Efter: Måste vara aktiverat när ett kostnadsfritt ADX-kluster används.
- Motivering: Översätter free cluster idiomatiskt och undviker att behandla det som ett namn på engelska.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::number::exercise_trigger_time::name`

- Engelska: Exercise start time
- Före: Träningens starttid
- Efter: Starttid för ventiltest
- Motivering: Exercise avser här termostatens återkommande rörelsetest av ventilen, inte fysisk träning.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::select::adaptation_run_command::name`

- Engelska: Adaptation run command
- Före: Anpassning kör kommando
- Efter: Kommando för ventilkalibrering
- Motivering: Danfoss beskriver adaptation run som en ventilcykel där termostaten hittar ventilens karakteristik; ”anpassningskörning” är otydligt.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::select::exercise_day_of_week::name`

- Engelska: Exercise day of the week
- Före: Träningsdag i veckan
- Efter: Veckodag för ventiltest
- Motivering: Exercise avser här termostatens återkommande rörelsetest av ventilen.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::adaptation_run_status::name`

- Engelska: Adaptation run status
- Före: Status för anpassningskörning
- Efter: Status för ventilkalibrering
- Motivering: Förtydligar att statusen gäller termostatens ventilkalibrering.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::adaptation_run_status::state_attributes::run_successful::name`

- Engelska: Run successful
- Före: Körningen lyckades
- Efter: Ventilkalibreringen lyckades
- Motivering: Gör det tydligt vilken körning som lyckades.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::adaptation_run_status::state_attributes::valve_characteristic_lost::name`

- Engelska: Valve characteristic lost
- Före: Ventilkarakteristik förlorad
- Efter: Ventilens karakteristik saknas
- Motivering: Återger att termostaten inte längre har identifierat eller lagrat ventilens karakteristik.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::motor_stepcount::name`

- Engelska: Motor stepcount
- Före: Motor stegräkning
- Efter: Antal motorsteg
- Motivering: Gör sensorvärdet idiomatiskt och tydligt.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::open_window_detected::name`

- Engelska: Open window detected
- Före: Öppet fönster upptäckt
- Efter: Öppet fönster har upptäckts
- Motivering: Gör etiketten idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::name`

- Engelska: Software error
- Före: Mjukvarufel
- Efter: Programvarufel
- Motivering: Följer svensk terminologi och ersätter den engelskpåverkade formen ”mjukvaru”.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::encoder_jammed::name`

- Engelska: Encoder jammed
- Före: Encoder har fastnat
- Efter: Pulsgivaren har fastnat
- Motivering: Översätter den tekniska komponenttypen i stället för att lämna ”encoder” oöversatt.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::invalid_clock_information::name`

- Engelska: Invalid clock information
- Före: Ogiltig klockinformation
- Efter: Ogiltig tidsinformation
- Motivering: Använder svensk term för klockinformation.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::invalid_internal_communication::name`

- Engelska: Invalid internal communication
- Före: Ogiltig intern kommunikation
- Efter: Fel i intern kommunikation
- Motivering: Gör felstatusen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::non_volatile_memory_error::name`

- Engelska: Non-volatile memory error
- Före: Icke-volatilt minnesfel
- Efter: Fel i det icke-flyktiga minnet
- Motivering: Återger non-volatile memory med svensk teknisk term.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::side_pcb_sensor_error::name`

- Engelska: Side PCB sensor error
- Före: Fel på sensor för sido-PCB
- Efter: Fel på sensorn på sidokretskortet
- Motivering: Rättar den oidiomatiska ”sensor för sido-PCB” och översätter PCB.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::top_pcb_sensor_error::name`

- Engelska: Top PCB sensor error
- Före: Fel på sensor för topp-PCB
- Efter: Fel på sensorn på toppkretskortet
- Motivering: Rättar den oidiomatiska frasen och översätter PCB.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::sensor::software_error::state_attributes::unknown_hw_error::name`

- Engelska: Unknown HW error
- Före: Okänt HW-fel
- Efter: Okänt hårdvarufel
- Motivering: Översätter HW med den etablerade svenska termen hårdvara.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::switch::adaptation_run_enabled::name`

- Engelska: Adaptation run enabled
- Före: Anpassningskörning aktiverad
- Efter: Ventilkalibrering aktiverad
- Motivering: Gör det tydligt vad adaptation run styr.
- Status: sparad och återläst via Lokalise API.

### `component::zha::entity::switch::prioritize_external_temperature_sensor::name`

- Engelska: Prioritize external temperature sensor
- Före: Prioritera extern temperaturgivare
- Efter: Prioritera den externa temperatursensorn
- Motivering: Följer den relaterade svenska etiketten ”Extern temperatursensor” i samma integration.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

57 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0192-position-23558-23677-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 26 referenser kontrollerades live mot ägarposterna; engelska och svenska matchade. Fullständiga data finns i `2026-11-30-reviewed-core-gap-0192-position-23558-23677-references.json`. De 2 nycklar som saknar aktuell källväg behöll sina svenska värden och dokumenteras i TMX som `source-path-follow-up`; båda hade historiska rapportspår. Se `2026-11-30-reviewed-core-gap-0192-position-23558-23677-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell flaggade bara namn/tekniska beteckningar (qBittorrent, URI, ADX) och platshållaren `{name}`. ZHA:s Danfoss-relaterade ”exercise” översattes som ventiltest; ventilens adaptation run som ventilkalibrering. ADX free cluster återgavs som kostnadsfritt kluster. Tibbers standardintervall kontrollerades mot aktuell integration.

## Home Assistant-minne

Kanonisk TMX uppdaterades med samtliga 120 granskade poster. Den innehåller **62,412 enheter** (61,229 Lokalise-ID och 1,183 äldre källnycklar). Provenancevalidering godkändes. SHA-256: `076bee3adfd6b2e3e74f4fcdc76dc770e45674aafa5b1006db563dffe8a4d92e`.

## Framsteg

Nästa position: **23,678**. Återstår av indexets 77,854 nycklar: **54,177**.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Home Assistant Enigma2-integrationen](https://www.home-assistant.io/integrations/enigma2)
- [Tibber get prices](https://www.home-assistant.io/actions/tibber.get_prices/)
- [Microsoft: Azure Data Explorer free cluster](https://learn.microsoft.com/azure/data-explorer/start-for-free)
- [Danfoss TRV documentation](https://assets.danfoss.com/documents/latest/602270/AU417130778872en-000201.pdf)
