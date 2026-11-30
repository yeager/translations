# Home Assistant Core: radgranskning 17558–17677

Granskningen omfattar alla 120 poster i positionerna 17558–17677. Lokalise-värden hämtades via API och kontrollerades mot HA Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Alla poster dokumenteras i manifestet och den kanoniska TMX-filen.

## Täckning och verifiering

- 22 poster har direktmatchning mot aktuell källtext; 21 granskades för första gången och 1 tidigare granskad post verifierades på nytt.
- 16 poster är referenser. Alla engelska och svenska värden matchar sina 11 ägare.
- 82 poster saknar aktiv källväg i den aktuella källsnapshoten. Alla 82 är redan felrapporterade och står kvar som uppföljningar i manifestet. De omfattar framför allt template-selector-klasser och en äldre OPower-inloggningsnyckel.
- 7 rättelser sparades i Lokalise och lästes tillbaka via API.
- Platshållare: 120/120 matchar. Tomma mål: 0. Pluralnycklar: 0.
- `svlang` skrivregler och anglicismkontroll gav inga fynd. Båda Hunspell-ordböckerna godkänner ändringarna när platshållare hanteras som variabler.
- TMX validerar med 57 202 poster, varav 56 019 har Lokalise-ID. Batchen lade till eller ersatte 120 enheter.

## Sparade ändringar

### `component::tellduslive::entity::sensor::wind_average::name`

- Engelska: Wind average
- Före: Genomsnittlig vind
- Efter: Genomsnittlig vindhastighet
- Kommentar: Sensorvärdet är vindhastighet i meter per sekund, inte en genomsnittlig vind i allmänhet.

### `component::template::config::step::user::description`

- Engelska: This helper allows you to create helper entities that define their state using a template. What kind of template would you like to create?
- Före: Den här hjälparen låter dig skapa hjälpentiteter som bestämmer sitt tillstånd genom en mall.
- Efter: Den här hjälparen låter dig skapa entiteter vars tillstånd bestäms av en mall. Vilken typ av mall vill du skapa?
- Kommentar: Den befintliga översättningen utelämnar frågan i källtexten och använder en onaturlig sammansättning.

### `component::template::config::step::user::title`

- Engelska: Template helper
- Före: Mall-hjälpare
- Efter: Mallhjälpare
- Kommentar: Svensk sammansättning utan onödig bindestreck.

### `component::mill::entity::sensor::estimated_co2::name`

- Engelska: Estimated CO2
- Före: Beräknad CO2
- Efter: Uppskattad CO₂-halt
- Kommentar: Enheten är ppm och avser uppskattad koldioxidhalt, inte en utsläppsmängd.

### `component::zha::config::abort::wrong_firmware_installed`

- Engelska: Your device is running the wrong firmware and cannot be used with ZHA until the correct firmware is installed. [A repair has been created]({repair_url}) with more information and instructions for how to fix this.
- Före: Din enhet kör fel firmware och kan inte användas med ZHA förrän rätt firmware har installerats. [En reparation har skapats]({repair_url}) med mer information och instruktioner för hur du åtgärdar detta.
- Efter: Enhetens fasta programvara är felaktig och den kan inte användas med ZHA förrän rätt programvara har installerats. [En reparation har skapats]({repair_url}) med mer information och instruktioner om hur du åtgärdar det här.
- Kommentar: Ersätter firmware med svensk term och gör satsen naturligare; Home Assistant-reparationslänken och dess platshållare bevaras.

### `component::zha::issues::wrong_silabs_firmware_installed_nabucasa::description`

- Engelska: Your Zigbee adapter is currently in an incorrect state: {firmware_type}.

The device may have Thread or multiprotocol firmware installed, or it may be stuck in the bootloader. To resolve this, try to unplug the adapter temporarily.

If the issue persists and you need to install Zigbee firmware:
 - Go to Settings > System > Hardware, select the device and select Configure.
 - Select the 'Migrate Zigbee to a new adapter' option and follow the instructions.
