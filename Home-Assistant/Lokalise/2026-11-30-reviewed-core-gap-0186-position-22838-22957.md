# Home Assistant Core – batch 186 (Lokalise-positioner 22 838–22 957)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 indexpositioner granskades mot aktuell Home Assistant Core-källtext, tidigare rapporter, live-data från Lokalise och referensägare. 35 värden matchar källtexten, 11 är referenser och 74 har ingen källväg i den granskade revisionen. Samtliga referenser matchar live ägarens engelska och svenska. De källösa posterna har alla tidigare rapporthänvisningar; inga nya saknade källvägar hittades.

12 rättelser sparades och lästes tillbaka via Lokalise API. 23 direkta strängar verifierades utan ändring. 11 referensposter verifierades mot ägarsträngarna. Tomma mål: 0; pluralformer: 0; platshållaravvikelser: 0. `svlang skrivregler --enable-interpunktion` godkände rättelseförslagen. Hunspell flaggade bara kod, platshållare och egennamn.

## Sparade ändringar

### `component::file::exceptions::dir_not_allowed::message`

- Engelska: Access to {filename} is not allowed.
- Före: Tillgång till {filename} är inte tillåten.
- Efter: Åtkomst till {filename} är inte tillåten.
- Kommentar: Byter ”tillgång” mot etablerad svensk systemterm ”åtkomst”; platshållaren bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::sensor::vpp_backup_reserve_percent::name`

- Engelska: VPP backup reserve
- Före: VPP backup reserv
- Efter: VPP-reserv för reservkraft
- Kommentar: Teslemetry beskriver detta som Powerwalls procentsatta reserv för reservkraft; svensk meningsbyggnad.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify::fix_flow::step::confirm::description`

- Engelska: The {integration_title} `notify` action(s) are migrated. A new `notify` entity is available now to replace each legacy `notify` action.

Update any automations to use the new `notify.send_message` action exposed with this new entity. When this is done, fix this issue and restart Home Assistant.
- Före: {integration_title} `notify`-tjänsten(erna) är migrerade. En ny `notify`-enhet är nu tillgänglig för att ersätta varje äldre `notify`-tjänst.

Uppdatera alla automatiseringar för att använda den nya `notify.send_message`-tjänsten som exponeras med den nya enheten. När detta är gjort, åtgärda detta problem och starta om Home Assistant.
- Efter: {integration_title}s `notify`-åtgärder har migrerats. En ny `notify`-entitet finns nu tillgänglig för att ersätta varje äldre `notify`-åtgärd.

Uppdatera alla automatiseringar så att de använder den nya åtgärden `notify.send_message` som den nya entiteten tillhandahåller. När det är gjort åtgärdar du problemet och startar om Home Assistant.
- Kommentar: Anpassar till Home Assistants nuvarande begrepp ”åtgärd” i stället för föråldrat ”tjänst”, och gör den passiva systemtexten idiomatisk. Tekniska identifierare och platshållare bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify::fix_flow::step::confirm::title`

- Engelska: Migrate legacy {integration_title} notify action for domain `{domain}`
- Före: Migrera äldre aviseringstjänst {integration_title} för domänen `{domain}`
- Efter: Migrera den äldre notify-åtgärden för {integration_title} i domänen `{domain}`
- Kommentar: Förtydligar att det är en åtgärd som migreras och bevarar domänidentifieraren.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify::title`

- Engelska: Migration of {integration_title} notify action
- Före: Migrering av aviseringstjänsten {integration_title}
- Efter: Migrering av `notify`-åtgärden för {integration_title}
- Kommentar: Använder aktuellt HA-begrepp ”åtgärd”.
- Status: sparad och återläst via Lokalise API.

### `component::tibber::exceptions::send_message_timeout::message`

- Engelska: Timeout sending message with Tibber
- Före: Timeout för att skicka meddelande med Tibber
- Efter: Tidsgränsen för att skicka meddelande med Tibber överskreds.
- Kommentar: Översätter timeout idiomatiskt till svenska.
- Status: sparad och återläst via Lokalise API.

### `component::airq::options::step::init::data_description::clip_negatives`

