# Home Assistant Core: radgranskning 18278–18397

Alla 120 poster granskades en och en mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; varje fullständig nyckel ingår i manifestet. Ändringar skrevs till Lokalise med API och lästes tillbaka.

## Täckning och kontroller

- 103 poster matchade aktiv källtext; 17 var referensnycklar. Alla 17 referenser (16 ägare) matchade källtext och svensk måltext efter korrigering. Inga poster saknade källväg i denna batch.
- 28 ändringar bekräftades genom API-återläsning; 120/120 måltexter är ifyllda. Pluralnycklar: 0. Platshållarmismatch: 0.
- Hunspell standard och utökad: inga okända ord i hela batchen. `svlang` skrivregler och anglicismkontroll: inga fynd. Hunspell-sv: 20 tester passerade.
- Hunspell kompletterades med tekniska svenska sammansättningar och namn: `dimringshastighet`, `frostlås`, `IAS-zon`, `Keen-ventil`, `Starship-händelse`, `Starship-uppskjutning`, `Tami4-appen`, `lastnivåindikator`, `zonkod`, `VO2` och nödvändiga böjningsformer. Ingen ny release skapades; verktyget har redan släppts idag.
- HA-TMX validerar efter uppdatering med 57 885 enheter, varav 56 702 med Lokalise-ID; batchmanifestet omfattar 120 tillagda/ersatta enheter.

## Ändringar sparade i Lokalise

### `component::google_travel_time::selector::units::options::imperial`

- Engelska: Imperial system
- Före: Imperial
- Efter: Brittiska måttenheter
- Kommentar: Gör enhetssystemets val begripligt på svenska och parallellt med metriska måttenheter.

### `component::google_travel_time::selector::units::options::metric`

- Engelska: Metric system
- Före: Metriska måttenheter
- Efter: Metriska måttenheter
- Kommentar: Betyder metriska måttenheter; den befintliga formen beskriver inte systemet tydligt.

### `component::netatmo::services::set_preset_mode_with_end_datetime::description`

- Engelska: Sets the preset mode for a Netatmo climate device. The preset mode must match a preset mode configured at Netatmo.
- Före: Ställer in det förinställda läget för en Netatmo-klimatenhet. Läget måste vara konfigurerat i Netatmo.
- Efter: Ställer in det förinställda läget för en Netatmo-klimatenhet. Läget måste vara konfigurerat i Netatmo.
- Kommentar: Rättar sammansättningen och gör den upprepade, tunga formuleringen smidigare utan att ändra kravet.

### `component::netatmo::services::set_preset_mode_with_end_datetime::fields::end_datetime::description`

- Engelska: Date & time the preset will be active until.
- Före: Datum och tid då det förinställda läget upphör att gälla.
- Efter: Datum och tid då det förinställda läget upphör att gälla.
- Kommentar: Rättar den felaktiga konstruktionen med avslutande ”tills”.

### `component::netatmo::services::set_preset_mode_with_end_datetime::fields::end_datetime::name`

- Engelska: End date & time
- Före: Slutdatum och sluttid
- Efter: Slutdatum och sluttid
- Kommentar: Förtydligar att fältet innehåller både slutdatum och sluttid.

### `component::netatmo::services::set_preset_mode_with_end_datetime::fields::preset_mode::description`

- Engelska: Climate preset mode such as Schedule, Away or Frost Guard.
- Före: Förinställt klimatläge, till exempel schema, bortaläge eller frostskyddsläge.
- Efter: Förinställt klimatläge, till exempel schema, bortaläge eller frostskyddsläge.
- Kommentar: Alternativen är generiska Netatmo-lägen, inte namn på varumärken; följer HA:s schemaläggnings- och bortalägesterminologi.

### `component::netatmo::services::set_preset_mode_with_end_datetime::name`

- Engelska: Set preset mode with end date & time
- Före: Ange förinställt läge och sluttid
- Efter: Ange förinställt läge och sluttid
- Kommentar: Gör etiketten kortare och naturligare; sluttiden innehåller även datum.

### `component::openuv::entity::sensor::current_uv_level::state::moderate`

- Engelska: Moderate
- Före: Måttlig
- Efter: Måttlig
- Kommentar: UV-nivån är feminin; de parallella nivåerna beskrivs adjektiviskt.

### `component::openuv::entity::sensor::current_uv_level::state::very_high`

- Engelska: Very high
- Före: Väldigt hög
- Efter: Väldigt hög
- Kommentar: Behåller den gemensamma HA-översättningen så den lokala referensnyckeln är identisk.

### `component::co2signal::selector::location::options::use_home_location`

- Engelska: Use home location
- Före: Använd hemmets plats
- Efter: Använd hemmets plats
- Kommentar: Rättar det oidiomatiska sammansatta ordet.

### `component::zha::entity::binary_sensor::valve_alarm::name`

- Engelska: Valve alarm
- Före: Ventillarm
- Efter: Ventillarm
- Kommentar: Rättar särskrivning i sammansatt substantiv.

### `component::zha::entity::button::feed::name`

- Engelska: Feed
- Före: Mata
- Efter: Mata
- Kommentar: Naturligare knappetikett för en foderautomat.

### `component::zha::entity::number::away_preset_temperature::name`

- Engelska: Away preset temperature
- Före: Temperatur i bortaläge
- Efter: Temperatur i bortaläge
- Kommentar: Rättar grammatisk relation i inställningsnamnet.