- Före: Din Zigbee-adapter befinner sig för närvarande i ett felaktigt läge: {firmware_type}.

Enheten kan ha firmware för Thread eller multiprotokoll installerad, eller så kan den ha fastnat i boot-loadern. För att lösa detta kan du prova att koppla ur adaptern tillfälligt.

Om problemet kvarstår och du behöver installera Zigbee-firmware:
 - Gå till Inställningar > System > Hårdvara, välj enheten och välj Konfigurera.
 - Välj alternativet ”Migrera Zigbee till en ny adapter” och följ anvisningarna.
- Efter: Zigbee-adaptern är för närvarande i ett felaktigt läge: {firmware_type}.

Enheten kan ha fast programvara för Thread eller multiprotokoll installerad, eller ha fastnat i starthanteraren. Prova att koppla bort adaptern en stund för att lösa problemet.

Om problemet kvarstår och du behöver installera fast programvara för Zigbee:
 - Gå till Inställningar > System > Hårdvara, välj enheten och välj Konfigurera.
 - Välj alternativet ”Flytta Zigbee till en ny adapter” och följ anvisningarna.
- Kommentar: Använder svenska termer för firmware och bootloader, bevarar firmware_type och bibehåller båda installationsstegen.

### `component::zha::issues::wrong_silabs_firmware_installed_other::description`

- Engelska: Your Zigbee adapter is currently in an incorrect state: {firmware_type}.

The device may have Thread or multiprotocol firmware installed, or it may be stuck in the bootloader. To resolve this, try to unplug the adapter temporarily.

If the issue persists and you need to install Zigbee firmware, follow your Zigbee adapter manufacturer's instructions for how to do this.
- Före: Din Zigbee-adapter befinner sig för närvarande i ett felaktigt läge: {firmware_type}.

Enheten kan ha firmware för Thread eller multiprotokoll installerad, eller så kan den ha fastnat i boot-loadern. För att lösa detta kan du prova att koppla ur adaptern tillfälligt.

Om problemet kvarstår och du behöver installera Zigbee-firmware, följ tillverkarens anvisningar för din Zigbee-adapter för att göra detta.
- Efter: Zigbee-adaptern är för närvarande i ett felaktigt läge: {firmware_type}.

Enheten kan ha fast programvara för Thread eller multiprotokoll installerad, eller ha fastnat i starthanteraren. Prova att koppla bort adaptern en stund för att lösa problemet.

Om problemet kvarstår och du behöver installera fast programvara för Zigbee, följer du anvisningarna från tillverkaren av Zigbee-adaptern.
- Kommentar: Använder svenska termer för firmware och bootloader; sista meningen anger tydligt vems instruktioner som ska följas.

## Saknad källtext / uppföljning

Alla följande rader har tidigare rapporterats som utan aktiv källväg. De står kvar i uppföljningslistan; ingen källa eller översättning har gissats fram.

