# Home Assistant Core – batch 194 (Lokalise-positioner 23 798–23 917)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 69 poster har direkt källmatchning, 42 är referenser och 9 saknar källväg i aktuell Core-revision. Alla referenser matchar sina ägares engelska och svenska värden. Samtliga 9 poster utan aktuell källväg hade tidigare rapportspår.

25 textändringar sparades via Lokalise API och lästes tillbaka. 49 direktmatchade svenska värden verifierades och lämnades oförändrade. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0.

Reviewed-flaggan lämnades orörd eftersom kontot saknar granskningsbehörighet (`review: 0`), vilket användaren bekräftade. Ingen begäran om flaggändring gjordes. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::matter::entity::event::button::state_attributes::event_type::state::long_press`

- Engelska: Held down
- Före: Lång tryckning
- Efter: Hålls nedtryckt
- Motivering: Återger knapphändelsen med naturlig svensk statusform.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::event::button::state_attributes::event_type::state::long_release`

- Engelska: Released after being held down
- Före: Långt uppsläpp
- Efter: Släppt efter lång tryckning
- Motivering: Förtydligar att knappen släpps efter en lång tryckning.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::event::button::state_attributes::event_type::state::short_release`

- Engelska: Released after being pressed
- Före: Kort uppsläpp
- Efter: Släppt efter tryckning
- Motivering: Rättar den oidiomatiska formen ”kort uppsläpp”.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::event::button::state_attributes::event_type::state::switch_latched`

- Engelska: Switch latched
- Före: Strömbrytare låst
- Efter: Strömbrytaren har slagit om
- Motivering: Återger händelsen från en vippande/låsande brytare; ”låst” antyder att den spärrats.
- Status: sparad och återläst via Lokalise API.

### `component::zha::device_automation::extra_fields::led_number`

- Engelska: LED number
- Före: LED-antal
- Efter: LED-nummer
- Motivering: Anger LED-lampans identifierande nummer, inte antalet LED-lampor.
- Status: sparad och återläst via Lokalise API.

### `component::dsmr_reader::issues::cannot_subscribe_mqtt_topic::description`

- Engelska: The DSMR Reader integration cannot subscribe to the MQTT topic: `{topic}`. Please check the configuration of the MQTT broker and the topic.
DSMR Reader needs to be running before starting this integration.
- Före: DSMR Reader-integrationen kan inte prenumerera på MQTT-ämnet: `{topic}`. Kontrollera konfigurationen av MQTT-brokern och ämnet.
DSMR Reader måste vara igång innan du startar den här integrationen.
- Efter: DSMR Reader-integrationen kan inte prenumerera på MQTT-ämnet `{topic}`. Kontrollera MQTT-brokerns konfiguration och ämnet.
DSMR Reader måste vara igång innan du startar integrationen.
- Motivering: Följer HA-termerna MQTT-ämne och MQTT-broker, tar bort den engelska brokermorfologin och gör instruktionen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::binary_sensor::water_freeze::name`

- Engelska: Water freeze
- Före: Vattenfrysning
- Efter: Risk för vattenfrysning
- Motivering: Återger WaterFreezeDetector och dess kalla/frysningsrelaterade funktion som ett begripligt sensornamn.
- Status: sparad och återläst via Lokalise API.

### `component::androidtv_remote::options::step::apps::data::app_icon`

- Engelska: Application icon
- Före: Applikationsikon
- Efter: Appikon
- Motivering: Använder den etablerade svenska kortformen app.
- Status: sparad och återläst via Lokalise API.

### `component::feedreader::issues::import_yaml_error_url_error::description`

- Engelska: Configuring the Feedreader using YAML is being removed but there was a connection error when trying to import the YAML configuration for `{url}`.

Please verify that the URL is reachable and accessible for Home Assistant and restart Home Assistant to try again or remove the Feedreader YAML configuration from your configuration.yaml file and continue to set up the integration manually.
- Före: Konfigurering av Feedreader med hjälp av YAML håller på att tas bort, men det uppstod ett anslutningsfel vid försök att importera YAML-konfigurationen för `{url}`.

Kontrollera att webbadressen är nåbar och åtkomlig för Home Assistant och starta om Home Assistant för att försöka igen, eller ta bort Feedreader YAML-konfigurationen från din configuration.yaml-fil och fortsätt att konfigurera integrationen manuellt.
- Efter: Konfigurering av Feedreader via YAML tas bort, men ett anslutningsfel uppstod när YAML-konfigurationen för `{url}` skulle importeras.

Kontrollera att Home Assistant kan nå webbadressen. Starta sedan om Home Assistant och försök igen, eller ta bort Feedreader-konfigurationen från filen configuration.yaml och konfigurera integrationen manuellt.
- Motivering: Tar bort den redundanta formuleringen ”nåbar och åtkomlig” och delar upp instruktionen tydligare.
- Status: sparad och återläst via Lokalise API.

### `component::motionblinds_ble::options::step::init::description`

- Engelska: The default disconnect time is 15 seconds, adjustable using the slider below. You may want to adjust this if you have larger blinds or other specific needs. You can also enable a permanent connection to the motor, which disables the disconnect time and automatically reconnects when the motor is disconnected for any reason.
**WARNING**: Changing any of the below options may significantly reduce battery life of your motor!
- Före: Standardtiden för bortkoppling är 15 sekunder, men kan justeras med reglaget nedan. Du kanske vill justera detta om du har större persienner eller andra specifika behov. Du kan också aktivera en permanent anslutning till motorn, vilket inaktiverar frånkopplingstiden och automatiskt återansluter när motorn kopplas bort av någon anledning.
**VARNING**: Om du ändrar något av nedanstående alternativ kan batteritiden för din motor minska avsevärt!
- Efter: Frånkopplingstiden är som standard 15 sekunder och kan ändras med reglaget nedan. Anpassa tiden efter persiennernas storlek och dina behov. Du kan också låta motorn vara permanent ansluten. Då används ingen frånkopplingstid, och motorn återansluts automatiskt om anslutningen bryts.
**VARNING**: Om du ändrar något av alternativen nedan kan motorns batteritid minska avsevärt!
- Motivering: Förtydligar sambandet mellan permanent anslutning, frånkopplingstid och automatisk återanslutning.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::exceptions::invalid_config_entry::message`

