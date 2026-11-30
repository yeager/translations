# Home Assistant Core, batch 211

Granskad omfattning: Lokalise-position 25 838–25 957 (120 nycklar), av totalt 77 854. Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Alla 120 nycklar fick ett granskningsbeslut. 28 översättningar sparades i Lokalise och API-lästes tillbaka; 2 av dem rättar tidigare rapporterade strängar retroaktivt. Granskningsflaggorna ändrades inte.

## Kontrollomfattning

- 91 poster matchar aktuell källtext; 87 var tidigare orapporterade.
- Alla 23 referenskopplingar matchar live på engelska och svenska, över 6 ägare.
- 6 historiska källvägar saknas i aktuell Core. 3 har exakta källtextkandidater i aktuell Core och 2 kandidat(er) verifierades mot live-översättningen. Övriga kräver uppföljning.
- 0 platshållarmissar, 0 tomma mål och 0 pluralnycklar i batchen.
- Home Assistant-TMX uppdaterad med 29 återlästa översättningar (28 i batchen och en retroaktiv IronOS-rättelse); validering godkänd: 64 467 enheter, SHA-256 `ece2064f0651956569f65962a94cb0068185d9ed1eafdc4b4eeb6c9bed997247`. Alla 29 segment stämmer med API-återläsningen. Verktygens TMX-tester: 17/17 godkända.
- `svlang check` rapporterade inga skrivregelavvikelser eller anglicismer; dess sällsynthetsvarningar gäller främst namn, kod och platshållare och bedömdes manuellt. Hunspell-varningar för ThinQ, GPIO och kodidentifierare bedömdes som namn/kod, inte felstavningar.

## Ändringar sparade i Lokalise

| Position | Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---:|---|---|---|---|
| 25839 | `component::lg_thinq::config::error::token_unauthorized` | Token är ogiltig eller obehörig. | Tokenen är ogiltig eller saknar behörighet. | Rättar artikel och återger både invalid och unauthorized idiomatiskt. |
| 25842 | `component::lg_thinq::config::step::user::description` | Ange en ThinQ [PAT(Personlig åtkomsttoken)]({pat_url}) som skapats med ditt LG ThinQ-konto. | Ange en [PAT (personlig åtkomsttoken)]({pat_url}) för ditt LG ThinQ-konto. | Rättar mellanslag i förkortningsförklaringen och gör meningen idiomatisk. |
| 25858 | `component::google_photos::exceptions::missing_upload_permission::message` | Home Assistant fick inte tillstånd att ladda upp till Google Foto | Home Assistant fick inte behörighet att ladda upp till Google Foto. | Behörighet är den etablerade termen för granted permission. |
| 25859 | `component::google_photos::exceptions::no_access_to_path::message` | Kan inte läsa {filename}, ingen åtkomst till sökväg; `allowlist_external_dirs` kan behöva justeras i `configuration.yaml` | Det går inte att läsa {filename} eftersom Home Assistant saknar åtkomst till sökvägen. Justera vid behov `allowlist_external_dirs` i `configuration.yaml`. | Gör felorsaken och möjliga åtgärden begripliga på svenska. |
| 25874 | `component::intellifire::config::step::pick_cloud_device::description` | Välj eldstad efter serienummer: | Välj en eldstad med hjälp av serienumret. | Korrigerar den onaturliga konstruktionen och överflödigt kolon. |
| 25875 | `component::intellifire::config::step::pick_cloud_device::title` | Konfigurera eldstad | Konfigurera eldstaden | Bestämd form passar när användaren väljer den upptäckta enheten. |
| 25884 | `component::opentherm_gw::entity::binary_sensor::cooling::name` | Kyler | Kylning | Detta är en funktion/statusetikett, inte verbet ”kyler”. |
| 25888 | `component::opentherm_gw::entity::binary_sensor::gas_fault::name` | Fel på gas | Gasfel | Sammansatt svensk term. |
| 25889 | `component::opentherm_gw::entity::binary_sensor::gpio_state_n::name` | GPIO {gpio_id} tillstånd | Tillstånd för GPIO {gpio_id} | Sätter den svenska huvudtermen före beteckningen. |
| 25897 | `component::opentherm_gw::entity::binary_sensor::override_high_byte::name` | Åsidosätt hög byte | Åsidosättning i högbyte | OpenTherm Gateway-dokumentationen beskriver inställningen som override in high byte. |
| 25900 | `component::opentherm_gw::entity::binary_sensor::service_required::name` | Service krävs | Service behövs | Formulerar servicestatusen naturligt på svenska. |
| 25928 | `component::opentherm_gw::entity::binary_sensor::water_overtemperature::name` | Vatten övertemperatur | Övertemperatur i vattnet | Rättar svensk ordföljd. |
| 25929 | `component::opentherm_gw::entity::sensor::central_heating_pressure::name` | Vattentryck för centralvärme | Tryck i centralvärmesystemet | Mäter centralvärmekretsens vattentryck; den tidigare formuleringen är tvetydig. |
| 25932 | `component::opentherm_gw::entity::sensor::central_heating_temperature_n::name` | Centralvärme {circuit_number} vattentemperatur | Vattentemperatur i centralvärmekrets {circuit_number} | Rättar ordföljd och gör kretsnumrets koppling tydlig. |
| 25934 | `component::opentherm_gw::entity::sensor::control_setpoint_n::name` | Börvärde för styrning {circuit_number} | Börvärde för styrning (krets {circuit_number}) | Bevarar begreppet börvärde och anger vilken värmekrets det gäller. |
| 25936 | `component::opentherm_gw::entity::sensor::exhaust_temperature::name` | Fråntemperatur | Rökgastemperatur | I pannkontext avser exhaust temperaturen i rökgaserna. |
| 25937 | `component::opentherm_gw::entity::sensor::firmware_build::name` | Firmware-build | Byggversion för fast programvara | Använder svensk term för firmware. |
| 25938 | `component::opentherm_gw::entity::sensor::firmware_version::name` | Firmware-version | Version av fast programvara | Använder svensk term för firmware. |
| 25939 | `component::opentherm_gw::entity::sensor::gpio_mode_n::name` | GPIO {gpio_id} läge | Läge för GPIO {gpio_id} | Sätter den svenska huvudtermen före beteckningen. |
| 25940 | `component::opentherm_gw::entity::sensor::hot_water_burner_hours::name` | Drifttid för varmvattenpanna | Drifttid för varmvattenbrännaren | Avser brännarens gångtid vid varmvattenproduktion, inte en varmvattenpanna. |
| 25941 | `component::opentherm_gw::entity::sensor::hot_water_burner_starts::name` | Antal starter för varmvattenpanna | Antal starter för varmvattenbrännaren | Avser brännarens starter vid varmvattenproduktion. |
| 25942 | `component::opentherm_gw::entity::sensor::hot_water_flow_rate::name` | Flödeshastighet för varmvatten | Flöde för tappvarmvatten | Kortare och mer idiomatisk sensorbenämning. |
| 25947 | `component::opentherm_gw::entity::sensor::hot_water_temperature_n::name` | Varmvatten {circuit_number} temperatur | Temperatur för varmvattenkrets {circuit_number} | Rättar ordföljd och gör kretsnumrets koppling tydlig. |
| 25948 | `component::opentherm_gw::entity::sensor::led_mode_n::name` | Lysdiod {led_id} läge | LED-läge {led_id} | Använder etablerad svensk förkortning och rätt ordföljd. |
| 25952 | `component::opentherm_gw::entity::sensor::max_central_heating_setpoint_lower::name` | Maximalt börvärde för centralvärme nedre gräns | Nedre gräns för högsta börvärde för centralvärme | Rättar ordningen för gräns och börvärde. |
| 25953 | `component::opentherm_gw::entity::sensor::max_central_heating_setpoint_upper::name` | Maximal börvärde för centralvärme övre gräns | Övre gräns för högsta börvärde för centralvärme | Rättar grammatiken och anger gränsens relation. |
| 25954 | `component::opentherm_gw::entity::sensor::max_hot_water_setpoint_lower::name` | Maximalt börvärde för varmvatten nedre gräns | Nedre gräns för högsta börvärde för varmvatten | Rättar ordningen för gräns och börvärde. |
| 25955 | `component::opentherm_gw::entity::sensor::max_hot_water_setpoint_upper::name` | Maximalt börvärde för varmvatten övre gräns | Övre gräns för högsta börvärde för varmvatten | Rättar grammatiken och anger gränsens relation. |