- `component::template::selector::sensor_device_class::options::apparent_power` — Lokalise-mål: Skenbar effekt
- `component::template::selector::sensor_device_class::options::aqi` — Lokalise-mål: Luftkvalitetsindex
- `component::template::selector::sensor_device_class::options::atmospheric_pressure` — Lokalise-mål: Lufttryck
- `component::template::selector::sensor_device_class::options::battery` — Lokalise-mål: Batteri
- `component::template::selector::sensor_device_class::options::carbon_dioxide` — Lokalise-mål: Koldioxid
- `component::template::selector::sensor_device_class::options::carbon_monoxide` — Lokalise-mål: Kolmonoxid
- `component::template::selector::sensor_device_class::options::current` — Lokalise-mål: Ström
- `component::template::selector::sensor_device_class::options::data_rate` — Lokalise-mål: Datahastighet
- `component::template::selector::sensor_device_class::options::data_size` — Lokalise-mål: Datastorlek
- `component::template::selector::sensor_device_class::options::date` — Lokalise-mål: Datum
- `component::template::selector::sensor_device_class::options::distance` — Lokalise-mål: Avstånd
- `component::template::selector::sensor_device_class::options::duration` — Lokalise-mål: Varaktighet
- `component::template::selector::sensor_device_class::options::energy` — Lokalise-mål: Energi
- `component::template::selector::sensor_device_class::options::energy_storage` — Lokalise-mål: Lagrad energi
- `component::template::selector::sensor_device_class::options::frequency` — Lokalise-mål: Frekvens
- `component::template::selector::sensor_device_class::options::gas` — Lokalise-mål: Gas
- `component::template::selector::sensor_device_class::options::humidity` — Lokalise-mål: Luftfuktighet
- `component::template::selector::sensor_device_class::options::illuminance` — Lokalise-mål: Belysningsstyrka
- `component::template::selector::sensor_device_class::options::irradiance` — Lokalise-mål: Instrålning
- `component::template::selector::sensor_device_class::options::moisture` — Lokalise-mål: Fukt
- `component::template::selector::sensor_device_class::options::monetary` — Lokalise-mål: Monetärt saldo
- `component::template::selector::sensor_device_class::options::nitrogen_dioxide` — Lokalise-mål: Kvävedioxid
- `component::template::selector::sensor_device_class::options::nitrogen_monoxide` — Lokalise-mål: Kväveoxid
- `component::template::selector::sensor_device_class::options::nitrous_oxide` — Lokalise-mål: Lustgas
- `component::template::selector::sensor_device_class::options::ozone` — Lokalise-mål: Ozon
- `component::template::selector::sensor_device_class::options::ph` — Lokalise-mål: pH
- `component::template::selector::sensor_device_class::options::pm1` — Lokalise-mål: PM1
- `component::template::selector::sensor_device_class::options::pm10` — Lokalise-mål: PM10
- `component::template::selector::sensor_device_class::options::pm25` — Lokalise-mål: PM2,5
- `component::template::selector::sensor_device_class::options::power` — Lokalise-mål: Effekt
- `component::template::selector::sensor_device_class::options::power_factor` — Lokalise-mål: Effektfaktor
- `component::template::selector::sensor_device_class::options::precipitation` — Lokalise-mål: Nederbörd
- `component::template::selector::sensor_device_class::options::precipitation_intensity` — Lokalise-mål: Nederbördsintensitet
- `component::template::selector::sensor_device_class::options::pressure` — Lokalise-mål: Tryck
- `component::template::selector::sensor_device_class::options::reactive_power` — Lokalise-mål: Reaktiv effekt
- `component::template::selector::sensor_device_class::options::signal_strength` — Lokalise-mål: Signalstyrka
- `component::template::selector::sensor_device_class::options::sound_pressure` — Lokalise-mål: Ljudtryck
- `component::template::selector::sensor_device_class::options::speed` — Lokalise-mål: Hastighet
- `component::template::selector::sensor_device_class::options::sulphur_dioxide` — Lokalise-mål: Svaveldioxid
- `component::template::selector::sensor_device_class::options::temperature` — Lokalise-mål: Temperatur
- `component::template::selector::sensor_device_class::options::timestamp` — Lokalise-mål: Tidsstämpel
- `component::template::selector::sensor_device_class::options::volatile_organic_compounds` — Lokalise-mål: Flyktiga organiska föreningar (VOC)
- `component::template::selector::sensor_device_class::options::volatile_organic_compounds_parts` — Lokalise-mål: VOC-halt
- `component::template::selector::sensor_device_class::options::voltage` — Lokalise-mål: Spänning
- `component::template::selector::sensor_device_class::options::volume` — Lokalise-mål: Volym
- `component::template::selector::sensor_device_class::options::volume_storage` — Lokalise-mål: Lagrad volym
- `component::template::selector::sensor_device_class::options::water` — Lokalise-mål: Vatten
- `component::template::selector::sensor_device_class::options::weight` — Lokalise-mål: Vikt
- `component::template::selector::sensor_device_class::options::wind_speed` — Lokalise-mål: Vindhastighet
- `component::template::selector::sensor_state_class::options::measurement` — Lokalise-mål: Mätvärde
- `component::template::selector::sensor_state_class::options::total` — Lokalise-mål: Totalt
- `component::template::selector::sensor_state_class::options::total_increasing` — Lokalise-mål: Totalt ökande
- `component::template::selector::sensor_unit_of_measurement::options::none` — Lokalise-mål: Ingen måttenhet
- `component::template::selector::binary_sensor_device_class::options::battery` — Lokalise-mål: Batteri
- `component::template::selector::binary_sensor_device_class::options::battery_charging` — Lokalise-mål: Laddning
- `component::template::selector::binary_sensor_device_class::options::carbon_monoxide` — Lokalise-mål: Kolmonoxid
- `component::template::selector::binary_sensor_device_class::options::cold` — Lokalise-mål: Kyla
- `component::template::selector::binary_sensor_device_class::options::connectivity` — Lokalise-mål: Anslutning
- `component::template::selector::binary_sensor_device_class::options::door` — Lokalise-mål: Dörr
- `component::template::selector::binary_sensor_device_class::options::garage_door` — Lokalise-mål: Garageport
- `component::template::selector::binary_sensor_device_class::options::gas` — Lokalise-mål: Gas
- `component::template::selector::binary_sensor_device_class::options::heat` — Lokalise-mål: Värme
- `component::template::selector::binary_sensor_device_class::options::light` — Lokalise-mål: Ljus
- `component::template::selector::binary_sensor_device_class::options::lock` — Lokalise-mål: Lås
- `component::template::selector::binary_sensor_device_class::options::moisture` — Lokalise-mål: Fukt
- `component::template::selector::binary_sensor_device_class::options::motion` — Lokalise-mål: Rörelse
- `component::template::selector::binary_sensor_device_class::options::moving` — Lokalise-mål: Förflyttning
- `component::template::selector::binary_sensor_device_class::options::occupancy` — Lokalise-mål: Beläggning
- `component::template::selector::binary_sensor_device_class::options::opening` — Lokalise-mål: Öppning
- `component::template::selector::binary_sensor_device_class::options::plug` — Lokalise-mål: Stickkontakt
- `component::template::selector::binary_sensor_device_class::options::power` — Lokalise-mål: Ström
- `component::template::selector::binary_sensor_device_class::options::presence` — Lokalise-mål: Närvaro
- `component::template::selector::binary_sensor_device_class::options::problem` — Lokalise-mål: Problem
- `component::template::selector::binary_sensor_device_class::options::running` — Lokalise-mål: Igång
- `component::template::selector::binary_sensor_device_class::options::safety` — Lokalise-mål: Säkerhet
- `component::template::selector::binary_sensor_device_class::options::smoke` — Lokalise-mål: Rök
- `component::template::selector::binary_sensor_device_class::options::sound` — Lokalise-mål: Ljud
- `component::template::selector::binary_sensor_device_class::options::update` — Lokalise-mål: Uppdatering
- `component::template::selector::binary_sensor_device_class::options::vibration` — Lokalise-mål: Vibration
- `component::template::selector::binary_sensor_device_class::options::window` — Lokalise-mål: Fönster
- `component::opower::config::step::mfa::data::totp_secret` — Lokalise-mål: TOTP-hemlighet
- `component::opower::config::step::mfa::description` — Lokalise-mål: TOTP-hemligheten nedan är inte en av de 6-siffriga tidsbaserade numeriska koderna. Det är en sträng på cirka 16 tecken som innehåller den delade hemligheten som gör att din autentiseringsapp kan generera rätt tidsbaserad kod vid rätt tidpunkt. Se dokumentationen.

## Underlag

- `2026-11-30-reviewed-core-gap-0142-position-17558-17677-manifest.json` — alla 120 poster och granskningsstatus.
- `...-changes.json`, `...-readback.json`, `...-references.json` och `...-source-absent.json` — rättelser, API-återläsning, referenser och saknade källvägar.
- `...-qa.json` — omfattning och valideringsresultat.