### `component::zha::entity::number::dimming_speed_down_local::name`

- Engelska: Local dimming down speed
- Före: Dimringshastighet ned vid lokal styrning
- Efter: Lokal dimringshastighet ned
- Kommentar: Översätter lokal styrning korrekt och anger dimringsriktningen tydligt.

### `component::zha::entity::number::dimming_speed_down_remote::name`

- Engelska: Remote dimming down speed
- Före: Dimringshastighet ned vid fjärrstyrning
- Efter: Fjärrstyrd dimringshastighet ned
- Kommentar: Översätter fjärrstyrning och använder svensk riktningsform.

### `component::zha::entity::number::dimming_speed_up_local::name`

- Engelska: Local dimming up speed
- Före: Dimringshastighet upp vid lokal styrning
- Efter: Lokal dimringshastighet upp
- Kommentar: Översätter lokal styrning korrekt och anger dimringsriktningen tydligt.

### `component::zha::entity::number::double_tap_down_level::name`

- Engelska: Double tap down level
- Före: Nivå vid dubbeltryck ned
- Efter: Nivå vid dubbeltryck nedåt
- Kommentar: Inställningen är själva nivån som sätts, inte en nivåändring; riktning avser knapptrycket.

### `component::zha::entity::number::double_tap_up_level::name`

- Engelska: Double tap up level
- Före: Nivå vid dubbeltryck upp
- Efter: Nivå vid dubbeltryck uppåt
- Kommentar: Inställningen är själva nivån som sätts, inte en nivåändring.

### `component::zha::entity::number::led_color_when_off::name`

- Engelska: Default all LED off color
- Före: Standardfärg när alla lysdioder är släckta
- Efter: Standardfärg när alla lysdioder är släckta
- Kommentar: Klargör att LED syftar på lysdioderna och undviker den onaturliga nominaliseringen.

### `component::zha::entity::number::led_color_when_on::name`

- Engelska: Default all LED on color
- Före: Standardfärg när alla lysdioder är tända
- Efter: Standardfärg när alla lysdioder är tända
- Kommentar: Klargör att LED syftar på lysdioderna och undviker den onaturliga nominaliseringen.

### `component::zha::entity::number::led_intensity_when_off::name`

- Engelska: Default all LED off intensity
- Före: Standardintensitet när alla lysdioder är släckta
- Efter: Standardintensitet när alla lysdioder är släckta
- Kommentar: Klargör att LED syftar på lysdioderna och undviker den onaturliga nominaliseringen.

### `component::zha::entity::number::led_intensity_when_on::name`

- Engelska: Default all LED on intensity
- Före: Standardintensitet när alla lysdioder är tända
- Efter: Standardintensitet när alla lysdioder är tända
- Kommentar: Klargör att LED syftar på lysdioderna och undviker den onaturliga nominaliseringen.

### `component::zha::entity::number::ramp_rate_off_to_on_local::name`

- Engelska: Local ramp rate off to on
- Före: Lokal ramphastighet från av till på
- Efter: Lokal ramphastighet från av till på
- Kommentar: Rättar riktningens relation.

### `component::zha::entity::number::ramp_rate_off_to_on_remote::name`

- Engelska: Remote ramp rate off to on
- Före: Fjärrstyrd ramphastighet från av till på
- Efter: Fjärrstyrd ramphastighet från av till på
- Kommentar: Rättar riktningens relation.

### `component::zha::entity::number::ramp_rate_on_to_off_local::name`

- Engelska: Local ramp rate on to off
- Före: Lokal ramphastighet från på till av
- Efter: Lokal ramphastighet från på till av
- Kommentar: Rättar riktningens relation.

### `component::zha::entity::number::ramp_rate_on_to_off_remote::name`

- Engelska: Remote ramp rate on to off
- Före: Fjärrstyrd ramphastighet från på till av
- Efter: Fjärrstyrd ramphastighet från på till av
- Kommentar: Rättar riktningens relation.

### `component::zha::entity::number::serving_size::name`

- Engelska: Serving to dispense
- Före: Portionsmängd
- Efter: Portionsmängd
- Kommentar: Etiketten avser mängden som ska doseras; ”serveringstorlek” är en direktöversättning.

### `component::zha::entity::number::start_up_current_level::name`

- Engelska: Power-on level
- Före: Startnivå vid strömtillförsel
- Efter: Påslagsnivå
- Kommentar: Översätter kvarlämnad engelska och förtydligar att det är nivån efter att strömmen slagits på.

## Osäkerheter och vidare uppföljning

- `Imperial system` översattes till ”Brittiska måttenheter”, en lättbegriplig motsvarighet för Googles enhetsval men inte exakt synonym till både brittiskt och amerikanskt bruk. Kontrollera gärna mot produktens faktiska enhetskonvertering.
- ZHA:s generiska `Cover` är refererad till HA:s gemensamma svenska ”Jalusi”. Det är snävare än alla typer av cover-enheter; gemensamma domännamnet bör bedömas separat eftersom ändring här skulle påverka fler integrationer.
- UV-indexets `Moderate` blev ”Måttlig” (kategorinivå). Den generiska HA-referensen ”Måttligt” lämnas oförändrad eftersom denna nyckel inte är en referens och kategorierna bör böjas idiomatiskt.

## Underlag

Fullständigt manifest, ändringslista, API-återläsning, referenskontroll, QA och källfrånvaro ligger bredvid denna rapport. Ingen nyckel utelämnades; nästa Lokalise-position är 18398.
