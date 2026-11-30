# Home Assistant Core: radgranskning 17438–17557

Granskningen omfattar samtliga 120 poster i positionerna 17438–17557. Lokalise-värden hämtades via API och kontrollerades mot HA Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Alla poster finns i manifestet och i kanonisk TMX med Lokalise-ID och granskningsstatus.

## Täckning och verifiering

- 81 poster har direktmatchning mot aktuell källtext; 70 granskades för första gången och 11 tidigare dokumenterade värden verifierades på nytt.
- 20 poster är referenser. Alla 20 engelska och svenska värden matchar sina 13 ägare efter synkronisering av två inaktuella Home Assistant SkyConnect/Yellow-beskrivningar.
- 19 poster saknar aktiv källväg; samtliga är redan rapporterade och står kvar som uppföljningar i manifestet.
- 34 rättelser sparades i Lokalise och lästes tillbaka via API. Övriga tillgängliga poster granskades och behölls.
- Platshållare: 120/120 matchar. Tomma mål: 0. Pluralnycklar: 0.
- `svlang` skrivregler och anglicismkontroll gav inga fynd. Båda Hunspell-ordböckerna godkänner ändringarna när platshållare hanteras som variabler. Hunspell-SV: 20 tester passerade.
- TMX validerar med 57 082 poster, varav 55 899 har Lokalise-ID. Batchen lade till eller ersatte 120 enheter.

## Sparade ändringar

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_opcache_hit_rate::name`

- Engelska: Opcache hit rate
- Före: Opcache träffrekvens
- Efter: Träffprocent i OPcache
- Kommentar: PHP OPcache-statistiken anger andelen träffar; svensk ordföljd och korrekt produktstavning.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_start_time::name`

- Engelska: Opcache start time
- Före: Opcache starttid
- Efter: OPcache-starttid
- Kommentar: Korrigerar produktstavning och sammansättning.

### `component::nextcloud::entity::sensor::nextcloud_server_php_opcache_memory_usage_current_wasted_percentage::name`

- Engelska: Opcache current wasted percentage
- Före: Opcache nuvarande bortkastad procent
- Efter: Andel oanvändbart minne i OPcache
- Kommentar: Nuvarande andel av OPcache-minnet som inte kan användas; nuvarande bortkastad procent är felaktig svenska.

### `component::nextcloud::entity::sensor::nextcloud_server_php_opcache_memory_usage_free_memory::name`

- Engelska: Opcache free memory
- Före: Opcache ledigt minne
- Efter: Ledigt minne i OPcache
- Kommentar: Naturlig svensk ordföljd och korrekt produktstavning.

### `component::nextcloud::entity::sensor::nextcloud_server_php_opcache_memory_usage_used_memory::name`

- Engelska: Opcache used memory
- Före: Opcache använt minne
- Efter: Använt minne i OPcache
- Kommentar: Naturlig svensk ordföljd och korrekt produktstavning.

### `component::nextcloud::entity::sensor::nextcloud_server_php_opcache_memory_usage_wasted_memory::name`

- Engelska: Opcache wasted memory
- Före: Opcache bortkastat minne
- Efter: Förbrukat minne i OPcache
- Kommentar: Wasted memory avser utrymme i cachen som förbrukas av ogiltiga eller inaktuella skript.

### `component::nextcloud::entity::sensor::nextcloud_sma_num_seg::name`

- Engelska: SMA number of segments
- Före: SMA antal segment
- Efter: Antal SMA-segment
- Kommentar: Rättar svensk ordföljd; SMA är källans tekniska förkortning.

### `component::nextcloud::entity::sensor::nextcloud_sma_seg_size::name`

- Engelska: SMA segment size
- Före: SMA segment storlek
- Efter: SMA-segmentets storlek
- Kommentar: Rättar särskrivning och svensk ordföljd.

### `component::watttime::entity::sensor::marginal_operating_emissions_rate::name`

- Engelska: Marginal operating emissions rate
- Före: Marginell utsläppsnivå vid drift
- Efter: Marginal utsläppsfaktor vid drift
- Kommentar: Marginal är den etablerade energitermen; marginell är en felöversättning här.

