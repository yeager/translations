# Home Assistant Core – batch 189 (Lokalise-positioner 23 198–23 317)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, hela tidigare rapporthistoriken, Lokalise live-data och ägarvärden för referenser. 61 poster har aktuell källmatchning, 24 är referenser och 35 saknar källväg i den aktuella källrevisionen. Alla 24 referenskanter matchar ägarnas engelska och svenska värden. Alla 35 saknade källvägar har tidigare rapportspår; inga nya saknade källvägar hittades. 42 rader hade äldre rapportspår och kontrollerades på nytt.

25 ändringar sparades och lästes tillbaka via Lokalise API. 36 direkta värden verifierades oförändrade. De 35 källvägarna dokumenterades som uppföljningar i både rapport och TMX; 24 referenser verifierades mot ägarna. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0. `svlang skrivregler --enable-interpunktion` godkände samtliga mål.

## Sparade ändringar

### `component::matter::entity::fan::fan::state_attributes::preset_mode::state::sleep_wind`

- Engelska: Sleep wind
- Före: Sova vind
- Efter: Sovläge
- Kommentar: ”Sova vind” är en direktöversättning som inte fungerar som namn på fläktens sovläge.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::sensor::activated_carbon_filter_condition::name`

- Engelska: Activated carbon filter condition
- Före: Aktivt kolfilter tillstånd
- Efter: Skick på det aktiva kolfiltret
- Kommentar: Rättar den felaktiga sammansättningen ”kolfilter tillstånd” och uttrycker att sensorn visar filtrets skick.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::sensor::air_quality::state::fair`

- Engelska: Fair
- Före: Vettig
- Efter: Acceptabel
- Kommentar: ”Vettig” passar inte som kvalitetsnivå för luft; ”Acceptabel” återger nivån Fair.
- Status: sparad och återläst via Lokalise API.

### `component::matter::entity::sensor::hepa_filter_condition::name`

- Engelska: HEPA filter condition
- Före: Hepa-filter tillstånd
- Efter: Skick på HEPA-filtret
- Kommentar: Rättar den felaktiga sammansättningen och gör sensorbetydelsen tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::integration::config::step::user::data::max_sub_interval`

- Engelska: Max sub-interval
- Före: Max delintervall
- Efter: Maximalt delintervall
- Kommentar: Skriver ut förkortningen ”Max” i ett gränssnittsfält.
- Status: sparad och återläst via Lokalise API.

### `component::integration::config::step::user::data_description::max_sub_interval`

- Engelska: Applies time-based integration if the source did not change for this duration. Use 0 for no time-based updates.
- Före: Tillämpar tidsbaserad integration om källan inte har ändrats under denna tidsperiod. Använd 0 om du inte vill ha några tidsbaserade uppdateringar.
- Efter: Utför tidsbaserad integrering om källvärdet inte ändras under den angivna tiden. Ange 0 för att inaktivera tidsbaserade uppdateringar.
- Kommentar: Rättar en onaturlig passivfras och uttrycker tydligt hur nollvärdet fungerar.
- Status: sparad och återläst via Lokalise API.

### `component::nam::entity::sensor::ds18b20_temperature::name`

- Engelska: DS18B20 temperature
- Före: DS18B20 temperatur
- Efter: DS18B20-temperatur
- Kommentar: Svensk sammansättning med förkortning kräver bindestreck.
- Status: sparad och återläst via Lokalise API.

### `component::monzo::config::step::reauth_confirm::description`

- Engelska: The Monzo integration needs to re-authenticate your account
- Före: Monzo-integrationen måste autentisera ditt konto på nytt
- Efter: Ditt konto för Monzo-integrationen måste autentiseras på nytt.
- Kommentar: Gör det tydligt att kontot behöver autentiseras på nytt, utan att låta integrationen själv utföra användarens autentisering.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::acknowledge`

- Engelska: Acknowledge
- Före: Bekräfta
- Efter: Begäran mottagen
- Kommentar: ”Acknowledge” är en Modbus-status för en mottagen begäran, inte en uppmaning att bekräfta.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::clamp_not_connected`

- Engelska: Clamp not connected
- Före: Klämman ej ansluten
- Efter: Strömklämman är inte ansluten
- Kommentar: ”Clamp” avser strömklämman/CT-klämman i mätarsammanhang; nuvarande ”Klämman ej ansluten” är otydligt.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::fc_mismatch`

- Engelska: FC mismatch
- Före: FC missmatch
- Efter: Funktionskoden stämmer inte
- Kommentar: Rättar stavfelet ”missmatch” och förklarar FC med den svenska termen.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::gateway_path_unavailable`

- Engelska: Gateway path unavailable
- Före: Gatewaysökvägen är inte tillgänglig
- Efter: Vägen via gatewayen är inte tillgänglig
- Kommentar: Gör gatewayfelet idiomatiskt och skiljer kommunikationsväg från filsökväg.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::gateway_target_no_resp`

- Engelska: Gateway target no response
- Före: Gateway-mål inget svar
- Efter: Målenheten svarar inte via gatewayen
- Kommentar: Återger Modbus-felet som uteblivet svar från målenheten via gatewayen.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::negative_acknowledge`

- Engelska: Negative acknowledge
- Före: Negativ bekräftelse
- Efter: Begäran kan inte utföras
- Kommentar: Återger den negativa bekräftelsens Modbus-betydelse i ett begripligt sensorvärde.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::parameter_count_error`

