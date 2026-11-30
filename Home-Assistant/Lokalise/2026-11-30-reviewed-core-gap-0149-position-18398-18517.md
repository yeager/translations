# Home Assistant Core: radgranskning 18398–18517

Alla 120 Lokalise-poster granskades mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Ändringsförslagen skickades via API och bekräftades med återläsning.

## Täckning och QA

- 86 aktiva källmatchningar, 14 referenser och 20 äldre KNX-nycklar utan aktiv källväg. Samtliga 14 referenser (8 ägare) matchar. Alla 20 källsaknade KNX-poster var tidigare rapporterade och ligger kvar redovisade i underlagen.
- 38 översättningar sparade och API-lästa tillbaka. Tomma mål: 0/120; pluraler: 0; platshållarmismatch: 0.
- `svlang` skrivregler/anglicismkontroll utan fynd. Hunspell standard och utökad utan okända svenska ord; `.knxkeys` är filändelse och har inte lagts till som ord. Hunspell-sv: 20 tester passerade.
- Hunspell kompletterades med granskade ZHA/DSMR-termer och böjningar: `Analogingång`, `Formaldehydkoncentration`, `LED-triggerindikator`, `LQI`, `Momentaneffekt`, `Nefelometri`, `Standardton`, `reläklick` och `summerlarm`. Ingen ny release skapades idag.
- Home Assistant-TMX validerar med 58 004 poster (56 821 Lokalise-ID). Batchen hanterade 120 translation-ID:n (nya eller ersatta).

## Sparade ändringar

### `component::zha::entity::select::default_strobe::name`

- Engelska: Default strobe
- Före: Standardläge för strobe
- Efter: Standardläge för blixtljus
- Kommentar: Sirenens stroboskopfunktion har ett begripligt svenskt namn.

### `component::zha::entity::select::default_strobe_level::name`

- Engelska: Default strobe level
- Före: Standardnivå för strobe
- Efter: Standardnivå för blixtljus
- Kommentar: Använder svensk term för sirenens visuella larmfunktion.

### `component::zha::entity::select::increased_non_neutral_output::name`

- Engelska: Increased non-neutral output
- Före: Ökad uteffekt vid avsaknad av nolla
- Efter: Ökad uteffekt utan neutralledare
- Kommentar: Gör eltermen mer naturlig och tydlig.

### `component::zha::entity::sensor::analog_input::name`

- Engelska: Analog input
- Före: Analog ingång
- Efter: Analogingång
- Kommentar: Rättar särskrivning av sammansatt teknisk term.

### `component::zha::entity::sensor::filter_run_time::name`

- Engelska: Filter run time
- Före: Körtid för filter
- Efter: Drifttid för filter
- Kommentar: Filter har drifttid, inte körtid.

### `component::zha::entity::sensor::instantaneous_demand::name`

- Engelska: Instantaneous demand
- Före: Momentan efterfrågan
- Efter: Momentaneffekt
- Kommentar: ZHA:s instantaneous demand avser momentan effekt; den svenska direktöversättningen är missvisande.

### `component::zha::entity::sensor::last_feeding_size::name`

- Engelska: Last feeding size
- Före: Senaste foderstorlek
- Efter: Mängd vid senaste utfodringen
- Kommentar: Sensorn visar doserad mängd, inte fodrets fysiska storlek.

### `component::zha::entity::sensor::leaf_wetness::name`

- Engelska: Leaf wetness
- Före: Bladvåthet
- Efter: Bladfuktighet
- Kommentar: Naturligare svensk benämning för leaf wetness-sensor.

### `component::zha::entity::sensor::portions_dispensed_today::name`

- Engelska: Portions dispensed today
- Före: Portioner utdelade i dag
- Efter: Utdelade portioner i dag
- Kommentar: Naturligare svensk ordföljd för dagens doserade portioner.

### `component::zha::entity::sensor::smoke_density::name`

- Engelska: Smoke density
- Före: Röktäthet
- Efter: Rökkoncentration
- Kommentar: Sensorn beskriver mängden rök i luften; koncentration är den tydligare svenska benämningen.

### `component::zha::entity::sensor::summation_delivered::name`

- Engelska: Summation delivered
- Före: Summering av leverans
- Efter: Sammanlagd levererad energi
- Kommentar: ZHA Smart Energy-metering sensorn mäter kumulativt levererad energi i kWh.

### `component::zha::entity::sensor::tier1_summation_delivered::name`

- Engelska: Tier 1 summation delivered
- Före: Summering av leverans nivå 1
- Efter: Levererad energi, nivå 1
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::sensor::tier2_summation_delivered::name`

- Engelska: Tier 2 summation delivered
- Före: Summering av leverans nivå 2
- Efter: Levererad energi, nivå 2
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::sensor::tier3_summation_delivered::name`