En ytterligare retroaktiv ändring utanför positionsintervallet sparades när den kanoniska TMX-filen jämfördes med Lokalise: `component::iron_os::config::step::bluetooth_confirm::description`. Två oavsiktliga mellanslag togs bort så att Markdown-radbrytningen fungerar; ändringen är API-läst tillbaka och finns i `*-retroactive-readback.json`.

## Uppföljning

- Position 25838, `component::lg_thinq::config::abort::already_in_progress`: motsvarighet verifierad live via `common::config_flow::abort::already_in_progress`; den historiska nyckeln finns inte i nuvarande källa.
- Position 25852, `component::html5::issues::deprecated_yaml_import_issue::description`: saknar verifierad aktuell motsvarighet. Exakta källkandidater: inga. Ändrades inte.
- Position 25853, `component::html5::issues::deprecated_yaml_import_issue::title`: saknar verifierad aktuell motsvarighet. Exakta källkandidater: inga. Ändrades inte.
- Position 25855, `component::google_photos::exceptions::filename_does_not_exist::message`: saknar verifierad aktuell motsvarighet. Exakta källkandidater: inga. Ändrades inte.
- Position 25857, `component::google_photos::exceptions::integration_not_found::message`: saknar verifierad aktuell motsvarighet. Exakta källkandidater: `component::blink::exceptions::integration_not_found::message`. Ändrades inte.
- Position 25860, `component::google_photos::exceptions::not_loaded::message`: motsvarighet verifierad live via `component::blink::exceptions::not_loaded::message`; den historiska nyckeln finns inte i nuvarande källa.

DHW-systemtypens tillstånd `Instantaneous or unspecified` och `Storage tank` behölls: OpenTherm-etiketten är tekniskt tvetydig i denna integrationskontext och behöver verifieras innan en ändring.
