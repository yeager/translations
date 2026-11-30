# Home Assistant Core – batch 179 (Lokalise-positioner 21 998–22 117)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källa, tidigare rapporter, Home Assistant-TM och referensägare. 85 strängar matchar aktuell källtext direkt, 16 är referenser och 19 historiska nycklar saknar aktuell källväg. Samtliga 19 saknade nycklar har rapporterats tidigare och utesluts ur aktiv TMX. Inga aktiva mål är tomma; inga pluralnycklar eller platshållaravvikelser hittades.

16 aktuella huvudvärden sparades i Lokalise och API-lästes tillbaka. Två Husqvarna-eventalias utanför intervallet synkades automatiskt när deras ägare uppdaterades; båda lästes om och matchar nu. Alla 16 referenser i intervallet matchar efter uppdateringen. 85 andra aktiva mål behölls. Aktiv TMX omfattar 101 aktuella strängar samt de två uppdaterade retroaktiva aliasen.

## Ändrade strängar


### `component::ecovacs::entity::event::last_job::state_attributes::event_type::state::finished_with_warnings`

- EN: Finished with warnings
- Före: Färdig med varningar
- Efter: Slutfördes med varningar
- Skäl: Gör eventstatusen till en naturlig svensk dåtidsform för att ett städjobb slutfördes med varningar.
- Kontroll: sparad och API-avläst.

### `component::ecovacs::entity::event::last_job::state_attributes::event_type::state::manually_stopped`

- EN: Manually stopped
- Före: Manuellt stoppad
- Efter: Stoppades manuellt
- Skäl: Ersätter en könsbunden, ofullständig adjektivfras med en tydlig passiv eventstatus.
- Kontroll: sparad och API-avläst.

### `component::nut::config::step::reauth_confirm::description`

- EN: Re-authenticate NUT server at {host}:{port}
- Före: Återautentisera NUT-server på {host}:{port}
- Efter: Autentisera på nytt mot NUT-servern på {host}:{port}
- Skäl: Autentisera på nytt mot uttrycker idiomatisk svenska och tydliggör att användaren ska logga in mot servern.
- Kontroll: sparad och API-avläst.

### `component::motionblinds_ble::config::step::confirm::description`

- EN: What kind of blind is {display_name}?
- Före: Vilken typ av persienn är {display_name}?
- Efter: Vilken typ av gardin är {display_name}?
- Skäl: Persienn är för snävt eftersom svarsalternativen även omfattar gardin- och hissgardinstyper; gardin fungerar som överordnad kategori här.
- Kontroll: sparad och API-avläst.

### `component::motionblinds_ble::config::step::user::description`

- EN: Fill in the 4-character MAC code of your motor, for example F3ED or E3A6
- Före: Fyll i den 4-siffriga MAC-koden för din motor, till exempel F3ED eller E3A6
- Efter: Ange motorns MAC-kod på fyra tecken, till exempel F3ED eller E3A6.
- Skäl: Källan säger fyra tecken, inte fyra siffror; exemplen F3ED och E3A6 bekräftar att MAC-koden innehåller bokstäver.
- Kontroll: sparad och API-avläst.

### `component::motionblinds_ble::selector::blind_type::options::honeycomb`

- EN: Honeycomb blind
- Före: Plisségardin
- Efter: Cellgardin
- Skäl: Cellgardin är en etablerad svensk term för honeycomb-gardinens bikakestruktur.
- Kontroll: sparad och API-avläst.

### `component::motionblinds_ble::selector::blind_type::options::roman`

- EN: Roman blind
- Före: Romersk persienn
- Efter: Hissgardin
- Skäl: Hissgardin är den idiomatiska svenska benämningen på den här gardintypen; romersk persienn är en direktöversättning.
- Kontroll: sparad och API-avläst.

### `component::motionblinds_ble::selector::blind_type::options::venetian_tilt_only`

- EN: Venetian blind (tilt-only)
- Före: Persienn (endast vinkelbar)
- Efter: Persienn (endast vinkling)
- Skäl: Vinkling anger att persiennen bara kan vinklas; vinkelbar beskriver egenskapen snarare än funktionstypen.
- Kontroll: sparad och API-avläst.

### `component::yolink::entity::sensor::water_meter_reading::name`

- EN: Water meter reading
- Före: Avläsning av vattenmätare
- Efter: Vattenmätarställning
- Skäl: Sensorn visar mätarställningen, inte själva avläsningsåtgärden; vattenmätarställning är den etablerade etiketten.
- Kontroll: sparad och API-avläst.

### `component::rova::issues::no_rova_area::description`

- EN: Rova does not collect at {address} anymore.

Please remove the integration.
- Före: Rova hämtar inte längre på {address}.

Ta bort integrationen.
- Efter: Rova hämtar inte längre avfall på {address}.

Ta bort integrationen.
- Skäl: Rova hämtar avfall; att lägga till avfall gör objektet tydligt och samordnar texten med den granskade Rova-konfigurationen.
- Kontroll: sparad och API-avläst.

### `component::rova::issues::no_rova_area::title`

- EN: Rova does not collect at this address anymore
- Före: Rova hämtar inte längre på denna adress
- Efter: Rova hämtar inte längre avfall på den här adressen
- Skäl: Preciserar att Rova inte längre hämtar avfall och använder naturlig svensk adressfras.
- Kontroll: sparad och API-avläst.