- Engelska: For baseline calibration purposes, certain sensor values may briefly become negative. The default behavior is to clip such values to 0
- Före: Vid kalibrering av baslinjen kan vissa sensorvärden kortvarigt bli negativa. Standardbeteendet är att klippa sådana värden till 0
- Efter: Vid kalibrering av referensnivån kan vissa sensorvärden tillfälligt bli negativa. Som standard sätts sådana värden till 0.
- Kommentar: ”Klippa värden” blir begripligt svenska och beskriver korrekt att negativa mätvärden begränsas till noll.
- Status: sparad och återläst via Lokalise API.

### `component::airq::options::step::init::data_description::return_average`

- Engelska: air-Q allows to poll both the noisy sensor readings as well as the values averaged on the device (default)
- Före: air-Q gör det möjligt att läsa av både brusiga sensorvärden och de värden som har medelvärdesberäknats av enheten (standard).
- Efter: air-Q kan läsa av både brusiga mätvärden från sensorn och värden som enheten har medelvärdesberäknat (standard).
- Kommentar: Byter det oidiomatiska ”brusiga sensorvärden” mot ”brusiga mätvärden från sensorn”; tydliggör att beräkningen görs på enheten.
- Status: sparad och återläst via Lokalise API.

### `component::system_bridge::exceptions::timeout::message`

- Engelska: A timeout occurred for {title} ({host})
- Före: En timeout uppstod för {title} ({host})
- Efter: Tidsgränsen för {title} ({host}) överskreds.
- Kommentar: Idiomatisk svensk formulering av timeout.
- Status: sparad och återläst via Lokalise API.

### `component::jellyfin::options::step::init::data::audio_codec`

- Engelska: Audio codec
- Före: Ljud-codec
- Efter: Ljudkodek
- Kommentar: Etablerad svensk stavning av codec.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_left::name`

- Engelska: Seat heater front left
- Före: Sätesvärmare vänster fram
- Efter: Vänster främre sätesvärmare
- Kommentar: Naturlig svensk ordföljd för sätesvärmarens position.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::select::climate_state_seat_heater_rear_center::name`

- Engelska: Seat heater rear center
- Före: Sätesvärmare bakre mitt
- Efter: Bakre mittens sätesvärmare
- Kommentar: Tydligare svensk positionsangivelse för mittplatsen i baksätet.
- Status: sparad och återläst via Lokalise API.

## Referenser

Alla 11 referenskanter kontrollerades mot aktuell ägartext via API. Ägarnyckel, målnyckel och matchningsresultat finns i `2026-11-30-reviewed-core-gap-0186-position-22838-22957-references.json`.

## Källvägar som saknas i aktuell Core-revision

De 74 posterna är historiskt rapporterade och har inte räknats som nya aktuella källsträngar. Fullständiga nycklar och deras tidigare rapportspår finns i `2026-11-30-reviewed-core-gap-0186-position-22838-22957-source-absent.json`. Ingen uppföljning i historiken hoppades över.

## Home Assistant-minne

Kanonisk TMX uppdaterades med 46 live-verifierade poster (rättelser, direkt granskade oförändrade strängar och referenser). Den innehåller 61 756 validerade enheter: 60 573 Lokalise-ID och 1 183 äldre enheter. Valideraren godkände format och poster. SHA-256: `300ce59d803ee8d49cd1f6b4398013f852e792455a24612ebff6b67e49f0c405`. Samma TMX sparas i `yeager/translations` och `yeager/swedish-tm`.

Lokalise-granskningsflaggan `is_reviewed` är separat från textändringar. API-försöket i batch 182 fick HTTP 403, vilket är dokumenterat i tidigare rapport.

## Framsteg

Nästa position: **22 958**. Återstår enligt indexräkningen: **54 893 positioner**. Core-granskningen pågår.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
- [Teslemetry i Home Assistant](https://www.home-assistant.io/integrations/teslemetry)
- [Teslemetry: Powerwall backup reserve](https://teslemetry.crisp.help/en/article/powerwall-operation-modes-and-the-backup-reserve-xhax41/)
