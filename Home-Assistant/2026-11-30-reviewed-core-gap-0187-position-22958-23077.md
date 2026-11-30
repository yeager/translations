# Home Assistant Core – batch 187 (Lokalise-positioner 22 958–23 077)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot Home Assistant Core-källan, tidigare rapporter, live-data från Lokalise och ägarsträngar. 78 värden matchar källtexten, 32 är referenser och 10 saknar källväg i den granskade revisionen. Alla 32 referenskanter matchar ägarens aktuella engelska och svenska värden. Samtliga källösa poster har redan rapportspår; inga nya saknade källvägar hittades. 15 rader hade äldre rapportspår och jämfördes på nytt.

31 ändringar sparades och lästes tillbaka via Lokalise API. 47 direkta strängar verifierades oförändrade och 32 referenser verifierades mot sina ägare. En tidigare uppdatering i samma intervall justerades efter terminologikontroll från ”Avimningsläge” till ”Avfrostningsläge”; API-läsningen verifierar slutvärdet. Tomma mål: 0; pluralformer: 0; platshållaravvikelser efter rättelser: 0. `svlang skrivregler --enable-interpunktion` godkände rättelserna.

## Sparade ändringar

### `component::teslemetry::entity::select::climate_state_seat_heater_rear_left::name`

- Engelska: Seat heater rear left
- Före: Sätesvärmare vänster bak
- Efter: Vänster bakre sätesvärmare
- Kommentar: Gör lägesangivelsen naturlig och konsekvent med ”vänster främre sätesvärmare” i föregående batch.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_rear_right::name`

- Engelska: Seat heater rear right
- Före: Sätesvärmare höger bak
- Efter: Höger bakre sätesvärmare
- Kommentar: Gör lägesangivelsen naturlig på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_right::name`

- Engelska: Seat heater front right
- Före: Sätesvärmare höger fram
- Efter: Höger främre sätesvärmare
- Kommentar: Gör lägesangivelsen naturlig och konsekvent med vänster sida.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_third_row_left::name`

- Engelska: Seat heater third row left
- Före: Sätesvärmare tredje raden vänster
- Efter: Vänster sätesvärmare på tredje raden
- Kommentar: Rättar ordföljden för att tydligt ange sittplatsen.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_third_row_right::name`

- Engelska: Seat heater third row right
- Före: Sätesvärmare tredje raden höger
- Efter: Höger sätesvärmare på tredje raden
- Kommentar: Rättar ordföljden för att tydligt ange sittplatsen.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::default_real_mode::state::autonomous`

- Engelska: Autonomous
- Före: Autonom
- Efter: Autonom drift
- Kommentar: Gör lägesalternativet begripligt och idiomatiskt i listan över driftlägen.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::default_real_mode::state::backup`

- Engelska: Backup
- Före: Säkerhetskopia
- Efter: Reservkraft
- Kommentar: ”Backup” syftar här på Powerwalls driftläge för reservkraft, inte en säkerhetskopia.
- Status: sparad och återläst via Lokalise API.

### `component::apsystems::entity::sensor::lifetime_production::name`

- Engelska: Total lifetime production
- Före: Total livstidsproduktion
- Efter: Total produktion under drifttiden
- Kommentar: Ersätter den oidiomatiska direktöversättningen ”livstidsproduktion” med tydlig svensk benämning.
- Status: sparad och återläst via Lokalise API.

### `component::apsystems::entity::sensor::lifetime_production_p1::name`

- Engelska: Lifetime production of P1
- Före: P1:s livstidsproduktion
- Efter: Produktion under drifttiden för P1
- Kommentar: Tydliggör att värdet gäller ackumulerad produktion för kanal P1.
- Status: sparad och återläst via Lokalise API.

### `component::apsystems::entity::sensor::lifetime_production_p2::name`

- Engelska: Lifetime production of P2
- Före: P2:s livstidsproduktion
- Efter: Produktion under drifttiden för P2
- Kommentar: Tydliggör att värdet gäller ackumulerad produktion för kanal P2.
- Status: sparad och återläst via Lokalise API.

### `component::reolink::entity::switch::pir_reduce_alarm::name`

