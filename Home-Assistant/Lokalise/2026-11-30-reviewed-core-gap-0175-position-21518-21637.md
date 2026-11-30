# Home Assistant Core – batch 175 (Lokalise-positioner 21 518–21 637)

Granskningsdatum: 2026-11-30  
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`  
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källa, TM och referensmål. 87 rader har direkt källtext, 26 är referenser och 7 saknar aktuell exakt källväg; de sju är tidigare dokumenterade. Samtliga 26 referenser matchar sina liveägare. Inga tomma eller plurala mål och inga platshållaravvikelser hittades.

36 ändringar sparades i Lokalise och samtliga 36 verifierades genom API-avläsning efter sparning. De sju historiska strängarna ligger kvar i Lokalise men har uteslutits ur den aktiva TMX:en.

## Ändrade texter

### `component::teslemetry::entity::sensor::drive_state_active_route_energy_at_arrival::name`

- EN: State of charge at arrival
- Före: Laddningsstatus vid ankomst
- Efter: Laddningsnivå vid ankomst
- Skäl: State of charge betyder batteriets laddningsnivå, inte laddningsstatus.

### `component::teslemetry::entity::sensor::drive_state_active_route_miles_to_arrival::name`

- EN: Distance to arrival
- Före: Distans till ankomst
- Efter: Avstånd till destination
- Skäl: Naturlig svensk benämning på avståndet kvar på den aktiva rutten.

### `component::teslemetry::entity::sensor::drive_state_active_route_minutes_to_arrival::name`

- EN: Time to arrival
- Före: Ankomsttid
- Efter: Tid till ankomst
- Skäl: Nuvarande Ankomsttid betyder klockslag för ankomst och missar återstående tidslängd.

### `component::teslemetry::entity::sensor::drive_state_active_route_traffic_minutes_delay::name`

- EN: Traffic delay
- Före: Förseningar i trafiken
- Efter: Trafikfördröjning
- Skäl: Engelska betecknar en mätstorhet i minuter för trafikorsakad fördröjning, inte flera förseningar.

### `component::teslemetry::entity::sensor::drive_state_shift_state::state::d`

- EN: Drive
- Före: Drive
- Efter: Körläge
- Skäl: Svensk etikett för växelläge D; de övriga växellägena lokaliseras också.

### `component::teslemetry::entity::sensor::drive_state_shift_state::state::n`

- EN: Neutral
- Före: Neutral
- Efter: Friläge
- Skäl: Etablerad svensk term för växelläge N.

### `component::teslemetry::entity::sensor::drive_state_shift_state::state::p`

- EN: Park
- Före: Parkering
- Efter: Parkeringsläge
- Skäl: Etiketten avser växelläge P, inte platsen parkering.

### `component::teslemetry::entity::sensor::drive_state_shift_state::state::r`

- EN: Reverse
- Före: Back
- Efter: Backväxel
- Skäl: Etablerad svensk term för växelläge R.

### `component::teslemetry::entity::sensor::generator_power::name`

- EN: Generator power
- Före: Generatorkraft
- Efter: Generatoreffekt
- Skäl: Effekt är korrekt fysikalisk storhet; kraft är fel term här.

### `component::teslemetry::entity::sensor::grid_services_power::name`

- EN: Grid services power
- Före: Elnätstjänster effekt
- Efter: Effekt för stödtjänster
- Skäl: Svensk energiterminologi använder stödtjänster om tjänster för elnätets balans; integrationen mäter effekt.

### `component::teslemetry::entity::sensor::load_power::name`

- EN: Load power
- Före: Last effekt
- Efter: Förbrukningseffekt
- Skäl: Avser uppmätt elektrisk effekt för lasten; nuvarande Last effekt är grammatiskt fel.

### `component::teslemetry::entity::sensor::percentage_charged::name`

- EN: Percentage charged
- Före: Procent laddat
- Efter: Laddningsgrad
- Skäl: Kort och idiomatisk svensk benämning för batteriets laddningsandel.

### `component::teslemetry::entity::sensor::solar_power::name`

- EN: Solar power
- Före: Solenergi
- Efter: Solcellseffekt
- Skäl: Sensorn mäter elektrisk effekt från solceller, inte mängden solenergi.

### `component::homeworks::config::error::duplicated_host_port`

- EN: The specified host and port is already configured.
- Före: Den angivna värden och porten är redan konfigurerad.
- Efter: Kombinationen av angiven värd och port är redan konfigurerad.
- Skäl: Rättar kongruensfelet och uttrycker att värd och port tillsammans utgör den redan konfigurerade kombinationen.

### `component::homeworks::config::step::import_controller_name::description`

- EN: Lutron Homeworks is no longer configured through configuration.yaml.

Please fill in the form to import the existing configuration to the UI.
- Före: Lutron Homeworks konfigureras inte längre via configuration.yaml. 
 
Fyll i formuläret för att importera den befintliga konfigurationen till användargränssnittet.
- Efter: Lutron Homeworks konfigureras inte längre via configuration.yaml.

Fyll i formuläret för att importera den befintliga konfigurationen till användargränssnittet.
- Skäl: Tar bort oavsiktliga blanksteg på tomraden och bevarar styckeindelningen.

### `component::homeworks::options::step::add_light::data::rate`

- EN: Fade rate
- Före: Toningshastighet
- Efter: Övergångstid
- Skäl: Källans beskrivning definierar värdet som sekunder för ljuset att nå ny ljusstyrka, alltså en tid snarare än en hastighet.

### `component::homeworks::options::step::add_light::data_description::rate`

- EN: Time in seconds for the light to transition to a new brightness level
- Före: Tid i sekunder för ljuset att växla till en ny ljusstyrka
- Efter: Tid i sekunder som lampan behöver för att nå den nya ljusstyrkan
- Skäl: Naturligare svenska och bibehåller den exakta betydelsen av övergångstid.

### `component::homeworks::options::step::edit_light::data::rate`

- EN: Fade rate
- Före: Toningshastighet
- Efter: Övergångstid
- Skäl: Referensnyckel: måste vara identisk med den granskade måltexten för Fade rate.

### `component::homeworks::options::step::edit_light::data_description::rate`

- EN: Time in seconds for the light to transition to a new brightness level
- Före: Tid i sekunder för ljuset att växla till en ny ljusstyrka
- Efter: Tid i sekunder som lampan behöver för att nå den nya ljusstyrkan
- Skäl: Referensnyckel: måste vara identisk med den granskade beskrivningen för övergångstiden.

### `component::homeworks::options::step::remove_keypad::description`

- EN: Select keypads to remove
- Före: Välj knappsats som ska tas bort
- Efter: Välj knappsatser som ska tas bort
- Skäl: Rättar numerus så den svenska texten motsvarar engelsk plural.

### `component::homeworks::options::step::remove_light::description`

- EN: Select lights to remove
- Före: Välj belysning som ska tas bort
- Efter: Välj lampor som ska tas bort
- Skäl: Belysning är ett kollektivt substantiv och motsvarar inte de valbara enheterna i plural.

### `component::azure_devops::entity::sensor::latest_build::name`

- EN: {definition_name} latest build
- Före: {definition_name} senaste bygge
- Efter: Senaste bygget för {definition_name}
- Skäl: Naturligare svensk ordföljd för etikett; platshållaren bevarad.

### `component::apple_tv::config::step::restore_device::title`

- EN: Device reconfiguration
- Före: Omkonfigurera enheten
- Efter: Omkonfigurering av enheten
- Skäl: Källan är en nominalfras/rubrik, inte en uppmaning att konfigurera om.

### `component::reolink::entity::number::ai_animal_sensitivity::name`

- EN: AI animal sensitivity
- Före: AI djur känslighet
- Efter: Känslighet för AI-detektering av djur
- Skäl: Rättar engelsk ordföljd och följer svensk teknisk terminologi AI-detektering.

### `component::reolink::entity::number::ai_face_sensitivity::name`

- EN: AI face sensitivity
- Före: AI ansikte känslighet
- Efter: Känslighet för AI-detektering av ansikten
- Skäl: Rättar engelsk ordföljd och använder naturlig svensk pluralform.

### `component::reolink::entity::number::ai_package_sensitivity::name`

- EN: AI package sensitivity
- Före: AI paket känslighet
- Efter: Känslighet för AI-detektering av paket
- Skäl: Rättar engelsk ordföljd och följer svensk teknisk terminologi AI-detektering.

### `component::reolink::entity::number::ai_person_sensitivity::name`

- EN: AI person sensitivity
- Före: AI person känslighet
- Efter: Känslighet för AI-detektering av personer
- Skäl: Rättar engelsk ordföljd och använder naturlig svensk pluralform.

### `component::reolink::entity::number::ai_pet_sensitivity::name`

- EN: AI pet sensitivity
- Före: AI husdjur känslighet
- Efter: Känslighet för AI-detektering av husdjur
- Skäl: Rättar engelsk ordföljd och följer svensk teknisk terminologi AI-detektering.

### `component::reolink::entity::number::ai_vehicle_sensitivity::name`

- EN: AI vehicle sensitivity
- Före: AI fordon känslighet
- Efter: Känslighet för AI-detektering av fordon
- Skäl: Rättar engelsk ordföljd och följer svensk teknisk terminologi AI-detektering.

### `component::reolink::entity::switch::guard_return::name`

- EN: Guard return
- Före: Återgå till skyddspunkt
- Efter: Återgång till bevakningspunkt
- Skäl: Switchens kod styr Reolinks PTZ-guard-funktion; bevakningspunkt tydliggör kamerans återgångspunkt bättre än skyddspunkt.

### `component::xiaomi_ble::device_automation::trigger_subtype::abnormal`

- EN: Abnormal
- Före: Onormal
- Efter: Avvikande händelse
- Skäl: Onormal är en direktöversättning som låter onaturlig som låshändelseetikett.

### `component::xiaomi_ble::device_automation::trigger_subtype::insufficient_area`

- EN: Insufficient area
- Före: Otillräcklig yta
- Efter: För liten avläsningsyta
- Skäl: Händelsen gäller fingeravtrycksavläsning; yta behöver preciseras som avläsningsyta.

### `component::xiaomi_ble::device_automation::trigger_subtype::lock_inside_the_door`

- EN: Lock inside the door
- Före: Lås innanför dörren
- Efter: Låsning från insidan
- Skäl: Händelsen beskriver varifrån låset låstes, inte en instruktion att låsa.

### `component::xiaomi_ble::device_automation::trigger_subtype::lock_outside_the_door`

- EN: Lock outside the door
- Före: Lås utanför dörren
- Efter: Låsning från utsidan
- Skäl: Händelsen beskriver varifrån låset låstes, inte en instruktion att låsa.

### `component::xiaomi_ble::device_automation::trigger_subtype::low_quality_too_light_fuzzy`

- EN: Low quality (too light, fuzzy)
- Före: Låg kvalitet (för ljust, suddigt)
- Efter: Låg bildkvalitet (för ljus eller suddig)
- Skäl: Fingeravtryckshändelsen gäller bildens kvalitet; rättar även samordningen av adjektiven.

### `component::xiaomi_ble::device_automation::trigger_subtype::release_the_antilock`

- EN: Release antilock
- Före: Släpp antilock
- Efter: Frigör antispärren
- Skäl: Xiaomi BLE:s lock event documentation defines this as releasing the anti-lock; antispärr beskriver funktionen och är tydligare än det oöversatta antilock.

## Oförändrade texter

77 aktuella mål behölls efter granskning. Fullständig nyckel-för-nyckel-redovisning finns i `review.json` och `manifest.json`.

## Referenser och uppföljningar

- 26 referenskanter och 21 unika ägare löstes mot livekällan; alla engelska och svenska målvärden matchade. Se `references.json`.
- Sju tidigare rapporterade nycklar saknar en exakt källväg i nuvarande Core. De har inte lagts in i aktiv TMX; se `source-absent.json`.
- Xiaomi BLE-etiketten “Release antilock” är sparad som “Frigör antispärren”. Svensk produktspecifik term för låsfunktionen behöver fortsatt kontroll.
- Lokalise API-flaggan `is_reviewed` är inte tillgänglig för aktuell roll (tidigare HTTP 403). Textändringarna är ändå sparade och API-läst tillbaka.

## Kvalitetssäkring

- Platshållare: 113/113 matchar; inga pluralnycklar eller tomma mål.
- `svlang skrivregler`: inga fynd.
- Hunspell-sv: inga okända vanliga ord; flaggade poster är produkt-/egennamn eller malltext (`Homeworks`, `Lutron`, `configuration.yaml`, `{name}`). Inga ordboksändringar behövdes.
- Terminologi kontrollerad mot Home Assistant-TM och swedish-foss-terminology, inklusive `Övergångstid`, `Körläge`, `Friläge`, `Backväxel`, `Förbrukningseffekt`, `Solcellseffekt`, `stödtjänst` och `bevakningspunkt`.
- Nästa Lokalise-position: 21 638.
