# Home Assistant Core, batch 98: position 12398–12517

## Omfattning och verifiering

120 Lokalise-rader kontrollerades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 62 direkta källmatchningar, fyra referensrader och 54 historiska nycklar utan aktiv Core-källväg. Alla 54 historiska nycklar finns i tidigare full-core missing-audit. De 66 aktiva raderna saknade tidigare fullnyckelrapport.

16 översättningar i intervallet sparades via Lokalise API och lästes tillbaka. Dessutom rättades den delade källsträngen `component::local_file::config::step::user::data_description::file_path` utanför intervallet; dess alias uppdaterades automatiskt. MinIO-ägarens bucket-alias uppdaterades också; båda kontrollerades mot respektive ägare. Totalt 18 synliga strängar i intervallet ändrades när två delade referenser följde sina uppdaterade ägare; 48 aktiva värden behölls. Alla fyra referenser matchar efter uppdatering sina liveägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` utan fynd. Hunspell-sv har fått `bucket` och böjningar samt Litter-Robot, Mill, MinIO och sammansättningen Mill-enheter; 20/20 tester passerade. De enda undantagna stavningsfragmenten är `horizontal` och `vertical` inuti Core-attributnamnen `vane_horizontal_positions` och `vane_vertical_positions`. Ingen release skapades.

MinIO:s officiella dokumentation använder stavningen MinIO och beskriver buckets som behållare för objekt i objektlagring; Home Assistant/FOSS-termbanken behåller därför det vedertagna tekniska ordet bucket. Se [MinIO-dokumentationen](https://docs.min.io/aistor/administration/objects-and-versioning/).

## Aktuella nycklar

### 12398. `component::lifx::services::set_state::fields::infrared::description`
- Engelska: Automatic infrared level when light brightness is low.
- Befintlig svenska: Automatisk infrarödnivå när ljusstyrkan är låg.
- Granskad svenska: Automatisk infrarödnivå när lampans ljusstyrka är låg.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till att ljusstyrkan gäller lampan.

### 12399. `component::lifx::services::set_state::fields::infrared::name`
- Engelska: Infrared
- Befintlig svenska: Infraröd
- Granskad svenska: Infrarödnivå
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att fältet anger den infraröda nivån.

### 12400. `component::lifx::services::set_state::fields::power::description`
- Engelska: Turn the light on or off. Leave out to keep the power as it is.
- Befintlig svenska: Tänd eller släck lampan. Utelämna fältet för att behålla befintligt tillstånd.
- Granskad svenska: Tänd eller släck lampan. Utelämna fältet för att behålla befintligt tillstånd.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12401. `component::lifx::services::set_state::fields::power::name`
- Engelska: Power
- Befintlig svenska: Ström
- Granskad svenska: På/av
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Visar att fältet är ett av/på-val.

### 12402. `component::lifx::services::set_state::fields::transition::description`
- Engelska: Duration it takes to get to the final state.
- Befintlig svenska: Tiden det tar att nå det slutliga tillståndet.
- Granskad svenska: Tiden det tar att nå det slutliga tillståndet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12403. `component::lifx::services::set_state::fields::transition::name`
- Engelska: Transition
- Befintlig svenska: Övergång
- Granskad svenska: Övergång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12404. `component::lifx::services::set_state::fields::zones::description`
- Engelska: List of zone numbers to affect (8 per LIFX Z, starts at 0).
- Befintlig svenska: Lista över zonnummer som ska påverkas (8 per LIFX Z, börjar på 0).
- Granskad svenska: Lista över zonnummer som ska påverkas (8 per LIFX Z, börjar på 0).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12405. `component::lifx::services::set_state::fields::zones::name`
- Engelska: Zones
- Befintlig svenska: Zoner
- Granskad svenska: Zoner
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12406. `component::lifx::services::set_state::name`
- Engelska: Set state
- Befintlig svenska: Ställ in tillstånd
- Granskad svenska: Ställ in tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12407. `component::litterrobot::services::set_sleep_mode::description`
- Engelska: Sets the sleep mode and start time.
- Befintlig svenska: Ställer in viloläge och starttid.
- Granskad svenska: Ställer in viloläge och starttid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12408. `component::litterrobot::services::set_sleep_mode::fields::enabled::description`
- Engelska: Whether sleep mode should be enabled.
- Befintlig svenska: Om viloläge ska vara aktiverat.
- Granskad svenska: Om viloläge ska vara aktiverat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12409. `component::litterrobot::services::set_sleep_mode::fields::enabled::name`
- Engelska: Enabled
- Befintlig svenska: Aktiverad
- Granskad svenska: Aktiverad
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12410. `component::litterrobot::services::set_sleep_mode::fields::start_time::description`
- Engelska: The start time at which the Litter-Robot will enter sleep mode and prevent an automatic clean cycle for 8 hours.
- Befintlig svenska: Starttiden då Litter-Robot går in i viloläge och förhindrar en automatisk rengöringscykel i 8 timmar.
- Granskad svenska: Starttid då Litter-Robot går in i viloläge och inte kör någon automatisk rengöringscykel under 8 timmar.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör starttiden och åttatimmarsperioden tydliga.

### 12411. `component::litterrobot::services::set_sleep_mode::fields::start_time::name`
- Engelska: Start time
- Befintlig svenska: Starttid
- Granskad svenska: Starttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12412. `component::litterrobot::services::set_sleep_mode::name`
- Engelska: Set sleep mode
- Befintlig svenska: Ställ in viloläge
- Granskad svenska: Ställ in viloläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12413. `component::local_file::services::update_file_path::description`
- Engelska: Changes the file displayed by the camera.
- Befintlig svenska: Ändrar filen som kameran visar.
- Granskad svenska: Ändrar filen som kameran visar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12414. `component::local_file::services::update_file_path::fields::file_path::description`
- Engelska: The full path to the image file to be displayed. Be sure the path of the file is in the allowed paths, you can read more about this in the documentation.
- Befintlig svenska: Den fullständiga sökvägen till den bildfil som ska visas. Se till att sökvägen till filen finns med bland de tillåtna sökvägarna, du kan läsa mer om detta i dokumentationen.
- Granskad svenska: Fullständig sökväg till bildfilen som ska visas. Kontrollera att sökvägen finns bland de tillåtna sökvägarna. Mer information finns i dokumentationen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12415. `component::local_file::services::update_file_path::fields::file_path::name`
- Engelska: File path
- Befintlig svenska: Filens sökväg
- Granskad svenska: Filens sökväg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12416. `component::local_file::services::update_file_path::name`
- Engelska: Update file path
- Befintlig svenska: Uppdatera filens sökväg
- Granskad svenska: Uppdatera filens sökväg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12439. `component::lyric::services::set_hold_time::description`
- Engelska: Sets the time period to keep the temperature and override the schedule.
- Befintlig svenska: Ställer in tidsperioden för att hålla temperaturen och åsidosätta schemat.
- Granskad svenska: Ställer in hur länge temperaturen ska hållas och schemat vara åsidosatt.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar hur länge temperaturen hålls och schemat åsidosätts.

### 12440. `component::lyric::services::set_hold_time::fields::time_period::description`
- Engelska: Duration for which to override the schedule.
- Befintlig svenska: Varaktighet för att åsidosätta schemat.
- Granskad svenska: Varaktighet för att åsidosätta schemat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12441. `component::lyric::services::set_hold_time::fields::time_period::name`
- Engelska: Time period
- Befintlig svenska: Tidsperiod
- Granskad svenska: Tidsperiod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12442. `component::lyric::services::set_hold_time::name`
- Engelska: Set hold time
- Befintlig svenska: Ställ in hålltid
- Granskad svenska: Ställ in hålltiden
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Bestämd form passar för den inställda hålltiden.

### 12443. `component::matrix::services::send_message::description`
- Engelska: Sends message to target room(s).
- Befintlig svenska: Skickar meddelande till ett eller flera rum.
- Granskad svenska: Skickar meddelande till ett eller flera rum.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12444. `component::matrix::services::send_message::fields::data::description`
- Engelska: Extended information of notification.
- Befintlig svenska: Utökad information för aviseringen.
- Granskad svenska: Utökad information för aviseringen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12445. `component::matrix::services::send_message::fields::data::name`
- Engelska: Data
- Befintlig svenska: Data
- Granskad svenska: Data
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12446. `component::matrix::services::send_message::fields::message::description`
- Engelska: The message to be sent.
- Befintlig svenska: Det meddelande som ska skickas.
- Granskad svenska: Det meddelande som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12447. `component::matrix::services::send_message::fields::message::name`
- Engelska: Message
- Befintlig svenska: Meddelande
- Granskad svenska: Meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12448. `component::matrix::services::send_message::fields::target::description`
- Engelska: A list of room(s) to send the message to.
- Befintlig svenska: En lista över rum att skicka meddelandet till.
- Granskad svenska: En lista över rum att skicka meddelandet till.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12449. `component::matrix::services::send_message::fields::target::name`
- Engelska: Target
- Befintlig svenska: Mål
- Granskad svenska: Rum
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Fältet anger vilka rum som ska ta emot meddelandet.

### 12450. `component::matrix::services::send_message::name`
- Engelska: Send message
- Befintlig svenska: Skicka meddelande
- Granskad svenska: Skicka meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12451. `component::media_extractor::services::play_media::description`
- Engelska: Downloads file from given URL.
- Befintlig svenska: Laddar ner fil från angiven URL.
- Granskad svenska: Laddar ner fil från angiven URL.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12452. `component::media_extractor::services::play_media::fields::media_content_id::description`
- Engelska: The ID of the content to play. Platform dependent.
- Befintlig svenska: ID för det innehåll som ska spelas upp. Beror på plattform.
- Granskad svenska: ID för det innehåll som ska spelas upp. Beror på plattform.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12453. `component::media_extractor::services::play_media::fields::media_content_id::name`
- Engelska: Media content ID
- Befintlig svenska: Mediainnehålls-ID
- Granskad svenska: ID för medieinnehåll
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den komprimerade sammansättningen med en tydlig svensk etikett.

### 12454. `component::media_extractor::services::play_media::fields::media_content_type::description`
- Engelska: The type of the content to play.
- Befintlig svenska: Typ av innehåll som ska spelas upp.
- Granskad svenska: Typ av innehåll som ska spelas upp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12455. `component::media_extractor::services::play_media::fields::media_content_type::name`
- Engelska: Media content type
- Befintlig svenska: Medieinnehållstyp
- Granskad svenska: Typ av medieinnehåll
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den komprimerade sammansättningen med en tydlig svensk etikett.

### 12456. `component::media_extractor::services::play_media::name`
- Engelska: Play media
- Befintlig svenska: Spela media
- Granskad svenska: Spela upp media
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder ett naturligt svenskt uttryck för medieuppspelning.

### 12457. `component::melcloud::services::set_vane_horizontal::description`
- Engelska: Sets horizontal vane position.
- Befintlig svenska: Ställer in horisontell lamellposition.
- Granskad svenska: Ställer in horisontell lamellposition.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12458. `component::melcloud::services::set_vane_horizontal::fields::position::description`
- Engelska: Horizontal vane position. Possible options can be found in the vane_horizontal_positions state attribute.
- Befintlig svenska: Horisontell lamellposition. Möjliga alternativ finns i tillståndsattributet vane_horizontal_positions.
- Granskad svenska: Horisontell lamellposition. Möjliga alternativ finns i tillståndsattributet vane_horizontal_positions.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12459. `component::melcloud::services::set_vane_horizontal::fields::position::name`
- Engelska: Position
- Befintlig svenska: Position
- Granskad svenska: Position
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12460. `component::melcloud::services::set_vane_horizontal::name`
- Engelska: Set vane horizontal
- Befintlig svenska: Ställ in horisontell lamell
- Granskad svenska: Ställ in horisontell lamellposition
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tjänsten ändrar lamellens position; det framgår av namnet.

### 12461. `component::melcloud::services::set_vane_vertical::description`
- Engelska: Sets vertical vane position.
- Befintlig svenska: Ställer in vertikal lamellposition.
- Granskad svenska: Ställer in vertikal lamellposition.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12462. `component::melcloud::services::set_vane_vertical::fields::position::description`
- Engelska: Vertical vane position. Possible options can be found in the vane_vertical_positions state attribute.
- Befintlig svenska: Vertikal lamellposition. Möjliga alternativ finns i tillståndsattributet vane_vertical_positions.
- Granskad svenska: Vertikal lamellposition. Möjliga alternativ finns i tillståndsattributet vane_vertical_positions.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12463. `component::melcloud::services::set_vane_vertical::fields::position::name`
- Engelska: Position
- Befintlig svenska: Position
- Granskad svenska: Position
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12464. `component::melcloud::services::set_vane_vertical::name`
- Engelska: Set vane vertical
- Befintlig svenska: Ställ in vertikal lamell
- Granskad svenska: Ställ in vertikal lamellposition
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tjänsten ändrar lamellens position; det framgår av namnet.

### 12497. `component::mill::services::set_room_temperature::description`
- Engelska: Sets Mill room temperatures.
- Befintlig svenska: Ställer in Mill-rumstemperaturer.
- Granskad svenska: Ställer in rumstemperaturer för Mill-enheter.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Formulerar relationen till Mill-enheter naturligt på svenska.

### 12498. `component::mill::services::set_room_temperature::fields::away_temp::description`
- Engelska: Room temperature in away mode
- Befintlig svenska: Rumstemperatur i bortaläge.
- Granskad svenska: Rumstemperatur i bortaläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12499. `component::mill::services::set_room_temperature::fields::away_temp::name`
- Engelska: Away temperature
- Befintlig svenska: Temperatur i bortaläge
- Granskad svenska: Temperatur i bortaläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12500. `component::mill::services::set_room_temperature::fields::comfort_temp::description`
- Engelska: Room temperature in comfort mode
- Befintlig svenska: Rumstemperatur i komfortläge.
- Granskad svenska: Rumstemperatur i komfortläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12501. `component::mill::services::set_room_temperature::fields::comfort_temp::name`
- Engelska: Comfort temperature
- Befintlig svenska: Temperatur i komfortläge
- Granskad svenska: Temperatur i komfortläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12502. `component::mill::services::set_room_temperature::fields::room_name::description`
- Engelska: Name of room to change.
- Befintlig svenska: Namn på rummet som ska ändras.
- Granskad svenska: Namn på rummet som ska ändras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12503. `component::mill::services::set_room_temperature::fields::room_name::name`
- Engelska: Room name
- Befintlig svenska: Rumsnamn
- Granskad svenska: Rumsnamn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12504. `component::mill::services::set_room_temperature::fields::sleep_temp::description`
- Engelska: Room temperature in sleep mode
- Befintlig svenska: Rumstemperatur i viloläge.
- Granskad svenska: Rumstemperatur i viloläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12505. `component::mill::services::set_room_temperature::fields::sleep_temp::name`
- Engelska: Sleep temperature
- Befintlig svenska: Temperatur i viloläge
- Granskad svenska: Temperatur i viloläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12506. `component::mill::services::set_room_temperature::name`
- Engelska: Set room temperature
- Befintlig svenska: Ställ in rumstemperatur
- Granskad svenska: Ställ in rumstemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12507. `component::minio::services::get::description`
- Engelska: Downloads file from Minio.
- Befintlig svenska: Laddar ner fil från Minio.
- Granskad svenska: Laddar ned en fil från MinIO.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till svensk artikel, väljer ned och rättar varumärket MinIO.

### 12508. `component::minio::services::get::fields::bucket::description`
- Engelska: Bucket to use.
- Befintlig svenska: Bucket att använda.
- Granskad svenska: Bucket som ska användas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ger en fullständig svensk fältbeskrivning; bucket är etablerad term för objektlagring.

### 12509. `component::minio::services::get::fields::bucket::name`
- Engelska: Bucket
- Befintlig svenska: Bucket
- Granskad svenska: Bucket
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12510. `component::minio::services::get::fields::file_path::description`
- Engelska: File path on local filesystem.
- Befintlig svenska: Filens sökväg på det lokala filsystemet.
- Granskad svenska: Filens sökväg på det lokala filsystemet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12511. `component::minio::services::get::fields::file_path::name`
- Engelska: File path
- Befintlig svenska: Filens sökväg
- Granskad svenska: Filens sökväg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12512. `component::minio::services::get::fields::key::description`
- Engelska: Object key of the file.
- Befintlig svenska: Filens objektnyckel.
- Granskad svenska: Filens objektnyckel.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12513. `component::minio::services::get::fields::key::name`
- Engelska: Key
- Befintlig svenska: Nyckel
- Granskad svenska: Nyckel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12514. `component::minio::services::get::name`
- Engelska: Get
- Befintlig svenska: Hämta
- Granskad svenska: Hämta
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12515. `component::minio::services::put::description`
- Engelska: Uploads file to Minio.
- Befintlig svenska: Laddar upp fil till Minio.
- Granskad svenska: Laddar upp en fil till MinIO.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till svensk artikel och rättar varumärket MinIO.

### 12516. `component::minio::services::put::fields::bucket::description`
- Engelska: Bucket to use.
- Befintlig svenska: Bucket att använda.
- Granskad svenska: Bucket som ska användas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12517. `component::minio::services::put::fields::bucket::name`
- Engelska: Bucket
- Befintlig svenska: Bucket
- Granskad svenska: Bucket
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

## Delad ägare uppdaterad retroaktivt

- Nyckel: `component::local_file::config::step::user::data_description::file_path`
- Befintlig svenska: Den fullständiga sökvägen till den bildfil som ska visas. Se till att sökvägen till filen finns med bland de tillåtna sökvägarna, du kan läsa mer om detta i dokumentationen.
- Föreslagen och sparad svenska: Fullständig sökväg till bildfilen som ska visas. Kontrollera att sökvägen finns bland de tillåtna sökvägarna. Mer information finns i dokumentationen.
- Motivering: Korrigerar kommatering utan att tappa kravet på tillåten sökväg eller dokumentationshänvisningen. API-readback verifierad; den delade tjänstesträngen följer ägaren.

## Historiska nycklar utan aktuell källväg

- Position 12417: `component::logi_circle::services::livestream_record::description` — `Takes a video recording from the camera's livestream.` → `Skapar en inspelning från kamerans livestream.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12418: `component::logi_circle::services::livestream_record::fields::duration::description` — `Recording duration.` → `Inspelningslängd.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12419: `component::logi_circle::services::livestream_record::fields::duration::name` — `Duration` → `Varaktighet`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12420: `component::logi_circle::services::livestream_record::fields::entity_id::description` — `Name(s) of entities to create recordings from.` → `Namn på entiteter som inspelningar ska skapas från.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12421: `component::logi_circle::services::livestream_record::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12422: `component::logi_circle::services::livestream_record::fields::filename::description` — `Template of a Filename. Variable is entity_id.` → `Mall för ett filnamn. Variabeln är entity_id.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12423: `component::logi_circle::services::livestream_record::fields::filename::name` — `File name` → `Filnamn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12424: `component::logi_circle::services::livestream_record::name` — `Livestream record` → `Spela in livestream`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12425: `component::logi_circle::services::livestream_snapshot::description` — `Takes a snapshot from the camera's livestream. Will wake the camera from sleep if required.` → `Tar en ögonblicksbild från kamerans livestream. Väcker kameran från viloläge om det behövs.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12426: `component::logi_circle::services::livestream_snapshot::fields::entity_id::description` — `Name(s) of entities to create snapshots from.` → `Namn på entiteter som ögonblicksbilder ska skapas från.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12427: `component::logi_circle::services::livestream_snapshot::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12428: `component::logi_circle::services::livestream_snapshot::fields::filename::description` — `Template of a Filename. Variable is entity_id.` → `Mall för ett filnamn. Variabeln är entity_id.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12429: `component::logi_circle::services::livestream_snapshot::fields::filename::name` — `File name` → `Filnamn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12430: `component::logi_circle::services::livestream_snapshot::name` — `Livestream snapshot` → `Ta ögonblicksbild från livestream`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12431: `component::logi_circle::services::set_config::description` — `Sets a configuration property.` → `Ställer in en konfigurationsegenskap.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12432: `component::logi_circle::services::set_config::fields::entity_id::description` — `Name(s) of entities to apply the operation mode to.` → `Namn på entiteter som driftläget ska tillämpas på.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12433: `component::logi_circle::services::set_config::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12434: `component::logi_circle::services::set_config::fields::mode::description` — `Operation mode. Allowed values: LED, RECORDING_MODE.` → `Driftläge. Tillåtna värden: LED, RECORDING_MODE.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12435: `component::logi_circle::services::set_config::fields::mode::name` — `Mode` → `Läge`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12436: `component::logi_circle::services::set_config::fields::value::description` — `Operation value.` → `Driftvärde.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12437: `component::logi_circle::services::set_config::fields::value::name` — `Value` → `Värde`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12438: `component::logi_circle::services::set_config::name` — `Set config` → `Ställ in konfiguration`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12465: `component::microsoft_face::services::create_group::description` — `Creates a new person group.` → `Skapar en ny persongrupp.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12466: `component::microsoft_face::services::create_group::fields::name::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12467: `component::microsoft_face::services::create_group::fields::name::name` — `Name` → `Namn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12468: `component::microsoft_face::services::create_group::name` — `Create group` → `Skapa grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12469: `component::microsoft_face::services::create_person::description` — `Creates a new person in the group.` → `Skapar en ny person i gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12470: `component::microsoft_face::services::create_person::fields::group::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12471: `component::microsoft_face::services::create_person::fields::group::name` — `Group` → `Grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12472: `component::microsoft_face::services::create_person::fields::name::description` — `Name of the person.` → `Namnet på personen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12473: `component::microsoft_face::services::create_person::fields::name::name` — `Name` → `Namn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12474: `component::microsoft_face::services::create_person::name` — `Create person` → `Skapa person`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12475: `component::microsoft_face::services::delete_group::description` — `Deletes a new person group.` → `Tar bort en persongrupp.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12476: `component::microsoft_face::services::delete_group::fields::name::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12477: `component::microsoft_face::services::delete_group::fields::name::name` — `Name` → `Namn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12478: `component::microsoft_face::services::delete_group::name` — `Delete group` → `Ta bort grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12479: `component::microsoft_face::services::delete_person::description` — `Deletes a person in the group.` → `Tar bort en person i gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12480: `component::microsoft_face::services::delete_person::fields::group::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12481: `component::microsoft_face::services::delete_person::fields::group::name` — `Group` → `Grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12482: `component::microsoft_face::services::delete_person::fields::name::description` — `Name of the person.` → `Namnet på personen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12483: `component::microsoft_face::services::delete_person::fields::name::name` — `Name` → `Namn`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12484: `component::microsoft_face::services::delete_person::name` — `Delete person` → `Ta bort person`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12485: `component::microsoft_face::services::face_person::description` — `Adds a new picture to a person.` → `Lägger till en ny bild på en person.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12486: `component::microsoft_face::services::face_person::fields::camera_entity::description` — `Camera to take a picture.` → `Kamera att ta en bild med.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12487: `component::microsoft_face::services::face_person::fields::camera_entity::name` — `Camera entity` → `Kameraentitet`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12488: `component::microsoft_face::services::face_person::fields::group::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12489: `component::microsoft_face::services::face_person::fields::group::name` — `Group` → `Grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12490: `component::microsoft_face::services::face_person::fields::person::description` — `Name of the person.` → `Namnet på personen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12491: `component::microsoft_face::services::face_person::fields::person::name` — `Person` → `Person`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12492: `component::microsoft_face::services::face_person::name` — `Face person` → `Lägg till ansikte för person`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12493: `component::microsoft_face::services::train_group::description` — `Trains a person group.` → `Tränar en persongrupp.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12494: `component::microsoft_face::services::train_group::fields::group::description` — `Name of the group.` → `Namn på gruppen.`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12495: `component::microsoft_face::services::train_group::fields::group::name` — `Group` → `Grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.
- Position 12496: `component::microsoft_face::services::train_group::name` — `Train group` → `Träna grupp`. Tidigare rapporterad i full-core missing-audit; aktuell Core har ingen aktiv källsträng.

## TMX och fortsatt status

TMX: 52808 poster (88 nya och 33 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `11b7425f85baa51f5ed2ef9c5347c8f23525280701340940d797b48f38a7b45d`.

Nästa position: **12518**. Core-granskningen fortsätter; omfattningen är inte färdig.