- Engelska: PIR reduce false alarm
- Före: PIR minska falsklarm
- Efter: Minska antalet PIR-falsklarm
- Kommentar: Rättar den ogrammatiska ordningen och förtydligar funktionens effekt.
- Status: sparad och återläst via Lokalise API.

### `component::webmin::entity::sensor::disk_fs_ifree::name`

- Engelska: Disk free inodes {mountpoint}
- Före: Lediga disk-inoder {mountpoint}
- Efter: Lediga inoder i {mountpoint}
- Kommentar: Svensk ordföljd; använder facktermen inod utan onödigt bindestreck.
- Status: sparad och återläst via Lokalise API.

### `component::webmin::entity::sensor::disk_fs_itotal::name`

- Engelska: Disk total inodes {mountpoint}
- Före: Totala disk-inoder {mountpoint}
- Efter: Totalt antal inoder i {mountpoint}
- Kommentar: Gör sensorns mängd tydlig och använder naturlig svensk ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::webmin::entity::sensor::disk_fs_iused::name`

- Engelska: Disk used inodes {mountpoint}
- Före: Använda disk-inoder {mountpoint}
- Efter: Använda inoder i {mountpoint}
- Kommentar: Svensk ordföljd; använder facktermen inod utan onödigt bindestreck.
- Status: sparad och återläst via Lokalise API.

### `component::webmin::entity::sensor::disk_fs_iused_percent::name`

- Engelska: Disk inode usage {mountpoint}
- Före: Disk-inodanvändning {mountpoint}
- Efter: Användning av inoder i {mountpoint}
- Kommentar: Rättar det oidiomatiska sammansatta uttrycket och behåller procentinnebörden.
- Status: sparad och återläst via Lokalise API.

### `component::reolink::entity::sensor::battery_state::state::chargecomplete`

- Engelska: Charge complete
- Före: Laddning färdig
- Efter: Laddningen är klar
- Kommentar: Idiomatisk svensk statusformulering.
- Status: sparad och återläst via Lokalise API.

### `component::tesla_wall_connector::entity::sensor::mcu_temp_c::name`

- Engelska: MCU temperature
- Före: MCU temperatur
- Efter: MCU-temperatur
- Kommentar: Sätter ut bindestreck mellan initialförkortning och svenskt sammansatt ord.
- Status: sparad och återläst via Lokalise API.

### `component::tesla_wall_connector::entity::sensor::pcba_temp_c::name`

- Engelska: PCB temperature
- Före: PCB temperatur
- Efter: PCB-temperatur
- Kommentar: Sätter ut bindestreck mellan initialförkortning och svenskt sammansatt ord.
- Status: sparad och återläst via Lokalise API.

### `component::tesla_wall_connector::entity::sensor::status::state::negotiating`

- Engelska: Negotiating connection
- Före: Förhandling om anslutning
- Efter: Förhandlar om anslutning
- Kommentar: Översätter statusen som en pågående handling i stället för ett abstrakt substantiv.
- Status: sparad och återläst via Lokalise API.

### `component::azure_data_explorer::config::step::user::data::authority_id`

- Engelska: Authority ID
- Före: Klientorganisations-ID
- Efter: ID för klientorganisation
- Kommentar: Beskrivningen i källan anger att detta är Directory (tenant) ID; förtydligar fältets innebörd.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::switch::climate_state_auto_seat_climate_left::name`

- Engelska: Auto seat climate left
- Före: Automatisk sätesklimat vänster
- Efter: Automatisk klimatreglering för vänster säte
- Kommentar: Förtydligar att växeln styr automatisk klimatreglering för det angivna sätet.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::switch::climate_state_auto_seat_climate_right::name`

- Engelska: Auto seat climate right
- Före: Automatisk sätesklimat höger
- Efter: Automatisk klimatreglering för höger säte
- Kommentar: Förtydligar att växeln styr automatisk klimatreglering för det angivna sätet.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::switch::climate_state_defrost_mode::name`

- Engelska: Defrost
- Före: Avfrostning
- Efter: Avfrostningsläge
- Kommentar: Använder etablerad svensk bilterminologi och anger att den här växeln slår på avfrostningsläget.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::switch::user_settings_storm_mode_enabled::name`

- Engelska: Storm watch
- Före: Stormvakt
- Efter: Stormberedskap
- Kommentar: Återger Teslas energilägesfunktion tydligt på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::switch::vehicle_state_valet_mode::name`