- Engelska: Parameter count error
- Före: Fel vid antal parametrar
- Efter: Fel antal parametrar
- Kommentar: Gör den korta felstatusen idiomatisk på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::parameter_limit_error`

- Engelska: Parameter limit error
- Före: Fel vid parametergräns
- Efter: Parametergränsen har överskridits
- Kommentar: Gör det tydligt att en gräns överskreds.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::request_queue_full`

- Engelska: Request queue full
- Före: Kö för begäran full
- Efter: Begärandekön är full
- Kommentar: Rättar den ogrammatiska nominalfrasen.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::server_device_busy`

- Engelska: Server device busy
- Före: Serverenhet upptagen
- Efter: Serverenheten är upptagen
- Kommentar: Rättar den ogrammatiska nominalfrasen.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::server_device_failure`

- Engelska: Server device failure
- Före: Fel på serverenhet
- Efter: Fel i serverenheten
- Kommentar: Gör felstatusen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::server_id_mismatch`

- Engelska: Server id mismatch
- Före: Server-ID matchar inte
- Efter: Server-ID:t stämmer inte
- Kommentar: Rättar nominalfrasen och svensk böjning av ID.
- Status: sparad och återläst via Lokalise API.

### `component::v2c::entity::sensor::meter_error::state::server_rtu_inactive244_timeout`

- Engelska: Server RTU inactive/timeout
- Före: Server RTU inaktiv/timeout
- Efter: RTU-servern är inaktiv eller så överskreds tidsgränsen
- Kommentar: Översätter timeout och gör alternativen i felstatusen tydliga.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::config::error::timeout_error`

- Engelska: Timeout when connecting to the gateway.
- Före: Timeout vid anslutning till gatewayen.
- Efter: Tidsgränsen för anslutningen till gatewayen överskreds.
- Kommentar: Ersätter den oöversatta termen ”Timeout” och återger felorsaken.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::config::step::user::data_description::host`

- Engelska: Hostname or IP address of the Intergas gateway.
- Före: Värdnamn eller IP-adress för Intergas-gateway.
- Efter: Värdnamn eller IP-adress till Intergas-gatewayen.
- Kommentar: Rättar den obestämda och oidiomatiska formen ”för Intergas-gateway”.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::config::step::user::data_description::username`

- Engelska: The username to log in to the gateway. This is `admin` in most cases.
- Före: Användarnamnet för att logga in på gatewayen. I de flesta fall är detta `admin`.
- Efter: Användarnamnet för att logga in på gatewayen. I de flesta fall är det `admin`.
- Kommentar: Gör hänvisningen till standardvärdet naturligare.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::config::step::user::description`

- Engelska: Set up new Intergas gateway. Note that some older systems might not accept credentials to be set up. For newer devices authentication is required.
- Före: Konfigurera ny Intergas-gateway, vissa äldre system kanske inte behöver autentiseringsuppgifter för att konfigureras. För nyare enheter krävs autentisering.
- Efter: Konfigurera en ny Intergas-gateway. Observera att vissa äldre system kanske inte accepterar autentiseringsuppgifter vid konfiguration. Nyare enheter kräver autentisering.
- Kommentar: Rättar en kommatering mellan huvudsatser och återger ”might not accept credentials” korrekt; nuvarande text säger felaktigt att äldre system kanske inte behöver dem.
- Status: sparad och återläst via Lokalise API.

## Referenser och tidigare saknade källvägar

Alla 24 referenskanter kontrollerades live. Ägarnycklar och exakta värden finns i `2026-11-30-reviewed-core-gap-0189-position-23198-23317-references.json`. De 35 poster som saknar källväg är samtliga historiskt dokumenterade; nycklar och rapportspår finns i `2026-11-30-reviewed-core-gap-0189-position-23198-23317-source-absent.json`. Deras befintliga Lokalise-värden lades i TMX med status `source-path-follow-up`, så de inte framstår som aktuella källöversättningar.

## Aktualitet och nya nycklar

Källan uppdaterades till revision `45570187c1096169efe67aad1dcf0890aef6f935`. Fyra nycklar som tillkommit efter den tidigare Lokalise-listan är granskade separat i `2026-11-30-lokalise-index-refresh-and-source-sync.md`. Den rapporten dokumenterar även två nya MQTT-källnycklar, en retroaktiv ändring av MQTT-källtext och fem nycklar som tagits bort ur aktuell källa.

## Verktygsresultat

Hunspell-sv flaggade endast produktnamn/tekniska identifierare (`DS18B20`, `Monzo`, `RTU`, `Intergas` och kodvärdet `admin`). Det giltiga ordet *begärandekön* godkänns nu efter Hunspell-uppdateringen. Den uppdaterade ordlistan passerar 22 enhetstester och språkpolicykontrollen.

## Home Assistant-minne

Kanonisk TMX uppdaterades med alla 120 granskade positioner. Den har nu **62 081 enheter**: 60 898 Lokalise-ID och 1 183 äldre källnycklar. Format- och innehållsvalidering godkändes. SHA-256: `2010ad44a0595cda67ae4b93c5e1efc2279425aaa6a86fbfc86c4069832c3251`. Identiska kopior finns i `yeager/swedish-tm` och `yeager/translations`.

## Framsteg

Nästa position: **23 318**. Återstår enligt den uppdaterade listan med 77 854 nycklar: **54 537 positioner**. Core-granskningen fortsätter.

## Källor
- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Modbus Application Protocol Specification](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf)