### `component::watttime::entity::sensor::relative_marginal_emissions_intensity::name`

- Engelska: Relative marginal emissions intensity
- Före: Relativ marginell utsläppsintensitet
- Efter: Relativ marginal utsläppsintensitet
- Kommentar: Marginal är den etablerade energitermen; marginell är en felöversättning här.

### `component::system_bridge::entity::sensor::amount_memory_used::name`

- Engelska: Amount of memory used
- Före: Använd minnesmängd
- Efter: Använt minne
- Kommentar: Beloppet är minne som används; Använd minnesmängd är felaktig svenska.

### `component::system_bridge::entity::sensor::cpu_power_package::name`

- Engelska: CPU package power
- Före: Processor-paketeffekt
- Efter: Processorpaketets effekt
- Kommentar: Svensk genitiv i stället för den engelskpåverkade sammansättningen Processor-paketeffekt.

### `component::system_bridge::entity::sensor::displays_connected::name`

- Engelska: Displays connected
- Före: Skärmar anslutna
- Efter: Anslutna skärmar
- Kommentar: Naturlig svensk ordföljd.

### `component::system_bridge::entity::sensor::kernel::name`

- Engelska: Kernel
- Före: Kärna
- Efter: Operativsystemskärna
- Kommentar: Förtydligar att kernel avser operativsystemets kärna.

### `component::system_bridge::entity::sensor::load::name`

- Engelska: Load
- Före: Last
- Efter: Processorbelastning
- Kommentar: Mätvärdet är CPU-usage i procent, inte last som transporteras.

### `component::system_bridge::services::power_command::description`

- Engelska: Sends a power command to the system.
- Före: Skickar ett power-kommando till systemet.
- Efter: Skickar ett strömhanteringskommando till systemet.
- Kommentar: Power avser här systemets viloläge, avstängning och relaterade åtgärder.

### `component::system_bridge::services::power_command::fields::command::description`

- Engelska: Command to call.
- Före: Kommando att anropa.
- Efter: Kommando som ska köras.
- Kommentar: Naturlig svensk formulering för ett kommando som anropas.

### `component::system_bridge::services::power_command::name`

- Engelska: Power command
- Före: Strömkommando
- Efter: Strömhanteringskommando
- Kommentar: Namnet avser viloläge, avstängning och relaterade systemåtgärder.

### `component::switcher_kis::entity::button::assume_off::name`

- Engelska: Assume off
- Före: Anta av
- Efter: Markera som avstängd
- Kommentar: Knappen markerar/antar enhetens status som avstängd; den stänger inte av enheten.

### `component::switcher_kis::entity::button::assume_on::name`

- Engelska: Assume on
- Före: Anta på
- Efter: Markera som påslagen
- Kommentar: Knappen markerar/antar enhetens status som påslagen; den startar inte enheten.

### `component::switcher_kis::entity::button::vertical_swing_off::name`

- Engelska: Vertical swing off
- Före: Vertikal sving av
- Efter: Stäng av lodrät luftsvängning
- Kommentar: Avser avstängning av AC-enhetens vertikala luftsvängning.

### `component::switcher_kis::entity::button::vertical_swing_on::name`

- Engelska: Vertical swing on
- Före: Vertikal sving på
- Efter: Slå på lodrät luftsvängning
- Kommentar: Avser aktivering av AC-enhetens vertikala luftsvängning.

### `component::renson::entity::binary_sensor::air_quality_control::name`

- Engelska: Air quality control
- Före: Kontroll av luftkvalitet
- Efter: Luftkvalitetsreglering
- Kommentar: Etablerad svensk sammansättning för ventilationens styrfunktion.

### `component::renson::entity::binary_sensor::breeze_conditions_met::name`

- Engelska: Breeze conditions met
- Före: Bris förhållanden uppfyllda
- Efter: Villkor för brisdrift uppfyllda
- Kommentar: Breeze är Rensons brisdriftsläge, inte en väderbris.