- Engelska: Valet mode
- Före: Läge för betjänt
- Efter: Parkeringsserviceläge
- Kommentar: Undviker den missvisande bokstavliga översättningen ”läge för betjänt”.
- Status: sparad och återläst via Lokalise API.

### `component::switchbot::config::abort::api_error`

- Engelska: Could not communicate with the SwitchBot cloud API.
- Före: Fel vid kommunikation med SwitchBot API: {error_detail}
- Efter: Det gick inte att kommunicera med SwitchBot-molnets API.
- Kommentar: Tar bort den felaktiga platshållaren {error_detail}, som saknas i aktuell källtext, och översätter hela källmeningen.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::lock::charge_state_charge_port_latch::name`

- Engelska: Charge cable lock
- Före: Lås för laddningskabel
- Efter: Laddningskabelns lås
- Kommentar: Gör det tydligare att det är låsmekanismen för laddningskabeln.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::backup_capable::name`

- Engelska: Backup capable
- Före: Kan säkerhetskopieras
- Efter: Kan ge reservkraft
- Kommentar: I energianläggningens kontext avser ”backup” reservkraft, inte säkerhetskopiering.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::climate_state_cabin_overheat_protection_actively_cooling::name`

- Engelska: Cabin overheat protection active
- Före: Skydd mot överhettning i kupén aktiv
- Efter: Överhettningsskyddet i kupén är aktivt
- Kommentar: Rättar kongruens och gör sensorstatusen till en fullständig svensk fras.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::components_grid_services_enabled::name`

- Engelska: Grid services enabled
- Före: Grid-tjänster aktiverade
- Efter: Stödtjänster för elnätet aktiverade
- Kommentar: Översätter ”grid services” till etablerat svenskt energibegrepp.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::grid_services_active::name`

- Engelska: Grid services active
- Före: Elnätstjänster aktiva
- Efter: Stödtjänster för elnätet aktiva
- Kommentar: Använder samma svenska energiterminologi som närliggande sträng.
- Status: sparad och återläst via Lokalise API.

## Referenser

Alla 32 referenskanter kontrollerades live. Ägarnyckel, mål, värden och matchningsresultat finns i `2026-11-30-reviewed-core-gap-0187-position-22958-23077-references.json`.

## Källvägar som saknas i aktuell Core-revision

De 10 posterna är tidigare dokumenterade som saknade i aktuell källrevision. Fullständiga nycklar och rapporthänvisningar finns i `2026-11-30-reviewed-core-gap-0187-position-22958-23077-source-absent.json`; ingen historisk uppföljning har hoppats över.

## Uppdatering av Hunspell-sv

Hunspell saknade det svenska IT-ordet *inod* och böjningsformerna trots att några relaterade sammansättningar redan fanns. Både standard- och utökat lexikon har nu uppdaterats med böjningsformer och regressionstermer i [yeager/hunspell-sv](https://github.com/yeager/hunspell-sv/commit/a40f8ec). Åtta former godkänns i båda lexikonen; 21 enhetstester passerade. Återstående Hunspell-markeringar gäller `mountpoint`-platshållare och initialförkortningen MCU i ett sammansatt ord.

## Home Assistant-minne

Kanonisk TMX uppdaterades med 110 live-verifierade strängar, referenser och metadata. Den innehåller 61 853 validerade enheter: 60 670 Lokalise-ID och 1 183 äldre enheter. Format- och innehållsvalideraren godkände filen. SHA-256: `417760431f7d886530d1cb2bfb4b8decaae234610b018ea19cd6ee5a596e9e5f`. Identiska kopior finns i `yeager/translations` och `yeager/swedish-tm`.

## Framsteg

Nästa position: **23 078**. Återstår enligt indexräkningen: **54 773 positioner**. Core-granskningen pågår.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
- [Teslemetry-integrationen](https://www.home-assistant.io/integrations/teslemetry)
- [Teslemetry: energilägen och export](https://teslemetry.com/docs/homey/devices/)
- [Teslas Storm Watch-beskrivning](https://www.tesla.com/support/energy/powerwall/mobile-app/storm-watch)
- [Svensk IT-term: inod](https://wiki.thern.io/t/inode)
