# Home Assistant Core – batch 184 (Lokalise-positioner 22 598–22 717)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot Core-källan, tidigare rapporter, aktuell Lokalise-data och ägarsträngar. 51 rader matchar aktuell källtext, 40 är referenser och 29 saknar aktuell källväg. Alla 29 källvägar är redan dokumenterade i tidigare rapporter och följs upp här; de är inte införda som källverifierade aktiva poster. Av de 91 aktiva raderna hade sju tidigare rapportspår och de kontrollerades på nytt.

14 textändringar sparades och API-lästes tillbaka; 37 direkta strängar verifierades oförändrade. Samtliga 40 referenskanter matchar live. Inga tomma mål, pluralnycklar eller platshållaravvikelser. `svlang skrivregler --enable-interpunktion` hittade inga skrivregelfel. Hunspell markerade endast tekniska identifierare och engelska källord.

## Sparade ändringar

### `component::romy::entity::sensor::dustbin_sensor::name`

- Engelska: Dustbin dirt level
- Före: Smutsnivå för sopbehållare
- Efter: Smutsnivå i dammbehållaren
- Kommentar: Dustbin är robotens dammbehållare; den nuvarande texten säger sopbehållare och har oidiomatisk preposition.
- Status: sparad och återläst via Lokalise API.

### `component::romy::entity::sensor::total_number_of_cleaning_runs::name`

- Engelska: Total cleaning runs
- Före: Totalt antal rengöringar
- Efter: Totalt antal städcykler
- Kommentar: Tydliggör vad räknaren mäter med en naturlig term för robotens körningar.
- Status: sparad och återläst via Lokalise API.

### `component::traccar_server::entity::binary_sensor::motion::state::on`

- Engelska: Moving
- Före: Rör på sig
- Efter: Rör sig
- Kommentar: Gör tillståndsetiketten kortare och idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::bring::exceptions::notify_request_failed::message`

- Engelska: Failed to send push notification for Bring! due to a connection error, try again later
- Före: Misslyckades med att skicka push-avisering för Bring! på grund av ett anslutningsfel, försök igen senare
- Efter: Det gick inte att skicka en push-avisering från Bring! på grund av ett anslutningsfel. Försök igen senare.
- Kommentar: Delar upp två huvudsatser och ersätter den oidiomatiska Misslyckades med att-konstruktionen.
- Status: sparad och återläst via Lokalise API.

### `component::bring::selector::notification_type_selector::options::urgent_message`

- Engelska: Attention! Attention! - We still urgently need: [Items]
- Före: OBS! OBS! – Vi behöver fortfarande akut: [Items]
- Efter: Brådskande! Vi behöver fortfarande följande varor: [varor].
- Kommentar: Gör den exempeltext som medlemmarna får idiomatisk och lokaliserar platshållartexten [Items].
- Status: sparad och återläst via Lokalise API.

### `component::bring::services::send_message::fields::item::name`

- Engelska: Item (Required if notification type 'Urgent message' is selected)
- Före: Vara (obligatoriskt om aviseringstypen ”OBS! OBS!” är vald)
- Efter: Varor (krävs när aviseringstypen ”Brådskande” väljs)
- Kommentar: Anpassar fältnamnet till flera varor och matchar den svenska aviseringstypens etikett.
- Status: sparad och återläst via Lokalise API.

### `component::aranet::config::abort::integrations_disabled`

- Engelska: This device doesn't have integrations enabled. Please enable smart home integrations using the app and try again.
- Före: Integrationer är inte aktiverade för den här enheten. Aktivera smarta hem-integrationer med appen och försök igen.
- Efter: Integrationer för smarta hem är inte aktiverade på den här enheten. Aktivera dem i appen och försök igen.
- Kommentar: Rättar ordföljden och undviker att upprepa hela beskrivningen.
- Status: sparad och återläst via Lokalise API.

### `component::habitica::entity::sensor::class::state::healer`

- Engelska: Healer
- Före: Healer
- Efter: Helare
- Kommentar: Översätter rollnamnet för Habiticas spelarklass till etablerad svensk term.
- Status: sparad och återläst via Lokalise API.

### `component::profiler::services::log_current_tasks::description`

- Engelska: Lets the Profiler log all the current asyncio tasks.
- Före: Låter Profiler logga alla aktuella asyncio-uppgifter.
- Efter: Med den här tjänsten kan Profiler logga alla aktuella asyncio-uppgifter.
- Kommentar: Gör den bokstavliga konstruktionen Låter Profiler logga idiomatisk som tjänstebeskrivning.
- Status: sparad och återläst via Lokalise API.

### `component::fyta::entity::sensor::plant_status::state::doing_great`

- Engelska: Doing great
- Före: Gör bra ifrån sig
- Efter: Växer bra
- Kommentar: Källan är en enum-status för en växt; den nuvarande mänskliga frasen Gör bra ifrån sig passar inte en växt.
- Status: sparad och återläst via Lokalise API.

### `component::shell_command::exceptions::non_utf8_output::message`

- Engelska: Unable to handle non-utf8 output of command: `{command}`
- Före: Kan inte hantera icke-utf8-svar av kommandot: `{command}`
- Efter: Kommandot `{command}` gav utdata i ett format som inte är UTF-8 och kan inte hanteras.
- Kommentar: Översätter output till utdata och uttrycker kodningsfelet tydligt; kodplatshållaren bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::shell_command::exceptions::timeout::message`

