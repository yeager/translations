# Home Assistant Core, batch 131: position 16238–16357

## Omfattning och kontroll

120 Lokalise-poster granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 86 aktiva källmatchningar, 17 aliasreferenser och 17 historiskt rapporterade nycklar utan aktiv källväg. Aliasägare jämfördes och matchar. 29 strängar ändrades, sparades via API och lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` utan fynd; Hunspell-tester 20/20.

## Ändringar sparade i Lokalise

### `component::tuya::entity::select::vertical_fan_angle::name`
- Engelska: Vertical swing flap angle
- Före: Vinkel för vertikal svängklaff
- Efter: Vinkel för vertikal luftriktare
- Kommentar: Översätter swing flap funktionellt som luftriktare; parallellt med tidigare granskad horisontell etikett.

### `component::tuya::entity::sensor::cleaning_time::name`
- Engelska: Cleaning time
- Före: Städad tid
- Efter: Städningstid
- Kommentar: Rättar översättningen av cleaning time; värdet är tid för rengöring, inte redan utförd städning.

### `component::tuya::entity::sensor::concentration_carbon_dioxide::name`
- Engelska: Concentration of carbon dioxide
- Före: Koncentration av Koldioxid
- Efter: Koncentration av koldioxid
- Kommentar: Rättar felaktig versalisering av ämnesnamnet.

### `component::tuya::entity::sensor::duster_cloth_life::name`
- Engelska: Duster cloth lifetime
- Före: Dammduk livslängd
- Efter: Dammdukens livslängd
- Kommentar: Rättar sammansättningen.

### `component::tuya::entity::sensor::filter_utilization::name`
- Engelska: Filter utilization
- Före: Filteranvändning
- Efter: Filtrets förbrukning
- Kommentar: Diagnostic sensor visar filtrets användning/förbrukning; gör innebörden tydligare.

### `component::tuya::entity::sensor::last_amount::name`
- Engelska: Last amount
- Före: Senaste mängd
- Efter: Mängd vid senaste matningen
- Kommentar: Tuya-källkoden placerar last_amount på en foderautomat och beskriver senaste rapporterade matningsmängd.

### `component::tuya::entity::sensor::last_operation_duration::name`
- Engelska: Last operation duration
- Före: Varaktighet för senaste drift
- Efter: Senaste driftstid
- Kommentar: Gör kort sensoretikett för senaste operationens varaktighet.

### `component::tuya::entity::sensor::phase_a_current::name`
- Engelska: Phase A current
- Före: Ström, fas A
- Efter: Ström på fas A
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_a_power::name`
- Engelska: Phase A power
- Före: Effekt, fas A
- Efter: Effekt på fas A
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_a_voltage::name`
- Engelska: Phase A voltage
- Före: Spänning, fas A
- Efter: Spänning på fas A
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_b_current::name`
- Engelska: Phase B current
- Före: Ström, fas B
- Efter: Ström på fas B
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_b_power::name`
- Engelska: Phase B power
- Före: Effekt, fas B
- Efter: Effekt på fas B
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_b_voltage::name`
- Engelska: Phase B voltage
- Före: Spänning, fas B
- Efter: Spänning på fas B
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_c_current::name`
- Engelska: Phase C current
- Före: Ström, fas C
- Efter: Ström på fas C
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_c_power::name`
- Engelska: Phase C power
- Före: Effekt, fas C
- Efter: Effekt på fas C
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::phase_c_voltage::name`
- Engelska: Phase C voltage
- Före: Spänning, fas C
- Efter: Spänning på fas C
- Kommentar: Använder naturlig svensk fasetikett.

### `component::tuya::entity::sensor::total_absorption_particles::name`
- Engelska: Total absorption of particles
- Före: Total absorption av partiklar
- Efter: Total mängd partiklar
- Kommentar: Rättar den oidiomatiska konstruktionen; Core-kodens DPCode.TOTAL_PM är en ackumulerad partikelmängd.

### `component::tuya::entity::sensor::total_cleaning_area::name`
- Engelska: Total cleaning area
- Före: Totalt städad area
- Efter: Total städyta
- Kommentar: Rättar oidiomatisk ordställning och använder etablerad sammansättning.

### `component::tuya::entity::sensor::total_cleaning_time::name`
- Engelska: Total cleaning time
- Före: Total städtid
- Efter: Total städtid
- Kommentar: Gör etiketten idiomatisk och parallell med total städyta.

### `component::tuya::entity::switch::cry_detection::name`
- Engelska: Cry detection
- Före: Detektering av gråt
- Efter: Gråtdetektering
- Kommentar: Kort och naturlig svensk sammansättning.

### `component::tuya::entity::switch::flip::name`
- Engelska: Flip
- Före: Vänd
- Efter: Bildvändning
- Kommentar: Tuya-koden kopplar `flip` till BASIC_FLIP i kamerainställningar; detta avser att vända kamerabilden.

### `component::tuya::entity::switch::mute::name`
- Engelska: Mute
- Före: Tysta
- Efter: Tyst läge
- Kommentar: Beskriver tillståndet som en switch slår på eller av.

### `component::tuya::entity::switch::mute_voice::name`
- Engelska: Mute voice
- Före: Tysta rösten
- Efter: Röstmeddelanden
- Kommentar: Tuya-switchen stänger av eller aktiverar röstmeddelanden; den stänger inte av rösten som sådan.

### `component::tuya::entity::switch::open_window_detection::name`
- Engelska: Open window detection
- Före: Detektering av öppna fönster
- Efter: Detektering av öppet fönster
- Kommentar: Rättar pluralformen; funktionen känner av om ett fönster står öppet.

### `component::tuya::entity::switch::oxygen_bar::name`
- Engelska: Oxygen bar
- Före: Syre
- Efter: Syretillförsel
- Kommentar: Gör switchens funktion begriplig på svenska i stället för att endast namnge ämnet.

### `component::tuya::entity::switch::sleep::name`
- Engelska: Sleep
- Före: Sömn
- Efter: Sovläge
- Kommentar: Avser enhetens läge, inte abstrakt sömn.

### `component::tuya::entity::switch::slow_feed::name`
- Engelska: Slow feed
- Före: Långsam matning
- Efter: Långsam utfodring
- Kommentar: Tuya-källkoden kopplar slow_feed till foderautomat; utfodring är rätt betydelse.

### `component::tuya::entity::switch::spray::name`
- Engelska: Spray
- Före: Spray
- Efter: Sprejning
- Kommentar: Använder svensk stavning och substantivform för funktion/switch.

### `component::tuya::entity::switch::start::name`
- Engelska: Start
- Före: Starta
- Efter: Start
- Kommentar: Switchens namn avser på/av-funktionen, inte en instruktion i imperativ.

## Oförändrat och uppföljning

Övriga källmatchande texter har granskats en och en och behållits. Alla 17 aliasposter matchar sina ägare. De 17 poster utan aktuell källväg återfanns i tidigare rapporter och finns i `*-source-absent.json`. Källbetydelsen för Tuya `filter_utilization`, `oxygen_bar` och `total_absorption_particles` behöver jämföras med berörda enhetsmanualer för full säkerhet.