- Engelska: Tier 3 summation delivered
- Före: Summering av leverans nivå 3
- Efter: Levererad energi, nivå 3
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::sensor::tier4_summation_delivered::name`

- Engelska: Tier 4 summation delivered
- Före: Summering av leverans nivå 4
- Efter: Levererad energi, nivå 4
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::sensor::tier5_summation_delivered::name`

- Engelska: Tier 5 summation delivered
- Före: Summering av leverans nivå 5
- Efter: Levererad energi, nivå 5
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::sensor::tier6_summation_delivered::name`

- Engelska: Tier 6 summation delivered
- Före: Summering av leverans nivå 6
- Efter: Levererad energi, nivå 6
- Kommentar: Tariffnivåsensorn visar kumulativ energi, inte en summering av leveransen.

### `component::zha::entity::switch::aux_switch_scenes::name`

- Engelska: Aux switch scenes
- Före: Brytare för Aux-scener
- Efter: Scener för extrabrytare
- Kommentar: Tydligare svensk beskrivning av brytarens extrafunktion.

### `component::zha::entity::switch::binding_off_to_on_sync_level::name`

- Engelska: Binding off to on sync level
- Före: Parar av-till-på-synkroniseringsnivå
- Efter: Synkroniseringsnivå vid av-till-på-bindning
- Kommentar: Zigbee binding avser bindning mellan enheter; rättar både term och oidiomatisk hopfogning.

### `component::zha::entity::switch::buzzer_manual_alarm::name`

- Engelska: Buzzer manual alarm
- Före: Summer manuellt larm
- Efter: Manuellt summerlarm
- Kommentar: Rättar ordföljd i kompakt inställningsetikett.

### `component::zha::entity::switch::disable_clear_notifications_double_tap::name`

- Engelska: Disable config 2x tap to clear notifications
- Före: Inaktivera 2x tryck för att rensa aviseringar
- Efter: Inaktivera dubbeltryck för att rensa aviseringar
- Kommentar: Ersätter oidiomatiskt ”2x tryck” med svensk term.

### `component::zha::entity::switch::disable_led::name`

- Engelska: Disable LED
- Före: Inaktivera LED
- Efter: Inaktivera lysdioden
- Kommentar: Översätter LED i användartext.

### `component::zha::entity::switch::double_tap_down_enabled::name`

- Engelska: Double tap down enabled
- Före: Dubbeltryck ned aktiverad
- Efter: Dubbeltryck nedåt aktiverat
- Kommentar: Rättar kongruens och använder tydlig riktningsform.

### `component::zha::entity::switch::firmware_progress_led::name`

- Engelska: Firmware progress LED
- Före: LED för uppdatering av firmware
- Efter: Lysdiod för uppdateringsförlopp
- Kommentar: Gör etiketten idiomatisk och översätter firmware-konteksten.

### `component::zha::entity::switch::heartbeat_indicator::name`

- Engelska: Heartbeat indicator
- Före: Hjärtslagsindikator
- Efter: Pulssignalindikator
- Kommentar: Översätter enhetens pulssignalindikator; inte ett mänskligt hjärtslag.

### `component::zha::entity::switch::one_led_mode::name`

- Engelska: Only 1 LED mode
- Före: Endast 1 LED-läge
- Efter: Endast ett lysdiodsläge
- Kommentar: Översätter LED och skriver lågt räkneord med bokstäver i etiketten.

### `component::zha::entity::switch::valve_detection::name`

- Engelska: Valve detection
- Före: Ventil detektering
- Efter: Ventildetektering
- Kommentar: Rättar särskrivning i teknisk sammansättning.

### `component::zha::entity::switch::window_detection::name`

- Engelska: Window detection
- Före: Fönster detektering
- Efter: Fönsterdetektering
- Kommentar: Rättar särskrivning i teknisk sammansättning.

### `component::mqtt::issues::invalid_platform_config::description`

- Engelska: Home Assistant detected an invalid config for a manually configured item.

Platform domain: **{domain}**
Configuration file: **{config_file}**
Near line: **{line}**
Configuration found:
```yaml
{config}
```
Error: **{error}**.

Make sure the configuration is valid and [reload](/config/tools/yaml) the manually configured MQTT items or restart Home Assistant to fix this issue.
- Före: Home Assistant upptäckte en ogiltig konfiguration för ett manuellt konfigurerat objekt.

Plattformens domän: **{domain}**
Konfigurationsfil: **{config_file}**
Nära rad: **{line}**
Hittad konfiguration:
```yaml
{config}
```
Fel: **{error}**.

Se till att konfigurationen är giltig och [ladda om](/config/tools/yaml) de manuellt konfigurerade MQTT-objekten eller starta om Home Assistant för att åtgärda problemet.
- Efter: Home Assistant upptäckte en ogiltig konfiguration för ett manuellt konfigurerat objekt.

Plattformsdomän: **{domain}**
Konfigurationsfil: **{config_file}**
Ungefär vid rad: **{line}**
Hittad konfiguration:
```yaml
{config}
```
Fel: **{error}**.

Kontrollera att konfigurationen är giltig och [läs in på nytt](/config/tools/yaml) de manuellt konfigurerade MQTT-objekten eller starta om Home Assistant.
- Kommentar: Rättar ”Nära rad” och gör omladdningsuppmaningen naturligare.

### `component::mqtt::issues::invalid_platform_config::title`

- Engelska: Invalid config found for MQTT {domain} item
- Före: Ogiltig konfiguration hittades för MQTT-{domain}-objekt
- Efter: Ogiltig konfiguration för MQTT-objekt av typen {domain}
- Kommentar: Gör relationen mellan MQTT-objektet och dess plattformstyp tydlig.

### `component::waqi::entity::sensor::dominant_pollutant::name`

- Engelska: Dominant pollutant
- Före: Dominerande förorening
- Efter: Dominerande luftförorening
- Kommentar: Förtydligar att det gäller luftkvalitetens dominerande förorening.

### `component::dsmr::entity::sensor::current_average_demand::name`

- Engelska: Current average demand
- Före: Aktuell genomsnittlig efterfrågan
- Efter: Aktuell medeleffekt
- Kommentar: DSMR-sensorn har effekt som enhetsklass, inte abstrakt efterfrågan.

### `component::dsmr::entity::sensor::maximum_demand_current_month::name`

- Engelska: Maximum demand current month
- Före: Maximal efterfrågan aktuell månad
- Efter: Månadens högsta effekt
- Kommentar: DSMR-sensorn har effekt som enhetsklass; gör även tidsperioden tydlig.

### `component::enphase_envoy::entity::number::reserve_soc::name`

- Engelska: Reserve battery level
- Före: Reservbatterinivå
- Efter: Reservnivå för batteriet
- Kommentar: Tydliggör att det är reservnivån för batteriets laddning.

### `component::enphase_envoy::entity::select::storage_mode::state::backup`

- Engelska: Full backup
- Före: Fullständig backup
- Efter: Fullständig reservkraft
- Kommentar: Enphase storage mode avser energireserv för nätavbrott.

### `component::zha::entity::switch::double_tap_up_enabled::name`

- Engelska: Double tap up enabled
- Före: Dubbeltryck upp aktiverat
- Efter: Dubbeltryck uppåt aktiverat
- Kommentar: Gör riktningstermen parallell med nedåt och behåller neutral kongruens.

### `component::zha::entity::switch::relay_click_in_on_off_mode::name`

- Engelska: Disable relay click in on off mode
- Före: Inaktivera reläklick
- Efter: Inaktivera reläklick i av/på-läge
- Kommentar: Bevarar det villkor i källan som anger när reläklicket ska stängas av.

### `component::zha::entity::switch::smart_bulb_mode::name`

- Engelska: Smart bulb mode
- Före: Smart lampläge
- Efter: Läge för smarta lampor
- Kommentar: Naturligare etikett för det särskilda smartlampeläget.

## Tidigare rapporterade KNX-rader utan aktiv källväg

De 20 raderna på position 18462–18481 finns i Lokalise men deras fullständiga nycklar saknas i Core-revisionens aktuella `strings.json`. De motsvarar äldre menyalternativ för KNX/IP Secure. De granskades igen, lämnades oförändrade och listas individuellt med befintlig text och tidigare rapporthänvisningar i manifestet och `source-absent.json`. Nyare KNX-strängar har andra nycklar; därför går det inte att verifiera dessa inaktiva rader som översättning av dagens UI.

## Uppföljning

- Kontrollera ”Rökkoncentration” för `Smoke density` mot en faktisk ZHA-enhet och dess måttenhet; den aktiva översättningen ”Röktäthet” var oklar utan enhetskontext.
- `Aux switch scenes`, `Heartbeat indicator` och `Linkage alarm` är enhets-/quirkberoende etiketter. Översättningarna granskades språkligt; en fysisk enhet bör verifiera exakt beteende.

## Underlag

Varje nyckel finns i manifestet och den kompletta radlistan. JSON-underlagen innehåller ändringar, återläsning, referensverifiering, QA och källsaknade nycklar. Nästa position i Lokalise-sekvensen: **18518**.