- Engelska: Timed out running command: `{command}`, after: {timeout} seconds
- Före: Timeout vid körning av kommando: `{command}`, efter: {timeout} sekunder
- Efter: Tidsgränsen på {timeout} sekunder överskreds när kommandot `{command}` kördes.
- Kommentar: Översätter timeout idiomatiskt och anger tidsgränsen entydigt; båda platshållarna och kodmarkeringen bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::fritz::exceptions::config_entry_not_found::message`

- Engelska: Failed to perform action "{service}". Config entry for target not found
- Före: Det gick inte att utföra åtgärd "{service}". Konfigurationspost för målet hittades inte
- Efter: Det gick inte att utföra åtgärden ”{service}”. Ingen konfigurationspost hittades för målet.
- Kommentar: Kompletterar den saknade artikeln och gör felmeddelandet grammatiskt fullständigt.
- Status: sparad och återläst via Lokalise API.

### `component::fritz::exceptions::error_refresh_hosts_info::message`

- Engelska: Error refreshing hosts info
- Före: Fel vid uppdatering av värdinformation
- Efter: Fel vid uppdatering av värdinformationen
- Kommentar: Gör den svenska nominalfrasen idiomatisk.
- Status: sparad och återläst via Lokalise API.

## Referenser och källor

Alla 40 referenskanter matchar ägarens engelska och svenska värden. De 29 saknade källvägarna och historiska rapporterna som redan täcker dem finns listade i `2026-11-30-reviewed-core-gap-0184-position-22598-22717-source-absent.json`.

Romy-källan bekräftar att dammbehållaren och städcyklerna avser robotdammsugaren. Blink var inte aktuellt i denna batch. Fytas enum visar att statusen `doing_great` gäller en växt.

## Home Assistant-minne

Kanonisk TMX innehåller 61 622 validerade enheter: 60 439 Lokalise-ID och 1 183 äldre enheter. De 91 aktiva posterna i batchen lades till/uppdaterades med fullständig nyckel och granskningsproveniens. SHA-256: `9ebe12ea20f6b5da24ba4be54ce12fc8dfb065a2bb45a30fbee7105c82b4bc95`. Samma minne speglas till `yeager/translations`.

Lokalise-granskningsflaggan `is_reviewed` är separat från textinnehållet. API-försöket i batch 182 returnerade HTTP 403; se föregående rapport. Textändringar i denna batch är sparade och återlästa, men Lokalise Reviewed-status kan inte bekräftas utan den behörigheten.

## Framsteg

Nästa position: **22 718**. Återstår enligt den löpande indexräkningen: **55 133 positioner**. Core-granskningen fortsätter.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
