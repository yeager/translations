# Home Assistant Core – batch 185 (Lokalise-positioner 22 718–22 837)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot Core-källan, tidigare rapporter, aktuell Lokalise-data och ägarsträngar. 66 matchar aktuell källtext, 34 är referenser och 20 tidigare rapporterade nycklar saknar fortfarande aktuell källväg. Samtliga 34 referenskanter kontrollerades live mot ägarens engelska och svenska värden. Av de 100 aktiva posterna hade tre tidigare rapportspår; de kontrollerades på nytt.

19 ändringar i intervallet sparades och API-lästes tillbaka. 47 direkta strängar verifierades oförändrade. Därutöver rättades en felaktig Waze-term retroaktivt utanför intervallet; även den sparades och återlästes. Tomma mål: 0; pluralnycklar: 0; platshållaravvikelser: 0. `svlang skrivregler --enable-interpunktion` hittade inga skrivregelfel. Hunspell flaggade endast engelska/kodidentifierare.

## Sparade ändringar i intervallet

### `component::habitica::exceptions::setup_rate_limit_exception::message`

- Engelska: Rate limit exceeded, try again in {retry_after} seconds
- Före: Anropsgränsen har överskridits, försök igen om {retry_after} sekunder
- Efter: Anropsgränsen har överskridits. Försök igen om {retry_after} sekunder.
- Kommentar: Delar upp två huvudsatser i stället för att binda ihop dem med komma.
- Status: sparad och återläst via Lokalise API.

### `component::yale_smart_alarm::exceptions::could_not_trigger_panic::message`

- Engelska: Could not trigger panic button for entity ID {entity_id}: {error}
- Före: Det gick inte att utlösa panikknappen för entitets-ID {entity_id}: {error}
- Efter: Det gick inte att aktivera panikknappen för entitets-ID {entity_id}: {error}
- Kommentar: Gör felmeddelandet idiomatiskt med aktivera för knappfunktionen.
- Status: sparad och återläst via Lokalise API.

### `component::sonos::exceptions::invalid_favorite::message`

- Engelska: Could not find a Sonos favorite: {name}
- Före: Kunde inte hitta en Sonos-favorit: {name}
- Efter: Det gick inte att hitta en Sonos-favorit: {name}
- Kommentar: Kompletterar felmeddelandet med svensk opersonlig konstruktion.
- Status: sparad och återläst via Lokalise API.

### `component::hydrawise::entity::sensor::daily_active_water_use::name`

- Engelska: Daily active water use
- Före: Daglig aktiv vattenanvändning
- Efter: Dagens vattenförbrukning vid aktiv bevattning
- Kommentar: Källkoden skiljer den aktiva bevattningens vattenförbrukning från inaktiv vattenförbrukning.
- Status: sparad och återläst via Lokalise API.

### `component::hydrawise::entity::sensor::daily_inactive_water_use::name`

- Engelska: Daily inactive water use
- Före: Daglig inaktiv vattenanvändning
- Efter: Dagens vattenförbrukning utan bevattning
- Kommentar: Källkoden definierar detta som den del av dygnets vattenförbrukning som inte gäller aktiv bevattning.
- Status: sparad och återläst via Lokalise API.

### `component::hydrawise::entity::sensor::daily_total_water_use::name`

- Engelska: Daily total water use
- Före: Daglig total vattenanvändning
- Efter: Dagens totala vattenförbrukning
- Kommentar: Rättar ordföljden i sensornamnet.
- Status: sparad och återläst via Lokalise API.

### `component::waze_travel_time::services::get_travel_times::fields::avoid_subscription_roads::description`

- Engelska: Whether to avoid subscription roads.
- Före: Om du vill undvika abonnemangsvägar.
- Efter: Om vägar som kräver vägavgiftsmärke eller abonnemang ska undvikas.
- Kommentar: Översätter subscription roads tydligt och konsekvent med Waze-inställningens vinjett-/abonnemangskontext.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::mode::state::cook`

- Engelska: Cooking
- Före: Kokar
- Efter: Tillagar
- Kommentar: Återger Anova-enhetens aktiva tillagningsläge som status, inte som om vattnet kokar.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::mode::state::low_water`

- Engelska: Low water
- Före: Lågt vatten
- Efter: Låg vattennivå
- Kommentar: Gör tillståndet tydligt som en låg nivå i vattenbadet.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::mode::state::provisioning`

- Engelska: Provisioning
- Före: Etablerar
- Efter: Konfigurerar
- Kommentar: Återger enhetens konfigurerings-/provisioneringsstatus med naturlig svensk verbform.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::mode::state::startup`

