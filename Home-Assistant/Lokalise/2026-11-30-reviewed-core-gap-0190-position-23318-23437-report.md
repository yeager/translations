# Home Assistant Core – batch 190 (Lokalise-positioner 23 318–23 437)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades rad för rad mot Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`, tidigare rapporter och aktuell Lokalise-data. 73 poster matchar direkt i källan, 32 är nyckelreferenser och 15 saknar källväg i den aktuella revisionen. Samtliga 32 referenskanter verifierades mot ägarposternas engelska och svenska värden. Alla 15 saknade vägar hade äldre rapportspår. 37 rader har äldre rapportspår och kontrollerades på nytt.

38 svenska texter ändrades, sparades via Lokalise API och lästes tillbaka. 35 direktmatchade texter bedömdes korrekta och lämnades oförändrade. De 15 källvägar som saknas dokumenterades som uppföljningar i TMX. Inga tomma mål, pluralposter eller platshållaravvikelser hittades.

Lokalises flagga **Reviewed** kunde inte sättas: API:t returnerade `403 No permission to update translation status`, och Lokalise-gränssnittet visar `review: 0` för kontot. Alla 120 översättningar var ursprungligen omarkerade. Textinnehållet har sparats där ändring behövdes; flaggan ändrades inte. Se `2026-11-30-reviewed-core-gap-0190-position-23318-23437-review-flag-blocked.json`.

## Sparade ändringar

### `component::reolink::entity::select::doorbell_led::name`

- Engelska: Doorbell LED
- Före: Dörrklocka LED
- Efter: Dörrklockans LED-indikator
- Motivering: Förtydligar att LED avser dörrklockans indikator.
- Status: sparad och återläst via Lokalise API.

### `component::reolink::entity::select::doorbell_led::state::alwaysonatnight`

- Engelska: Auto & always on at night
- Före: Auto och alltid på nattetid
- Efter: Automatiskt och alltid tänd på natten
- Motivering: Gör skillnaden mellan automatiskt läge och nattläget tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::reolink::entity::select::doorbell_led::state::stayoff`

- Engelska: Stay off
- Före: Håll avstängd
- Efter: Förbli släckt
- Motivering: Återger Stay off som ett lägesval för en LED-indikator.
- Status: sparad och återläst via Lokalise API.

### `component::ista_ecotrend::entity::sensor::heating::name`

- Engelska: Heating
- Före: Värmer
- Efter: Uppvärmning
- Motivering: Sensorvärdet beskriver uppvärmning; ”Värmer” är en verbform som inte fungerar som sensornamn.
- Status: sparad och återläst via Lokalise API.

### `component::ista_ecotrend::entity::sensor::hot_water_cost::name`

- Engelska: Hot water cost
- Före: Varmvatten kostnad
- Efter: Varmvattenkostnad
- Motivering: Sammansatta svenska ord skrivs ihop.
- Status: sparad och återläst via Lokalise API.

### `component::ista_ecotrend::entity::sensor::hot_water_energy::name`

- Engelska: Hot water energy
- Före: Varmvatten energi
- Efter: Varmvattenenergi
- Motivering: Sammansatta svenska ord skrivs ihop.
- Status: sparad och återläst via Lokalise API.

### `component::ista_ecotrend::exceptions::authentication_exception::message`

- Engelska: Authentication failed for {email}, check your login credentials
- Före: Autentisering misslyckades för {email}, kontrollera dina inloggningsuppgifter
- Efter: Autentiseringen misslyckades för {email}. Kontrollera inloggningsuppgifterna.
- Motivering: Delar upp två huvudsatser som tidigare bands ihop med ett kommatecken och gör felmeddelandet idiomatiskt.
- Status: sparad och återläst via Lokalise API.

### `component::ista_ecotrend::exceptions::connection_exception::message`

- Engelska: Unable to connect and retrieve data from ista EcoTrend, try again later
- Före: Det går inte att ansluta och hämta data från ista EcoTrend, försök igen senare
- Efter: Det går inte att ansluta till ista EcoTrend och hämta data. Försök igen senare.
- Motivering: Delar upp två huvudsatser och anger tydligt vad anslutningen gäller.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::build_id::name`