### `component::renson::entity::binary_sensor::co2_control::name`

- Engelska: CO2 control
- Före: CO2-kontroll
- Efter: CO₂-reglering
- Kommentar: Svensk typografi och naturlig term för reglering efter koldioxidhalt.

### `component::renson::entity::binary_sensor::humidity_control::name`

- Engelska: Humidity control
- Före: Fuktighetskontroll
- Efter: Luftfuktighetsreglering
- Kommentar: Mer precis och idiomatisk svensk term för ventilationens humidity control.

### `component::vilfo::entity::sensor::load::name`

- Engelska: Load
- Före: Last
- Efter: Processorbelastning
- Kommentar: Mätvärdet avser routerns load, inte fysisk last.

### `component::nzbget::entity::switch::download::name`

- Engelska: Download
- Före: Nedladdning
- Efter: Nedladdningar
- Kommentar: Växlaren aktiverar eller pausar NZBGet-nedladdningar.

### `component::qnap_qsw::entity::sensor::ports::name`

- Engelska: Ports
- Före: Portar
- Efter: Antal portar
- Kommentar: Sensorn anger portantal, inte en samling portar.

### `component::qnap_qsw::entity::sensor::rx::name`

- Engelska: RX
- Före: RX
- Efter: Mottagna byte
- Kommentar: Sensorn räknar mottagna databyte.

### `component::qnap_qsw::entity::sensor::rx_errors::name`

- Engelska: RX errors
- Före: RX-fel
- Efter: Mottagningsfel
- Kommentar: Sensorn räknar fel vid mottagning.

### `component::qnap_qsw::entity::sensor::tx::name`

- Engelska: TX
- Före: TX
- Efter: Skickade byte
- Kommentar: Sensorn räknar skickade databyte.

### `component::homeassistant_sky_connect::options::step::uninstall_addon::description`

- Engelska: Disabling multiprotocol support will revert your {hardware_name}'s radio back to Zigbee-only firmware and will disable Thread support provided by the {hardware_name}. Your Thread devices will continue working only if you have another Thread border router nearby.

It will take a few minutes to install the Zigbee firmware and restoring a backup.
- Före: Inaktivering av multiprotokollstöd återställer radion i {hardware_name} till enbart Zigbee-firmware och inaktiverar Thread-stödet som tillhandahålls av {hardware_name}. Dina Thread-enheter kommer endast att fortsätta fungera om du har en annan Thread-gränsrouter i närheten.

Det tar några minuter att installera Zigbee-firmware och återställa en säkerhetskopia.
- Efter: Om du inaktiverar stöd för multiprotokoll återställs {hardware_name}-radion till fast programvara som bara stöder Zigbee. Thread-stödet från {hardware_name} inaktiveras också. Thread-enheterna fortsätter bara att fungera om det finns en annan Thread-gränsrouter i närheten.

Det tar några minuter att installera Zigbee-programvaran och återställa en säkerhetskopia.
- Kommentar: Den delade beskrivningen ändrades sedan tidigare ögonblicksbild; måltexten sätts exakt lika med ägarens svenska text.

### `component::homeassistant_yellow::options::step::uninstall_addon::description`

- Engelska: Disabling multiprotocol support will revert your {hardware_name}'s radio back to Zigbee-only firmware and will disable Thread support provided by the {hardware_name}. Your Thread devices will continue working only if you have another Thread border router nearby.

It will take a few minutes to install the Zigbee firmware and restoring a backup.
- Före: Inaktivering av multiprotokollstöd återställer radion i {hardware_name} till enbart Zigbee-firmware och inaktiverar Thread-stödet som tillhandahålls av {hardware_name}. Dina Thread-enheter kommer endast att fortsätta fungera om du har en annan Thread-gränsrouter i närheten.

Det tar några minuter att installera Zigbee-firmware och återställa en säkerhetskopia.
- Efter: Om du inaktiverar stöd för multiprotokoll återställs {hardware_name}-radion till fast programvara som bara stöder Zigbee. Thread-stödet från {hardware_name} inaktiveras också. Thread-enheterna fortsätter bara att fungera om det finns en annan Thread-gränsrouter i närheten.

