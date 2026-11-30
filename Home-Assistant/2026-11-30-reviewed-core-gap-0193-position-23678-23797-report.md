# Home Assistant Core – batch 193 (Lokalise-positioner 23 678–23 797)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 89 poster har direkt källmatchning, 26 är referenser och 5 saknar källväg i aktuell Core-revision. Samtliga referenser matchar sina ägares engelska och svenska värden efter att Mealie-fältet rättats från ”Värd” till ”URL”. Alla fem poster utan aktuell källväg hade tidigare rapportspår. 20 rader hade äldre rapportspår och kontrollerades igen.

14 textändringar sparades via Lokalise API och lästes tillbaka. 76 direktmatchade svenska värden verifierades och lämnades oförändrade. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0.

Reviewed-flaggan lämnades orörd eftersom kontot saknar granskningsbehörighet (`review: 0`), vilket användaren bekräftade. Ingen begäran om flaggändring gjordes. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::zwave_js::device_automation::extra_fields::wait_for_result`

- Engelska: Wait for result
- Före: Vänta på svar
- Efter: Vänta på resultat
- Motivering: Återger result som resultat; svar syftar snävare på ett svar från en annan part.
- Status: sparad och återläst via Lokalise API.

### `component::tado::issues::water_heater_fallback::description`

- Engelska: Due to added support for water heaters entities, these entities may use a different overlay. Please configure the integration entity and Tado app water heater zone overlay options (under Settings -> Rooms & Devices -> Hot Water).
- Före: På grund av utökat stöd för varmvattenberedare-entiteter kan dessa entiteter använda olika överlagringar. Konfigurera integrationsentiteten och Tado-appens zonöverläggsalternativ för varmvattenberedare (under Inställningar -> Rum och enheter -> Varmvatten).
- Efter: Det nya stödet för varmvattenberedare kan innebära att entiteterna använder en annan zonöverstyrning. Konfigurera integrationens entitet och alternativen för zonöverstyrning av varmvatten i Tado-appen (under Inställningar -> Rum och enheter -> Varmvatten).
- Motivering: Rättar kalken ”varmvattenberedare-entiteter” och den oidiomatiska sammansättningen; återger overlay med etablerad ”zonöverstyrning” i HA-TM.
- Status: sparad och återläst via Lokalise API.

### `component::tado::issues::water_heater_fallback::title`

- Engelska: Tado water heater entities now support fallback options
- Före: Tado varmvattenberedare stöder nu reservalternativ
- Efter: Tado-entiteter för varmvattenberedare har nu stöd för reservinställningar
- Motivering: Rättar den staplade sammansättningen och tydliggör att det gäller entiteterna.
- Status: sparad och återläst via Lokalise API.

### `component::mealie::config::step::user::data::host`

- Engelska: URL
- Före: Värd
- Efter: URL
- Motivering: Uses the same correct Swedish value as the live common::config_flow::data::url owner; the form requests the instance URL.
- Status: sparad och återläst via Lokalise API.

### `component::mealie::entity::calendar::side::name`

- Engelska: Side
- Före: Mellanmål
- Efter: Tillbehör
- Motivering: Side i måltids-/receptsammanhang avser tillbehör, inte mellanmål.
- Status: sparad och återläst via Lokalise API.

### `component::sensor::device_automation::condition_type::is_conductivity`

- Engelska: Current {entity_name} conductivity
- Före: Nuvarande {entity_name} ledningsförmåga
- Efter: Aktuell ledningsförmåga för {entity_name}
- Motivering: Gör svensk ordföljd naturlig och bevarar platshållaren.
- Status: sparad och återläst via Lokalise API.

### `component::sensor::device_automation::trigger_type::conductivity`

- Engelska: {entity_name} conductivity changes
- Före: {entity_name} förändringar i ledningsförmågan
- Efter: Ledningsförmågan för {entity_name} ändras
- Motivering: Gör ändringsutlösarens etikett till en naturlig svensk sats.
- Status: sparad och återläst via Lokalise API.

### `component::lamarzocco::entity::binary_sensor::backflush_enabled::name`

- Engelska: Backflush active
- Före: Backspolning aktiv
- Efter: Backspolning pågår
- Motivering: Återger aktivt tillstånd som en pågående process; idiomatisk statusetikett.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::number::off_transition_time::name`

- Engelska: Off transition time
- Före: Av övergångstid
- Efter: Övergångstid vid avstängning
- Motivering: Förtydligar att tiden avser övergången när enheten stängs av.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::number::on_level::name`

- Engelska: On level
- Före: På nivå
- Efter: Ljusstyrka vid påslag
- Motivering: Level är ljusstyrka för Matter Level Control; befintliga ”På nivå” är oklart.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::number::on_off_transition_time::name`

- Engelska: On/Off transition time
- Före: På/av övergångstid
- Efter: Övergångstid vid på- och avslag
- Motivering: Gör det tydligt att inställningen gäller båda övergångsriktningarna.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::number::on_transition_time::name`

- Engelska: On transition time
- Före: På övergångstid
- Efter: Övergångstid vid påslag
- Motivering: Gör tillståndet On idiomatiskt på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::solarlog::entity::sensor::self_consumption_year::name`

- Engelska: Self-consumption year
- Före: Egen konsumtion år
- Efter: Egenförbrukning i år
- Motivering: Använder etablerad term för lokalt använd solel; årsvärdet är en energisumma i kWh.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::event::button::state_attributes::event_type::state::initial_press`

- Engelska: Pressed
- Före: Första tryckningen
- Efter: Nedtryckt
- Motivering: InitialPress är knappens nedtryckningshändelse; ”Första tryckningen” blandas ihop med multi_press_1.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

76 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0193-position-23678-23797-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 26 referenser kontrollerades live mot ägarposterna; de matchar efter rättelsen. Fullständiga data finns i `2026-11-30-reviewed-core-gap-0193-position-23678-23797-references.json`. De 5 nycklar som saknar aktuell källväg behöll sina svenska värden och dokumenteras i TMX som `source-path-follow-up`; samtliga har historiska rapportspår. Se `2026-11-30-reviewed-core-gap-0193-position-23678-23797-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell flaggade endast namn, platshållare/tekniska beteckningar och det etablerade sammansatta ordet ”zonöverstyrning”. Granskningen använde sammanhang från Home Assistant Core för Tado, Matter, SolarLog, La Marzocco, KNX, Z-Wave JS, Mealie och sensorautomatiseringar.

## Home Assistant-minne

Kanonisk TMX uppdaterades med samtliga 120 granskade poster och korrigerade Mealie-termen. Den innehåller **62,511 enheter** (61,328 Lokalise-ID och 1,183 äldre källnycklar). Provenancevalidering godkändes. SHA-256: `51607b9a2720a3c67991c1e65940b689b52f2e68fa8325cc7b720aae6b12425d`.

## Framsteg

Nästa position: **23,798**. Återstår av indexets 77,854 nycklar: **54,057**.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Matter event- och entitetskällor i granskad revision](https://github.com/home-assistant/core/tree/{rev}/homeassistant/components/matter)
- [Tado-strängar i granskad revision](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/tado/strings.json)
- [SolarLog-sensorer i granskad revision](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/solarlog/sensor.py)