- Engelska: Invalid config entry provided. Got {config_entry_id}
- Före: Ogiltig konfigurationspost har angetts. Fick {config_entry_id}
- Efter: Ogiltig konfigurationspost. ID: {config_entry_id}
- Motivering: Rättar den oidiomatiska maskinöversättningsfrasen ”Fick {id}”.
- Status: sparad och återläst via Lokalise API.

### `component::seventeentrack::exceptions::unloaded_config_entry::message`

- Engelska: Invalid config entry provided. {config_entry_id} is not loaded.
- Före: Ogiltig konfigurationspost har angetts. {config_entry_id} är inte inläst.
- Efter: Ogiltig konfigurationspost. {config_entry_id} har inte lästs in.
- Motivering: Rättar den oidiomatiska frasen ”är inte inläst” för en konfigurationspost.
- Status: sparad och återläst via Lokalise API.

### `component::fronius::entity::sensor::power_battery_charge::name`

- Engelska: Power battery charge
- Före: Batteriladdning
- Efter: Batteriets laddningseffekt
- Motivering: Sensorn mäter effekt i watt, inte laddningsmängd.
- Status: sparad och återläst via Lokalise API.

### `component::fronius::entity::sensor::power_battery_discharge::name`

- Engelska: Power battery discharge
- Före: Batteriurladdning
- Efter: Batteriets urladdningseffekt
- Motivering: Sensorn mäter effekt i watt, inte urladdningsmängd.
- Status: sparad och återläst via Lokalise API.

### `component::fronius::entity::sensor::power_grid_export::name`

- Engelska: Power grid export
- Före: Elnätsexport
- Efter: Effekt som matas ut på elnätet
- Motivering: Gör tydligt att mätvärdet är momentan effekt som exporteras till elnätet.
- Status: sparad och återläst via Lokalise API.

### `component::fronius::entity::sensor::power_grid_import::name`

- Engelska: Power grid import
- Före: Elnätsimport
- Efter: Effekt som hämtas från elnätet
- Motivering: Gör tydligt att mätvärdet är momentan effekt som importeras från elnätet.
- Status: sparad och återläst via Lokalise API.

### `component::fritzbox::entity::climate::thermostat::state_attributes::preset_mode::state::holiday`

- Engelska: Holiday
- Före: Semester
- Efter: Semesterläge
- Motivering: Gör klimatterminalens preset tydligt i sitt tillståndssammanhang.
- Status: sparad och återläst via Lokalise API.

### `component::fritzbox::entity::climate::thermostat::state_attributes::preset_mode::state::summer`

- Engelska: Summer
- Före: Sommar
- Efter: Sommarläge
- Motivering: Gör klimatterminalens preset tydligt i sitt tillståndssammanhang.
- Status: sparad och återläst via Lokalise API.