Det tar några minuter att installera Zigbee-programvaran och återställa en säkerhetskopia.
- Kommentar: Den delade beskrivningen ändrades sedan tidigare ögonblicksbild; måltexten sätts exakt lika med ägarens svenska text.

## Saknad källtext / uppföljning

Följande Lokalise-poster saknar motsvarande aktiv källväg i den kontrollerade HA Core-snapshoten. De var redan rapporterade; texterna har inte gissats om.

- `component::tractive::entity::sensor::activity::state::low` — Lokalise-mål: Låg
- `component::tractive::entity::sensor::sleep::state::low` — Lokalise-mål: Låg
- `component::home_plus_control::issues::move_to_netatmo::description` — Lokalise-mål: Home Assistant har informerats om att plattformen som Legrand Home+ Control-integrationen använder, kommer att stängas ner under december månad. 

När det sker betyder det att denna integration inte längre kommer att fungera. Vi rekommenderar att du tar bort denna integration och byter till [Netatmo]({url})-integrationen, som kan användas som en ersättning för att styra dina Legrand Home+ Control-enheter.
- `component::home_plus_control::issues::move_to_netatmo::title` — Lokalise-mål: Avveckling av Legrand Home+ Control
- `component::vodafone_station::config::abort::reauth_successful` — Lokalise-mål: Återautentisering lyckades
- `component::vodafone_station::config::step::reauth_confirm::description` — Lokalise-mål: Ange rätt lösenord för värd: {host}
- `component::airnow::options::step::init::data::radius` — Lokalise-mål: Stationsradie (engelska mil)
- `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::configure_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::install_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::start_flasher_addon::description` — Lokalise-mål: Firmware för Zigbee håller nu på att installeras. Detta tar några minuter.
- `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::start_flasher_addon::title` — Lokalise-mål: Installerar firmware
- `component::homeassistant_sky_connect::options::step::configure_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_sky_connect::options::step::install_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_sky_connect::options::step::start_flasher_addon::description` — Lokalise-mål: Firmware för Zigbee håller nu på att installeras. Detta tar några minuter.
- `component::homeassistant_sky_connect::options::step::start_flasher_addon::title` — Lokalise-mål: Installerar firmware
- `component::homeassistant_yellow::options::step::configure_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_yellow::options::step::install_flasher_addon::title` — Lokalise-mål: Installationen av tillägget Silicon Labs Flasher har startat
- `component::homeassistant_yellow::options::step::start_flasher_addon::description` — Lokalise-mål: Firmware för Zigbee håller nu på att installeras. Detta tar några minuter.
- `component::homeassistant_yellow::options::step::start_flasher_addon::title` — Lokalise-mål: Installerar firmware

## Osäker terminologi

Nextcloud-fälten `sma_avail_mem`, `sma_num_seg` och `sma_seg_size` behåller förkortningen SMA eftersom varken komponentens strängresurser eller serverinfo-underlaget här anger vad förkortningen står för. De tillgängliga värdenas betydelse är tydlig; uttydningen av SMA behöver verifieras mot Nextcloud/PHP-källan.

WattTime-namnen kontrollerades mot [WattTimes signaldefinitioner](https://watttime.org/data-science/data-signals/) och [Home Assistants integrationsbeskrivning](https://www.home-assistant.io/integrations/watttime/). MOER är marginalutsläpp vid ändrad belastning; Relative Marginal Emissions Intensity är ett procentvärde relativt de lägsta och högsta MOER-värdena i den jämförelseperiod som dokumentationen anger.

## Underlag

- `2026-11-30-reviewed-core-gap-0141-position-17438-17557-manifest.json` — alla 120 poster och status.
- `...-changes.json`, `...-readback.json`, `...-references.json` och `...-source-absent.json` — rättelser, API-återläsning, referenser och saknade källvägar.
- `...-qa.json` — omfattning och valideringsresultat.