- Engelska: Startup
- Före: Uppstart
- Efter: Startar
- Kommentar: Gör uppstartsstatusen till en naturlig verbform.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::state::state::cooking`

- Engelska: Cooking
- Före: Kokar
- Efter: Tillagar
- Kommentar: Återger tillagningsstatusen; Kokar skulle felaktigt antyda att vattnet kokar.
- Status: sparad och återläst via Lokalise API.

### `component::anova::entity::sensor::state::state::maintaining`

- Engelska: Maintaining
- Före: Underhåller
- Efter: Håller temperaturen
- Kommentar: Anova håller den inställda temperaturen under sous-vide-tillagning; underhåller är en missvisande direktöversättning.
- Status: sparad och återläst via Lokalise API.

### `component::airgradient::entity::sensor::raw_nitrogen::name`

- Engelska: Raw NOx
- Före: Rådata för NOx
- Efter: Råvärde för NOx
- Kommentar: Sensorn visar ett enskilt råvärde, inte en samling rådata.
- Status: sparad och återläst via Lokalise API.

### `component::airgradient::entity::sensor::raw_total_volatile_organic_component::name`

- Engelska: Raw VOC
- Före: Rådata för VOC
- Efter: Råvärde för VOC
- Kommentar: Sensorn visar ett enskilt råvärde, inte en samling rådata.
- Status: sparad och återläst via Lokalise API.

### `component::file::config::error::not_allowed`

- Engelska: Access to the selected file path is not allowed
- Före: Åtkomst till den valda filsökvägen är inte tillåten
- Efter: Det är inte tillåtet att komma åt den valda filsökvägen.
- Kommentar: Gör felmeddelandet idiomatiskt.
- Status: sparad och återläst via Lokalise API.

### `component::file::config::step::notify::data_description::file_path`

- Engelska: A local file path to write the notification to
- Före: En lokal filsökväg för att skriva aviseringen till
- Efter: Lokal sökväg till filen där aviseringen ska sparas
- Kommentar: Rättar den tunga avslutningen skriva aviseringen till.
- Status: sparad och återläst via Lokalise API.

### `component::file::config::step::notify::description`

- Engelska: Set up a service that allows to write notification to a file.
- Före: Skapa en tjänst som gör det möjligt att skriva aviseringar till en fil.
- Efter: Skapa en tjänst som gör det möjligt att skriva aviseringar till en fil.
- Kommentar: Rättar den saknade artikeln och gör beskrivningen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::file::config::step::sensor::data_description::file_path`

- Engelska: The local file path to retrieve the sensor value from
- Före: Den lokala filsökvägen att hämta sensorvärdet från
- Efter: Lokal sökväg till filen där sensorvärdet hämtas
- Kommentar: Rättar den oidiomatiska konstruktionen filsökvägen att hämta ... från.
- Status: sparad och återläst via Lokalise API.

## Retroaktiv Waze-rättning

### `component::waze_travel_time::options::step::init::data::avoid_subscription_roads`

- Engelska: Avoid roads needing a vignette / subscription?
- Före: Undvik vägar som kräver vägmärke eller abonnemang?
- Efter: Undvik vägar som kräver vägavgiftsmärke eller abonnemang?
- Kommentar: En tidigare granskning översatte *vignette* som `vägmärke`, vilket betyder trafikskylt och är fel här. Waze avser vägavgiftsmärke/vinjett; Lokalise-ägaren rättades och API-lästes tillbaka. Referenssträngen i den aktuella batchen verifierades sedan mot den uppdaterade ägaren.
- Föregående felrapport: `Home-Assistant/Lokalise/2026-11-29-reviewed-core-gap-0024-position-03231-03353.md`.
- Den tidigare TM-texten har ersatts med den korrigerade ägartexten.

## Referenser och källvägar

Alla 34 referenskanter matchar live efter rättelserna. De 20 källösa nycklarna har redan uppföljningar i historiska rapporter; fullständiga nycklar och hänvisningar finns i `2026-11-30-reviewed-core-gap-0185-position-22718-22837-source-absent.json`.

Ordlistan `swedish-foss-terminology` rättades retroaktivt: HA/Waze-termen `vignette` ändrades från den felaktiga rekommendationen `vägmärke` till `vägavgiftsmärke`. JSONL, CSV och TBX synkroniserades och projektordlistans fullständiga kontroll passerade.

## Home Assistant-minne

Kanonisk TMX innehåller 61 716 validerade enheter: 60 533 Lokalise-ID och 1 183 äldre enheter. De 100 aktiva raderna i batchen samt den retroaktiva Waze-rättningen finns med. SHA-256: `51742fdea8a817ed617ed942053ec44c46e03c4d3fcf80bc5158fa4b5b196390`. Byte-identiska kopior sparas i `yeager/translations` och `yeager/swedish-tm`.

Lokalise-granskningsflaggan `is_reviewed` är skild från att spara text. API-försöket i batch 182 returnerade HTTP 403; den begränsningen kvarstår dokumenterad där.

## Framsteg

Nästa position: **22 838**. Återstår enligt den löpande indexräkningen: **55 013 positioner**. Core-granskningen pågår.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