### `component::fritzbox::exceptions::change_hvac_while_active_mode::message`

- Engelska: Can't change HVAC mode while holiday or summer mode is active on the device.
- Före: Det går inte att ändra HVAC-läge medan semester- eller sommarläge är aktivt på enheten.
- Efter: Det går inte att ändra klimatläget medan semester- eller sommarläget är aktivt på enheten.
- Motivering: Översätter HVAC-läge till Home Assistants svenska klimatterminologi och rättar bestämd form.
- Status: sparad och återläst via Lokalise API.

### `component::fritzbox::exceptions::change_preset_while_active_mode::message`

- Engelska: Can't change preset while holiday or summer mode is active on the device.
- Före: Det går inte att ändra förinställning medan semester- eller sommarläge är aktivt på enheten.
- Efter: Det går inte att ändra den förinställda klimatinställningen medan semester- eller sommarläget är aktivt på enheten.
- Motivering: Förtydligar att preset gäller en klimatinställning och rättar den engelskpåverkade konstruktionen.
- Status: sparad och återläst via Lokalise API.

### `component::opentherm_gw::services::send_transparent_command::name`

- Engelska: Send transparent command
- Före: Skicka transparent kommando
- Efter: Skicka kommando via transparent gränssnitt
- Motivering: Gör tjänstens namn begripligt på svenska och bevarar innebörden transparent gränssnitt.
- Status: sparad och återläst via Lokalise API.

### `component::motionblinds_ble::entity::sensor::connection::state::disconnecting`

- Engelska: Disconnecting
- Före: Kopplar ner
- Efter: Kopplar från
- Motivering: Använder idiomatisk svensk statusform.
- Status: sparad och återläst via Lokalise API.

### `component::jewish_calendar::entity::sensor::hebrew_date::state_attributes::hebrew_day::name`

- Engelska: Hebrew day
- Före: Hebreiska dagen
- Efter: Dag i den hebreiska kalendern
- Motivering: Rättar den oidiomatiska bestämda formen ”Hebreiska dagen”.
- Status: sparad och återläst via Lokalise API.

### `component::jewish_calendar::entity::sensor::hebrew_date::state_attributes::hebrew_year::name`

- Engelska: Hebrew year
- Före: Hebreiska året
- Efter: År i den hebreiska kalendern
- Motivering: Rättar den oidiomatiska bestämda formen ”Hebreiska året”.
- Status: sparad och återläst via Lokalise API.

### `component::fully_kiosk::entity::notify::overlay_message::name`

- Engelska: Overlay message
- Före: Överlagrad avisering
- Efter: Meddelande ovanpå skärmen
- Motivering: Beskriver Fully Kiosks setOverlayMessage-funktion utan att kalla meddelandet en avisering.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

49 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0194-position-23798-23917-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 42 referenser kontrollerades live mot ägarposterna; engelska och svenska matchade. Fullständiga data finns i `2026-11-30-reviewed-core-gap-0194-position-23798-23917-references.json`. De 9 nycklar som saknar aktuell källväg behöll sina svenska värden och dokumenteras i TMX som `source-path-follow-up`. Samtliga hade historiska rapportspår. Se `2026-11-30-reviewed-core-gap-0194-position-23798-23917-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell flaggade endast namn/tekniska beteckningar och etablerade sammansättningar; inga vanliga svenska felstavningar hittades. Fronius-strängarna granskades mot wattbaserade sensorer; Matter-strängarna mot Matter event- och enhetskällor; MQTT-termen följer HA:s termminne.

## Home Assistant-minne

Kanonisk TMX uppdaterades med alla 120 granskade poster, inklusive korrigeringar av äldre källvägsuppföljningar. Den innehåller **62,627 enheter** (61,444 Lokalise-ID och 1,183 äldre källnycklar). Provenancevalidering godkändes. SHA-256: `f06a7cbdbd82d80f9bfbb296bac4b5cfcb8d270d11599f32917eb0ddaf4a31ee`.

## Framsteg

Nästa position: **23,918**. Återstår av indexets 77,854 nycklar: **53,937**.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Matter event och binärsensor](https://github.com/home-assistant/core/tree/{rev}/homeassistant/components/matter)
- [Fronius-sensorer](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/fronius/sensor.py)
- [MQTT-terminologi och DSMR Reader-källa](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/dsmr_reader/strings.json)
- [Fully Kiosk-notisentiteter](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/fully_kiosk/notify.py)