- Engelska: {definition_name} latest build ID
- Före: {definition_name} senaste bygg-ID
- Efter: Senaste byggkörningens ID för {definition_name}
- Motivering: Rättar ordföljden och återger build som byggkörning i Azure DevOps.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::finish_time::name`

- Engelska: {definition_name} latest build finish time
- Före: {definition_name} senaste bygges sluttid
- Efter: Sluttid för den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::queue_time::name`

- Engelska: {definition_name} latest build queue time
- Före: {definition_name} senaste bygges kötid
- Efter: Kötid för den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::reason::name`

- Engelska: {definition_name} latest build reason
- Före: {definition_name} senaste bygges orsak
- Efter: Orsak till den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och gör relationen mellan orsak och körning tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::result::name`

- Engelska: {definition_name} latest build result
- Före: {definition_name} senaste bygges resultat
- Efter: Resultat av den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::source_branch::name`

- Engelska: {definition_name} latest build source branch
- Före: {definition_name} senaste bygges källgren
- Efter: Källgren för den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::source_version::name`

- Engelska: {definition_name} latest build source version
- Före: {definition_name} senaste bygges källversion
- Efter: Källversion för den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::start_time::name`

- Engelska: {definition_name} latest build start time
- Före: {definition_name} senaste bygges starttid
- Efter: Starttid för den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::azure_devops::entity::sensor::url::name`

- Engelska: {definition_name} latest build URL
- Före: {definition_name} senaste bygges URL
- Efter: URL till den senaste byggkörningen för {definition_name}
- Motivering: Rättar böjning och ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::androidtv::exceptions::failed_send::message`

- Engelska: Failed to send command {cmd}
- Före: Misslyckades med att skicka kommandot {cmd}
- Efter: Det gick inte att skicka kommandot {cmd}.
- Motivering: Ersätter den engelskpåverkade meningsbyggnaden med ett idiomatiskt felmeddelande.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify_service::fix_flow::step::confirm::description`

- Engelska: The {integration_title} `notify.{service_name}` action is migrated, but it seems the old `notify` action is still being used.

A new `notify` entity is available now to replace each legacy `notify` action.

Update any automations or scripts to use the new `notify.send_message` action exposed with this new entity. When this is done, select Submit and restart Home Assistant.
- Före: {integration_title} `notify.{service_name}`-åtgärden har migrerats, men det verkar som om den gamla `notify`-åtgärden fortfarande används.

En ny `notify`-entitet finns nu tillgänglig för att ersätta varje äldre `notify`-åtgärd.

Uppdatera alla automatiseringar eller skript så att de använder den nya `notify.send_message`-åtgärden som exponeras med denna nya entitet. När detta är gjort väljer du Bekräfta och startar om Home Assistant.
- Efter: {integration_title}-åtgärden `notify.{service_name}` har migrerats, men det verkar fortfarande som om den gamla `notify`-åtgärden används.

En ny `notify`-entitet finns nu tillgänglig som ersätter varje äldre `notify`-åtgärd.

Uppdatera automatiseringar och skript så att de använder den nya åtgärden `notify.send_message` som den nya entiteten tillhandahåller. När du är klar väljer du Skicka och startar om Home Assistant.
- Motivering: Rättar ordställningen i namnfrasen, förenklar den upprepade konstruktionen och gör instruktionen direkt. Källans tekniska identifierare och styckeindelning bevaras.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify_service::fix_flow::step::confirm::title`

- Engelska: Migrate legacy {integration_title} notify action for domain `{domain}`
- Före: Migrera äldre aviseringstjänst {integration_title} för domänen `{domain}`
- Efter: Migrera den äldre `notify`-åtgärden för {integration_title} i domänen `{domain}`
- Motivering: Förtydligar att notify avser en åtgärd och inte en aviseringstjänst; bevarar domänplatshållaren.
- Status: sparad och återläst via Lokalise API.

### `component::notify::issues::migrate_notify_service::title`

- Engelska: Legacy action notify.{service_name} still being used
- Före: Äldre åtgärd `notify.{service_name}` används fortfarande
- Efter: Den äldre åtgärden `notify.{service_name}` används fortfarande
- Motivering: Gör meningsbyggnaden idiomatisk och behåller åtgärdens tekniska namn.
- Status: sparad och återläst via Lokalise API.

### `component::incomfort::entity::sensor::tap_temperature::name`

- Engelska: Tap temperature
- Före: Temperatur vid kranen
- Efter: Tappvarmvattentemperatur
- Motivering: Home Assistants integrationsdokumentation bekräftar att sensorn visar tappvattnets temperatur.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::config::step::user::description`