### `component::sharkiq::exceptions::invalid_room::message`

- EN: The room {room} is unavailable to your vacuum. Make sure all rooms match the SharkClean app, including capitalization.
- Före: Rummet {room} är inte tillgängligt för din dammsugare. Se till att alla rum matchar SharkClean-appen, inklusive versaler.
- Efter: Rummet {room} är inte tillgängligt för dammsugaren. Kontrollera att rumsnamnen överensstämmer med dem i SharkClean-appen, även vad gäller stora och små bokstäver.
- Skäl: Förtydligar att det är rumsnamnen som ska stämma med appen och förklarar capitalization som stora och små bokstäver.
- Kontroll: sparad och API-avläst.

### `component::sharkiq::services::clean_room::description`

- EN: Cleans a specific user-defined room or set of rooms.
- Före: Rengör ett specifikt användardefinierat rum eller en uppsättning rum.
- Efter: Rengör ett visst användardefinierat rum eller flera rum.
- Skäl: Gör beskrivningen kortare och naturligare utan att ändra vad tjänsten kan städa.
- Kontroll: sparad och API-avläst.

### `component::energenie_power_sockets::config::step::user::title`

- EN: Searching for Energenie Power Sockets devices
- Före: Söker efter Energenie Power Sockets-enheter.
- Efter: Söker efter Energenie Power Sockets-enheter
- Skäl: Tar bort slutpunkt i en rubrik och bevarar produktnamnet.
- Kontroll: sparad och API-avläst.

### `component::husqvarna_automower::entity::sensor::error::state::alarm_mower_tilted`

- EN: Alarm! Mower tilted
- Före: Larm! Klipparen lutar
- Efter: Larm! Gräsklipparen lutar.
- Skäl: Samordnar med övriga gräsklipparlarm genom att ange gräsklipparen fullständigt och avsluta meningen konsekvent.
- Kontroll: sparad och API-avläst.

### `component::husqvarna_automower::entity::sensor::error::state::connection_changed`

- EN: Connection changed
- Före: Anslutning ändrad
- Efter: Anslutningen har ändrats
- Skäl: Gör etiketten till en fullständig statusfras i stället för den telegramliknande nominalfrasen.
- Kontroll: sparad och API-avläst.

## Retroaktiv TM-uppdatering

Följande Husqvarna-eventalias refererar till de ändrade sensorägarna. Lokalise synkade dem automatiskt. Båda livevärdena verifierades efter ägarändringen och TM-posterna uppdateras med samma värden:

- `component::husqvarna_automower::entity::event::message::state_attributes::event_type::state::alarm_mower_tilted`: `Larm! Klipparen lutar` → `Larm! Gräsklipparen lutar.` (ägare `component::husqvarna_automower::entity::sensor::error::state::alarm_mower_tilted`; automatiskt synkad och liveverifierad).
- `component::husqvarna_automower::entity::event::message::state_attributes::event_type::state::connection_changed`: `Anslutning ändrad` → `Anslutningen har ändrats` (ägare `component::husqvarna_automower::entity::sensor::error::state::connection_changed`; automatiskt synkad och liveverifierad).

## Referenser och osäkra fall

Alla 16 referenser i batchen hämtades om efter sparandet; engelsk källtext och svensk måltext matchar liveägaren. Husqvarna-aliasen utanför intervallet är också liveverifierade och dokumenterade i `retroactive-references.json`.

Husqvarnas källsuffix `curr`, `dir` och `drive` i klipphöjdskoderna behålls oförändrade eftersom den tillgängliga produktdokumentationen inte förklarar suffixen var för sig. Källorna bekräftar att koderna gäller problem med klipphöjdens rörelse. Följ upp med Husqvarna innan suffixen byggs ut i svensk text.

## Verktyg och validering

`svlang skrivregler` hittade inga skrivregelfel. Hunspell flaggade endast produkt-/servernamn, exempelvärden för MAC-kod och platshållarfragment; inga svenska felstavningar hittades och inga ord lades till i hunspell-sv. Home Assistant-TM gav en förhandlad term för en historisk Ollama-nyckel utanför aktuell källväg; den lämnades orörd.

## Källor

- [Home Assistant Core vid granskad källrevision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components).
- [Home Assistant Motionblinds Bluetooth](https://www.home-assistant.io/integrations/motionblinds_ble/) för produktkategorier och tiltfunktion.
- [Motionblinds produktkategorier](https://motionblinds.com/products).
- [Somfy Sverige: plissé- och cellgardiner](https://www.somfy.se/koeprad/solskydd-for-takfonster).
- [Husqvarna Automower Connect API statusbeskrivningar](https://developer.husqvarnagroup.cloud/apis/automower-connect-api?tab=status%20description%20and%20error%20codes).

## Kvarstående uppföljning

Nästa granskade position: **22 118** (55 732 indexpositioner återstår i den aktuella genomgången). De 19 saknade källvägarna är dokumenterade historiska nycklar, utan att räknas som aktuell Core-text. Husqvarna-suffixen `curr`, `dir` och `drive` kvarstår som termuppföljning. Se `source-absent.json` och `review.json` för fullständig nyckellista och tidigare rapporthänvisningar.