- Engelska: Select the brand of the softener and fill in your softener mobile app credentials
- Före: Välj vattenavhärdarens varumärke och ange inloggningsuppgifterna för dess mobilapp.
- Efter: Välj varumärke för vattenavhärdaren och ange uppgifterna till mobilappen som används för att övervaka den.
- Motivering: Gör det tydligt att uppgifterna gäller appen för övervakning och undviker en saknad genitivform i ordlistan.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::entity::sensor::salt_left_side_percentage::name`

- Engelska: Salt left side percentage
- Före: Salt på vänster sida (%)
- Efter: Salt kvar på vänster sida (%)
- Motivering: Gör sensorns betydelse tydlig och behåller vänster/höger-indelningen som integrationen använder.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::entity::sensor::salt_left_side_time_remaining::name`

- Engelska: Salt left side time remaining
- Före: Återstående tid för salt på vänster sida
- Efter: Tid tills saltet på vänster sida tar slut
- Motivering: Förtydligar vad den återstående tiden avser.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::entity::sensor::salt_right_side_percentage::name`

- Engelska: Salt right side percentage
- Före: Salt på höger sida (%)
- Efter: Salt kvar på höger sida (%)
- Motivering: Gör sensorns betydelse tydlig och behåller vänster/höger-indelningen som integrationen använder.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::entity::sensor::salt_right_side_time_remaining::name`

- Engelska: Salt right side time remaining
- Före: Återstående tid för salt på höger sida
- Efter: Tid tills saltet på höger sida tar slut
- Motivering: Förtydligar vad den återstående tiden avser.
- Status: sparad och återläst via Lokalise API.

### `component::aquacell::entity::sensor::wi_fi_strength::name`

- Engelska: Wi-Fi strength
- Före: Wi-Fi-styrka
- Efter: Wi-Fi-signalstyrka
- Motivering: Förtydligar att styrkan avser Wi-Fi-signalen.
- Status: sparad och återläst via Lokalise API.

### `component::vicare::entity::sensor::photovoltaic_energy_production_this_month::name`

- Engelska: PV energy production this month
- Före: Solceller energiproduktion denna månad
- Efter: Solcellernas energiproduktion den här månaden
- Motivering: Rättar svensk ordföljd och gör tidsperioden naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::vicare::entity::sensor::photovoltaic_energy_production_this_week::name`

- Engelska: PV energy production this week
- Före: Solceller energiproduktion denna vecka
- Efter: Solcellernas energiproduktion den här veckan
- Motivering: Rättar svensk ordföljd och gör tidsperioden naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::vicare::entity::sensor::photovoltaic_energy_production_total::name`

- Engelska: PV energy production total
- Före: Solceller energiproduktion totalt
- Efter: Solcellernas totala energiproduktion
- Motivering: Rättar svensk ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::roon::entity::event::volume::state_attributes::event_type::state::mute_toggle`

- Engelska: Mute toggle
- Före: Slå på/av ljudet
- Efter: Växla ljud av/på
- Motivering: Uttrycker att händelsen växlar ljudet mellan av och på.
- Status: sparad och återläst via Lokalise API.

### `component::azure_data_explorer::config::step::user::data::cluster_ingest_uri`

- Engelska: Cluster ingestion URI
- Före: Klusterinmatnings-URI
- Efter: URI för klusterinmatning
- Motivering: Gör sammansättningen lättare att läsa och behåller URI som etablerad teknisk förkortning.
- Status: sparad och återläst via Lokalise API.

### `component::azure_data_explorer::config::step::user::data::use_queued_ingestion`

- Engelska: Use queued ingestion
- Före: Använd köad inmatning
- Efter: Använd köad datainmatning
- Motivering: Förtydligar att ingestion avser inmatning av data.
- Status: sparad och återläst via Lokalise API.

### `component::light::common::field_brightness_pct_description`

- Engelska: Number indicating the percentage of full brightness, where 0 turns the light off, 1 is the minimum brightness, and 100 is the maximum brightness.
- Före: Tal som anger procentandelen av full ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 100 är den maximala ljusstyrkan.
- Efter: Tal som anger ljusstyrkan i procent av maxvärdet, där 0 släcker lampan, 1 är lägsta ljusstyrkan och 100 är högsta ljusstyrkan.
- Motivering: Gör det tydligt att värdet är ett procenttal och använder konsekventa superlativ.
- Status: sparad och återläst via Lokalise API.

### `component::light::common::field_brightness_step_description`

- Engelska: Change brightness by an amount.
- Före: Ändra ljusstyrkan med ett belopp.
- Efter: Ändra ljusstyrkan med det angivna värdet.
- Motivering: Ersätter det vaga ”ett belopp” med en tydlig hänvisning till indatavärdet.
- Status: sparad och återläst via Lokalise API.

### `component::light::common::field_color_name_description`

- Engelska: A human-readable color name.
- Före: Ett mänskligt läsbart färgnamn.
- Efter: Ett färgnamn som är lätt att läsa och förstå.
- Motivering: Ersätter den engelskpåverkade frasen ”mänskligt läsbart”.
- Status: sparad och återläst via Lokalise API.

### `component::light::common::field_hs_color_description`

- Engelska: Color in hue/sat format. A list of two integers. Hue is 0-360 and Sat is 0-100.
- Före: Färg i nyans-/mättnadsformat. En lista med två heltal: nyans 0–360 och mättnad 0–100.
- Efter: Färg i nyans-/mättnadsformat. En lista med två heltal: nyans 0–360 och mättnad 0–100.
- Motivering: Jämnar ut terminologin och behåller båda intervallen och datatypen.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

35 poster verifierades mot aktuell källa och lämnades oförändrade. Nycklar och värden finns i `2026-11-30-reviewed-core-gap-0190-position-23318-23437-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 32 referenskanter verifierades live mot respektive ägare; samtliga engelska och svenska värden stämde. Referenslista: `2026-11-30-reviewed-core-gap-0190-position-23318-23437-references.json`. Alla 15 nycklar som saknas i källrevisionen är tidigare dokumenterade. Befintliga mål behölls och markerades `source-path-follow-up` i rapporten och TMX; ingen ersättningskälla antogs. Lista: `2026-11-30-reviewed-core-gap-0190-position-23318-23437-source-absent.json`.

## Verktyg och terminologi

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar på förslagen. Hunspell-träffarna var platshållare, produkt-/tekniska namn och en bindestrecksuppdelning, inte vanliga felstavade svenska ord. Ingen ordlisteändring behövdes. Home Assistants dokumentation bekräftar att Intergas-sensorn mäter tappvattentemperatur och att AquaCell visar salt kvar samt tid till 0 %. `Växla ljud av/på` stöds av den granskade svenska Foss-terminologin.

## Home Assistant-minne

Kanonisk TMX uppdaterades med alla 120 positioner och retroaktiva rättelser där Lokalise-ID:t matchar. Validering: **62,183 enheter** (61,000 Lokalise-ID, 1,183 äldre källnycklar). Format- och provenancevalideringen godkändes. SHA-256: `b9e743ff997e90789e9f9d25f255ea8f3253b4cb460a4f10c580d24abd905839`.

## Framsteg

Nästa position: **23,438**. Återstår i den uppdaterade listan med 77,854 nycklar: **54,417 positioner**. Core-granskningen fortsätter.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Home Assistant: Intergas gateway](https://www.home-assistant.io/integrations/incomfort)
- [Home Assistant: AquaCell](https://www.home-assistant.io/integrations/aquacell)
- [Lokalise API: Update a translation](https://developers.lokalise.com/reference/update-a-translation)
