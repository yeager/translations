# Home Assistant Core – avstämning av källnycklar mot Lokalise

- Aktuell HA Core-källrevision: `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`; 68 753 strängar via Home Assistants egen `generate_upload_data`-laddare; Lokalise har 77 997 nycklar.
- Den råa nyckelvägsjämförelsen fann 203 skillnader, men det betyder inte att 203 översättningar saknas. Varje skillnad klassificerades och kontrollerades mot Lokalise-API:t och tidigare rapporter.
- **198** strängar finns redan på svenska under Lokalise-nycklar med ett extra kolon före alternativvärdet (`:::`). Alla 198 aktuella engelska värden matchar dagens Core-källa; alla svenska mål är icke-tomma och `is_unverified=false`. Två befintliga svenska texter har förbättrats efter 29 november och deras nuvarande API-värden skrivs till TM. Nyckelnamnen kan inte rättas med nuvarande behörighet.
- **4** källblad täcks av befintliga liveägare/pluralnycklar: Denon `other`, Light RGBW-beskrivningen och Roborock `one`/`two`. Alla tre Lokalise-ägare återlästes; engelska och svenska finns, verifierade och icke-tomma.
- **1** faktisk nyckel saknas: LaMetric `Win 2`. Förslaget `Vinst 2` är sparat som lokalt förslag i TMX med status `locally-proposed-unsaved`; det är inte markerat som befintlig Lokalise-text.
- Effektiv källtäckning: 68 752 av 68 753 strängar (99,9985 %). Det återstår 198 felaktiga nyckelnamn att rätta och en nyckel att skapa; båda kräver `Manage keys`. Ett ofarligt tomt POST till `/keys` gav `403 Forbidden` och skapade inget ([Lokalises API-dokumentation](https://developers.lokalise.com/reference/create-keys)).
- Källinventeringens tidigare etikett ”203 saknade nycklar” var missvisande. Den är korrigerad i [aktuell status](../../CURRENT-STATUS-2026-12-01.md) och inventeringsfilen.

## 198 befintliga översättningar under felaktiga Lokalise-nyckelnamn

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::0`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::0` (key ID `497759001`; sv translation ID `4153407471`).
- Källtext: Off
- Svensk Lokalise-text: Av
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::1`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::1` (key ID `498409440`; sv translation ID `4160952642`).
- Källtext: 1 day
- Svensk Lokalise-text: 1 dag
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::180`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::180` (key ID `497759002`; sv translation ID `4153407532`).
- Källtext: 180 days
- Svensk Lokalise-text: 180 dagar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::30`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::30` (key ID `497759003`; sv translation ID `4153407593`).
- Källtext: 30 days
- Svensk Lokalise-text: 30 dagar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::7`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::7` (key ID `921209078`; sv translation ID `9560215466`).
- Källtext: 7 days
- Svensk Lokalise-text: 7 dagar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::8`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::8` (key ID `497759004`; sv translation ID `4153407654`).
- Källtext: 8 days
- Svensk Lokalise-text: 8 dagar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::90`
- Lokalise-nyckel: `component::airgradient::entity::select::co2_automatic_baseline_calibration::state:::90` (key ID `497759005`; sv translation ID `4153407715`).
- Källtext: 90 days
- Svensk Lokalise-text: 90 dagar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::0`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::0` (key ID `783031242`; sv translation ID `7455635614`).
- Källtext: Mode 0 - Splitter TX0/TX1 FRL5 VRR
- Svensk Lokalise-text: Läge 0 - Splitter TX0/TX1 FRL5 VRR
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::1`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::1` (key ID `783031243`; sv translation ID `7455635678`).
- Källtext: Mode 1 - Splitter TX0/TX1 UPSCALE FRL5
- Svensk Lokalise-text: Läge 1 – Splitter med uppskalning på TX0/TX1 (FRL5)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Aktuellt Lokalise-värde har ändrats efter 29 november; livekällan matchar och den nya texten förs in i HA-TM.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::2`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::2` (key ID `783031244`; sv translation ID `7455635742`).
- Källtext: Mode 2 - Matrix TMDS
- Svensk Lokalise-text: Läge 2 - Matris TMDS
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::3`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::3` (key ID `783031245`; sv translation ID `7455635806`).
- Källtext: Mode 3 - Matrix FRL->TMDS
- Svensk Lokalise-text: Läge 3 - Matris FRL->TMDS
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::4`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::4` (key ID `783031246`; sv translation ID `7455635870`).
- Källtext: Mode 4 - Matrix DOWNSCALE
- Svensk Lokalise-text: Läge 4 – Matris med nedskalning
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Aktuellt Lokalise-värde har ändrats efter 29 november; livekällan matchar och den nya texten förs in i HA-TM.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::opmode::state::5`
- Lokalise-nyckel: `component::hdfury::entity::select::opmode::state:::5` (key ID `783031247`; sv translation ID `7455635934`).
- Källtext: Mode 5 - Matrix RX0:FRL5 + RX1-3:TMDS
- Svensk Lokalise-text: Läge 5 - Matris RX0:FRL5 + RX1-3:TMDS
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx0::state::0`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx0::state:::0` (key ID `783031249`; sv translation ID `7455636062`).
- Källtext: Input 0
- Svensk Lokalise-text: Ingång 0
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx0::state::1`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx0::state:::1` (key ID `783031250`; sv translation ID `7455636126`).
- Källtext: Input 1
- Svensk Lokalise-text: Ingång 1
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx0::state::2`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx0::state:::2` (key ID `783031251`; sv translation ID `7455636190`).
- Källtext: Input 2
- Svensk Lokalise-text: Ingång 2
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx0::state::3`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx0::state:::3` (key ID `783031252`; sv translation ID `7455636254`).
- Källtext: Input 3
- Svensk Lokalise-text: Ingång 3
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx0::state::4`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx0::state:::4` (key ID `783031253`; sv translation ID `7455636318`).
- Källtext: Copy TX1
- Svensk Lokalise-text: Kopiera TX1
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx1::state::0`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx1::state:::0` (key ID `783031255`; sv translation ID `7455636446`).
- Källtext: Input 0
- Svensk Lokalise-text: Ingång 0
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx1::state::1`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx1::state:::1` (key ID `783031256`; sv translation ID `7455636510`).
- Källtext: Input 1
- Svensk Lokalise-text: Ingång 1
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx1::state::2`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx1::state:::2` (key ID `783031257`; sv translation ID `7455636574`).
- Källtext: Input 2
- Svensk Lokalise-text: Ingång 2
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx1::state::3`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx1::state:::3` (key ID `783031258`; sv translation ID `7455636638`).
- Källtext: Input 3
- Svensk Lokalise-text: Ingång 3
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::hdfury::entity::select::portseltx1::state::4`
- Lokalise-nyckel: `component::hdfury::entity::select::portseltx1::state:::4` (key ID `783031259`; sv translation ID `7455636702`).
- Källtext: Copy TX0
- Svensk Lokalise-text: Kopiera TX0
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::huawei_lte::entity::sensor::operator_search_mode::state::0`
- Lokalise-nyckel: `component::huawei_lte::entity::sensor::operator_search_mode::state:::0` (key ID `412455927`; sv translation ID `3285669390`).
- Källtext: Auto
- Svensk Lokalise-text: Auto
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::huawei_lte::entity::sensor::operator_search_mode::state::1`
- Lokalise-nyckel: `component::huawei_lte::entity::sensor::operator_search_mode::state:::1` (key ID `412455928`; sv translation ID `3285669450`).
- Källtext: Manual
- Svensk Lokalise-text: Manuell
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::music_assistant::entity::select::sleep::state::0`
- Lokalise-nyckel: `component::music_assistant::entity::select::sleep::state:::0` (key ID `836442905`; sv translation ID `8261877502`).
- Källtext: Off
- Svensk Lokalise-text: Av
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::music_assistant::entity::select::sleep::state::120`
- Lokalise-nyckel: `component::music_assistant::entity::select::sleep::state:::120` (key ID `836442906`; sv translation ID `8261877566`).
- Källtext: 120 minutes
- Svensk Lokalise-text: 120 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::music_assistant::entity::select::sleep::state::30`
- Lokalise-nyckel: `component::music_assistant::entity::select::sleep::state:::30` (key ID `836442907`; sv translation ID `8261877630`).
- Källtext: 30 minutes
- Svensk Lokalise-text: 30 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::music_assistant::entity::select::sleep::state::60`
- Lokalise-nyckel: `component::music_assistant::entity::select::sleep::state:::60` (key ID `836442908`; sv translation ID `8261877694`).
- Källtext: 60 minutes
- Svensk Lokalise-text: 60 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::music_assistant::entity::select::sleep::state::90`
- Lokalise-nyckel: `component::music_assistant::entity::select::sleep::state:::90` (key ID `836442909`; sv translation ID `8261877758`).
- Källtext: 90 minutes
- Svensk Lokalise-text: 90 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::select::bstmode::state::0`
- Lokalise-nyckel: `component::my_pv::entity::select::bstmode::state:::0` (key ID `946285338`; sv translation ID `9902336287`).
- Källtext: Off
- Svensk Lokalise-text: Av
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::select::bstmode::state::1`
- Lokalise-nyckel: `component::my_pv::entity::select::bstmode::state:::1` (key ID `946285339`; sv translation ID `9902336351`).
- Källtext: On
- Svensk Lokalise-text: På
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::select::bstmode::state::3`
- Lokalise-nyckel: `component::my_pv::entity::select::bstmode::state:::3` (key ID `946285340`; sv translation ID `9902336415`).
- Källtext: Relay
- Svensk Lokalise-text: Relä
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::select::bstmode::state::4`
- Lokalise-nyckel: `component::my_pv::entity::select::bstmode::state:::4` (key ID `946285341`; sv translation ID `9902336479`).
- Källtext: SELV relay
- Svensk Lokalise-text: SELV-relä
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::select::bstmode::state::5`
- Lokalise-nyckel: `component::my_pv::entity::select::bstmode::state:::5` (key ID `946285342`; sv translation ID `9902336543`).
- Källtext: AUX relay
- Svensk Lokalise-text: AUX-relä
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::cur_eth_mode::state::0`
- Lokalise-nyckel: `component::my_pv::entity::sensor::cur_eth_mode::state:::0` (key ID `946336313`; sv translation ID `9903093178`).
- Källtext: LAN
- Svensk Lokalise-text: LAN
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::cur_eth_mode::state::1`
- Lokalise-nyckel: `component::my_pv::entity::sensor::cur_eth_mode::state:::1` (key ID `946336314`; sv translation ID `9903093242`).
- Källtext: WLAN
- Svensk Lokalise-text: WLAN
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::cur_eth_mode::state::2`
- Lokalise-nyckel: `component::my_pv::entity::sensor::cur_eth_mode::state:::2` (key ID `946336315`; sv translation ID `9903093306`).
- Källtext: AP
- Svensk Lokalise-text: AP
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::0`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::0` (key ID `946336322`; sv translation ID `9903093754`).
- Källtext: Standby
- Svensk Lokalise-text: Viloläge
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::1`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::1` (key ID `946336323`; sv translation ID `9903093818`).
- Källtext: Heat
- Svensk Lokalise-text: Värme
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::2`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::2` (key ID `946336324`; sv translation ID `9903093882`).
- Källtext: Boost
- Svensk Lokalise-text: Boost
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::3`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::3` (key ID `946336325`; sv translation ID `9903093946`).
- Källtext: Heating finished
- Svensk Lokalise-text: Uppvärmningen är klar
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::4`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::4` (key ID `946336326`; sv translation ID `9903094010`).
- Källtext: No connection / Disabled
- Svensk Lokalise-text: Ingen anslutning/inaktiverad
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::5`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::5` (key ID `946336327`; sv translation ID `9903094074`).
- Källtext: Failure
- Svensk Lokalise-text: Fel
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::screen_mode_flag::state::6`
- Lokalise-nyckel: `component::my_pv::entity::sensor::screen_mode_flag::state:::6` (key ID `946336328`; sv translation ID `9903094138`).
- Källtext: Block active
- Svensk Lokalise-text: Blockering aktiv
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::wifi_signal::state::0`
- Lokalise-nyckel: `component::my_pv::entity::sensor::wifi_signal::state:::0` (key ID `946336340`; sv translation ID `9903094906`).
- Källtext: Poor
- Svensk Lokalise-text: Mycket svag
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::wifi_signal::state::1`
- Lokalise-nyckel: `component::my_pv::entity::sensor::wifi_signal::state:::1` (key ID `946336341`; sv translation ID `9903094970`).
- Källtext: Low
- Svensk Lokalise-text: Svag
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::wifi_signal::state::2`
- Lokalise-nyckel: `component::my_pv::entity::sensor::wifi_signal::state:::2` (key ID `946336342`; sv translation ID `9903095034`).
- Källtext: Average
- Svensk Lokalise-text: Medel
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::wifi_signal::state::3`
- Lokalise-nyckel: `component::my_pv::entity::sensor::wifi_signal::state:::3` (key ID `946336343`; sv translation ID `9903095098`).
- Källtext: Good
- Svensk Lokalise-text: Bra
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::my_pv::entity::sensor::wifi_signal::state::4`
- Lokalise-nyckel: `component::my_pv::entity::sensor::wifi_signal::state:::4` (key ID `946336344`; sv translation ID `9903095162`).
- Källtext: Strong
- Svensk Lokalise-text: Stark
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::0`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::0` (key ID `552560196`; sv translation ID `4664391282`).
- Källtext: Disabled
- Svensk Lokalise-text: Inaktiverad
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::120`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::120` (key ID `552560197`; sv translation ID `4664391344`).
- Källtext: 2 minutes
- Svensk Lokalise-text: 2 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::15`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::15` (key ID `552560198`; sv translation ID `4664391406`).
- Källtext: 15 seconds
- Svensk Lokalise-text: 15 sekunder
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::1800`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::1800` (key ID `984980510`; sv translation ID `10410488620`).
- Källtext: 30 minutes
- Svensk Lokalise-text: 30 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::240`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::240` (key ID `552560199`; sv translation ID `4664391468`).
- Källtext: 4 minutes
- Svensk Lokalise-text: 4 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::30`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::30` (key ID `552560200`; sv translation ID `4664391530`).
- Källtext: 30 seconds
- Svensk Lokalise-text: 30 sekunder
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::300`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::300` (key ID `552560201`; sv translation ID `4664391592`).
- Källtext: 5 minutes
- Svensk Lokalise-text: 5 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::360`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::360` (key ID `895228379`; sv translation ID `9151837305`).
- Källtext: 6 minutes
- Svensk Lokalise-text: 6 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::5`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::5` (key ID `641720816`; sv translation ID `5686424393`).
- Källtext: 5 seconds
- Svensk Lokalise-text: 5 sekunder
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::60`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::60` (key ID `552560202`; sv translation ID `4664391654`).
- Källtext: 1 minute
- Svensk Lokalise-text: 1 minut
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::600`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::600` (key ID `895228380`; sv translation ID `9151837369`).
- Källtext: 10 minutes
- Svensk Lokalise-text: 10 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::schlage::entity::select::auto_lock_time::state::900`
- Lokalise-nyckel: `component::schlage::entity::select::auto_lock_time::state:::900` (key ID `984980511`; sv translation ID `10410488685`).
- Källtext: 15 minutes
- Svensk Lokalise-text: 15 minuter
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_anti_flicker::state::0`
- Lokalise-nyckel: `component::tuya::entity::select::basic_anti_flicker::state:::0` (key ID `289123900`; sv translation ID `2315632956`).
- Källtext: Disabled
- Svensk Lokalise-text: Inaktiverad
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_anti_flicker::state::1`
- Lokalise-nyckel: `component::tuya::entity::select::basic_anti_flicker::state:::1` (key ID `289123901`; sv translation ID `2315633017`).
- Källtext: 50 Hz
- Svensk Lokalise-text: 50 Hz
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_anti_flicker::state::2`
- Lokalise-nyckel: `component::tuya::entity::select::basic_anti_flicker::state:::2` (key ID `289123902`; sv translation ID `2315633078`).
- Källtext: 60 Hz
- Svensk Lokalise-text: 60 Hz
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_nightvision::state::0`
- Lokalise-nyckel: `component::tuya::entity::select::basic_nightvision::state:::0` (key ID `289123903`; sv translation ID `2315633139`).
- Källtext: Automatic
- Svensk Lokalise-text: Automatisk
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_nightvision::state::1`
- Lokalise-nyckel: `component::tuya::entity::select::basic_nightvision::state:::1` (key ID `289123904`; sv translation ID `2315633200`).
- Källtext: Off
- Svensk Lokalise-text: Av
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::basic_nightvision::state::2`
- Lokalise-nyckel: `component::tuya::entity::select::basic_nightvision::state:::2` (key ID `289123905`; sv translation ID `2315633261`).
- Källtext: On
- Svensk Lokalise-text: På
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::decibel_sensitivity::state::0`
- Lokalise-nyckel: `component::tuya::entity::select::decibel_sensitivity::state:::0` (key ID `289123906`; sv translation ID `2315633322`).
- Källtext: Low sensitivity
- Svensk Lokalise-text: Låg känslighet
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::decibel_sensitivity::state::1`
- Lokalise-nyckel: `component::tuya::entity::select::decibel_sensitivity::state:::1` (key ID `289123907`; sv translation ID `2315633383`).
- Källtext: High sensitivity
- Svensk Lokalise-text: Hög känslighet
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::ipc_work_mode::state::0`
- Lokalise-nyckel: `component::tuya::entity::select::ipc_work_mode::state:::0` (key ID `289123908`; sv translation ID `2315633444`).
- Källtext: Low power mode
- Svensk Lokalise-text: Lågströmsläge
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::ipc_work_mode::state::1`
- Lokalise-nyckel: `component::tuya::entity::select::ipc_work_mode::state:::1` (key ID `289123909`; sv translation ID `2315633505`).
- Källtext: Continuous working mode
- Svensk Lokalise-text: Kontinuerligt driftläge
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::motion_sensitivity::state::0`
- Lokalise-nyckel: `component::tuya::entity::select::motion_sensitivity::state:::0` (key ID `289123910`; sv translation ID `2315633566`).
- Källtext: Low
- Svensk Lokalise-text: Låg
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::motion_sensitivity::state::1`
- Lokalise-nyckel: `component::tuya::entity::select::motion_sensitivity::state:::1` (key ID `289123911`; sv translation ID `2315633627`).
- Källtext: Medium
- Svensk Lokalise-text: Medel
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::tuya::entity::select::motion_sensitivity::state::2`
- Lokalise-nyckel: `component::tuya::entity::select::motion_sensitivity::state:::2` (key ID `289123912`; sv translation ID `2315633688`).
- Källtext: High
- Svensk Lokalise-text: Hög
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::wled::entity::select::live_override::state::0`
- Lokalise-nyckel: `component::wled::entity::select::live_override::state:::0` (key ID `289123913`; sv translation ID `2315633749`).
- Källtext: Off
- Svensk Lokalise-text: Av
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::wled::entity::select::live_override::state::1`
- Lokalise-nyckel: `component::wled::entity::select::live_override::state:::1` (key ID `289123914`; sv translation ID `2315633810`).
- Källtext: On
- Svensk Lokalise-text: På
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::wled::entity::select::live_override::state::2`
- Lokalise-nyckel: `component::wled::entity::select::live_override::state:::2` (key ID `289123915`; sv translation ID `2315633871`).
- Källtext: Until device restarts
- Svensk Lokalise-text: Tills enheten startar om
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::0`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::0` (key ID `930901247`; sv translation ID `9688857697`).
- Källtext: No Operation (0)
- Svensk Lokalise-text: Ingen åtgärd (0)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::100`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::100` (key ID `930901248`; sv translation ID `9688857761`).
- Källtext: Humidity Control Setpoint (100)
- Svensk Lokalise-text: Börvärde för luftfuktighetsstyrning (100)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::102`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::102` (key ID `930901249`; sv translation ID `9688857825`).
- Källtext: Barrier Operator (102)
- Svensk Lokalise-text: Barriärstyrning (102)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::103`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::103` (key ID `930901250`; sv translation ID `9688857889`).
- Källtext: Network Management Installation and Maintenance (103)
- Svensk Lokalise-text: Nätverkshantering, installation och underhåll (103)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::104`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::104` (key ID `930901251`; sv translation ID `9688857953`).
- Källtext: Z/IP Naming and Location (104)
- Svensk Lokalise-text: Namngivning och plats i Z/IP (104)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::105`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::105` (key ID `930901252`; sv translation ID `9688858017`).
- Källtext: Mailbox (105)
- Svensk Lokalise-text: Brevlåda (105)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::106`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::106` (key ID `930901253`; sv translation ID `9688858081`).
- Källtext: Window Covering (106)
- Svensk Lokalise-text: Fönstertäckning (106)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::107`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::107` (key ID `930901254`; sv translation ID `9688858145`).
- Källtext: Irrigation (107)
- Svensk Lokalise-text: Bevattning (107)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::108`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::108` (key ID `930901255`; sv translation ID `9688858209`).
- Källtext: Supervision (108)
- Svensk Lokalise-text: Övervakning (108)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::109`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::109` (key ID `930901256`; sv translation ID `9688858273`).
- Källtext: Humidity Control Mode (109)
- Svensk Lokalise-text: Läge för luftfuktighetsstyrning (109)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::110`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::110` (key ID `930901257`; sv translation ID `9688858337`).
- Källtext: Humidity Control Operating State (110)
- Svensk Lokalise-text: Drifttillstånd för luftfuktighetsstyrning (110)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::111`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::111` (key ID `930901258`; sv translation ID `9688858401`).
- Källtext: Entry Control (111)
- Svensk Lokalise-text: Entréstyrning (111)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::112`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::112` (key ID `930901259`; sv translation ID `9688858465`).
- Källtext: Configuration (112)
- Svensk Lokalise-text: Konfiguration (112)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::113`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::113` (key ID `930901260`; sv translation ID `9688858529`).
- Källtext: Notification (113)
- Svensk Lokalise-text: Avisering (113)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::114`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::114` (key ID `930901261`; sv translation ID `9688858593`).
- Källtext: Manufacturer Specific (114)
- Svensk Lokalise-text: Tillverkarspecifik (114)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::115`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::115` (key ID `930901262`; sv translation ID `9688858657`).
- Källtext: Powerlevel (115)
- Svensk Lokalise-text: Effektnivå (115)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::116`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::116` (key ID `930901263`; sv translation ID `9688858721`).
- Källtext: Inclusion Controller (116)
- Svensk Lokalise-text: Inkluderingsstyrenhet (116)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::117`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::117` (key ID `930901264`; sv translation ID `9688858785`).
- Källtext: Protection (117)
- Svensk Lokalise-text: Skydd (117)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::118`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::118` (key ID `930901265`; sv translation ID `9688858849`).
- Källtext: Lock (118)
- Svensk Lokalise-text: Lås (118)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::119`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::119` (key ID `930901266`; sv translation ID `9688858913`).
- Källtext: Node Naming and Location (119)
- Svensk Lokalise-text: Namngivning och plats för nod (119)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::120`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::120` (key ID `930901267`; sv translation ID `9688858977`).
- Källtext: Node Provisioning (120)
- Svensk Lokalise-text: Nodprovisionering (120)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::121`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::121` (key ID `930901268`; sv translation ID `9688859041`).
- Källtext: Sound Switch (121)
- Svensk Lokalise-text: Ljudomkopplare (121)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::122`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::122` (key ID `930901269`; sv translation ID `9688859105`).
- Källtext: Firmware Update Meta Data (122)
- Svensk Lokalise-text: Metadata för uppdatering av inbyggd programvara (122)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::123`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::123` (key ID `930901270`; sv translation ID `9688859169`).
- Källtext: Grouping Name (123)
- Svensk Lokalise-text: Gruppnamn (123)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::124`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::124` (key ID `930901271`; sv translation ID `9688859233`).
- Källtext: Remote Association Activation (124)
- Svensk Lokalise-text: Aktivering av fjärrassociation (124)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::125`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::125` (key ID `930901272`; sv translation ID `9688859297`).
- Källtext: Remote Association Configuration (125)
- Svensk Lokalise-text: Konfiguration av fjärrassociation (125)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::126`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::126` (key ID `930901273`; sv translation ID `9688859361`).
- Källtext: Anti-Theft Unlock (126)
- Svensk Lokalise-text: Upplåsning av stöldskydd (126)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::128`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::128` (key ID `930901274`; sv translation ID `9688859425`).
- Källtext: Battery (128)
- Svensk Lokalise-text: Batteri (128)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::129`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::129` (key ID `930901275`; sv translation ID `9688859489`).
- Källtext: Clock (129)
- Svensk Lokalise-text: Klocka (129)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::130`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::130` (key ID `930901276`; sv translation ID `9688859553`).
- Källtext: Hail (130)
- Svensk Lokalise-text: Hälsning (130)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::132`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::132` (key ID `930901277`; sv translation ID `9688859617`).
- Källtext: Wake Up (132)
- Svensk Lokalise-text: Väckning (132)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::133`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::133` (key ID `930901278`; sv translation ID `9688859681`).
- Källtext: Association (133)
- Svensk Lokalise-text: Association (133)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::134`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::134` (key ID `930901279`; sv translation ID `9688859745`).
- Källtext: Version (134)
- Svensk Lokalise-text: Version (134)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::135`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::135` (key ID `930901280`; sv translation ID `9688859809`).
- Källtext: Indicator (135)
- Svensk Lokalise-text: Indikator (135)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::136`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::136` (key ID `930901281`; sv translation ID `9688859873`).
- Källtext: Proprietary (136)
- Svensk Lokalise-text: Egenutvecklad (136)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::137`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::137` (key ID `930901282`; sv translation ID `9688859937`).
- Källtext: Language (137)
- Svensk Lokalise-text: Språk (137)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::138`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::138` (key ID `930901283`; sv translation ID `9688860001`).
- Källtext: Time (138)
- Svensk Lokalise-text: Tid (138)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::139`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::139` (key ID `930901284`; sv translation ID `9688860065`).
- Källtext: Time Parameters (139)
- Svensk Lokalise-text: Tidsparametrar (139)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::140`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::140` (key ID `930901285`; sv translation ID `9688860129`).
- Källtext: Geographic Location (140)
- Svensk Lokalise-text: Geografisk plats (140)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::142`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::142` (key ID `930901286`; sv translation ID `9688860193`).
- Källtext: Multi Channel Association (142)
- Svensk Lokalise-text: Flerkanalsassociation (142)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::143`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::143` (key ID `930901287`; sv translation ID `9688860257`).
- Källtext: Multi Command (143)
- Svensk Lokalise-text: Flerkommando (143)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::144`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::144` (key ID `930901288`; sv translation ID `9688860321`).
- Källtext: Energy Production (144)
- Svensk Lokalise-text: Energiproduktion (144)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::145`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::145` (key ID `930901289`; sv translation ID `9688860385`).
- Källtext: Manufacturer Proprietary (145)
- Svensk Lokalise-text: Tillverkarens egenutvecklade (145)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::146`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::146` (key ID `930901290`; sv translation ID `9688860449`).
- Källtext: Screen Meta Data (146)
- Svensk Lokalise-text: Skärmmetadata (146)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::147`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::147` (key ID `930901291`; sv translation ID `9688860513`).
- Källtext: Screen Attributes (147)
- Svensk Lokalise-text: Skärmattribut (147)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::148`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::148` (key ID `930901292`; sv translation ID `9688860577`).
- Källtext: Simple AV Control (148)
- Svensk Lokalise-text: Enkel audiovisuell styrning (148)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::152`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::152` (key ID `930901293`; sv translation ID `9688860641`).
- Källtext: Security (152)
- Svensk Lokalise-text: Säkerhet (152)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::154`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::154` (key ID `930901294`; sv translation ID `9688860705`).
- Källtext: IP Configuration (154)
- Svensk Lokalise-text: Konfiguration av IP (154)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::155`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::155` (key ID `930901295`; sv translation ID `9688860769`).
- Källtext: Association Command Configuration (155)
- Svensk Lokalise-text: Konfiguration av associationskommando (155)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::156`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::156` (key ID `930901296`; sv translation ID `9688860833`).
- Källtext: Alarm Sensor (156)
- Svensk Lokalise-text: Larmsensor (156)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::157`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::157` (key ID `930901297`; sv translation ID `9688860897`).
- Källtext: Alarm Silence (157)
- Svensk Lokalise-text: Tysta larm (157)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::158`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::158` (key ID `930901298`; sv translation ID `9688860961`).
- Källtext: Sensor Configuration (158)
- Svensk Lokalise-text: Sensorkonfiguration (158)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::159`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::159` (key ID `930901299`; sv translation ID `9688861025`).
- Källtext: Security 2 (159)
- Svensk Lokalise-text: Säkerhet 2 (159)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::160`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::160` (key ID `930901300`; sv translation ID `9688861089`).
- Källtext: IR Repeater (160)
- Svensk Lokalise-text: IR-repeater (160)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::161`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::161` (key ID `930901301`; sv translation ID `9688861153`).
- Källtext: Authentication (161)
- Svensk Lokalise-text: Autentisering (161)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::162`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::162` (key ID `930901302`; sv translation ID `9688861217`).
- Källtext: Authentication Media Write (162)
- Svensk Lokalise-text: Skrivning till autentiseringsmedia (162)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::163`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::163` (key ID `930901303`; sv translation ID `9688861281`).
- Källtext: Generic Schedule (163)
- Svensk Lokalise-text: Allmänt schema (163)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::32`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::32` (key ID `930901304`; sv translation ID `9688861345`).
- Källtext: Basic (32)
- Svensk Lokalise-text: Grundläggande (32)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::33`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::33` (key ID `930901305`; sv translation ID `9688861409`).
- Källtext: Controller Replication (33)
- Svensk Lokalise-text: Styrenhetsreplikering (33)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::34`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::34` (key ID `930901306`; sv translation ID `9688861473`).
- Källtext: Application Status (34)
- Svensk Lokalise-text: Programstatus (34)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::35`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::35` (key ID `930901307`; sv translation ID `9688861537`).
- Källtext: Z/IP (35)
- Svensk Lokalise-text: Z/IP (35)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::37`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::37` (key ID `930901308`; sv translation ID `9688861601`).
- Källtext: Binary Switch (37)
- Svensk Lokalise-text: Binär brytare (37)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::38`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::38` (key ID `930901309`; sv translation ID `9688861665`).
- Källtext: Multilevel Switch (38)
- Svensk Lokalise-text: Flernivåbrytare (38)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::39`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::39` (key ID `930901310`; sv translation ID `9688861729`).
- Källtext: All Switch (39)
- Svensk Lokalise-text: Alla brytare (39)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::40`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::40` (key ID `930901311`; sv translation ID `9688861793`).
- Källtext: Binary Toggle Switch (40)
- Svensk Lokalise-text: Binär växlingsbrytare (40)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::41`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::41` (key ID `930901312`; sv translation ID `9688861857`).
- Källtext: Multilevel Toggle Switch (41)
- Svensk Lokalise-text: Flernivåväxlingsbrytare (41)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::43`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::43` (key ID `930901313`; sv translation ID `9688861921`).
- Källtext: Scene Activation (43)
- Svensk Lokalise-text: Scenaktivering (43)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::44`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::44` (key ID `930901314`; sv translation ID `9688861985`).
- Källtext: Scene Actuator Configuration (44)
- Svensk Lokalise-text: Konfiguration av scenställdon (44)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::45`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::45` (key ID `930901315`; sv translation ID `9688862049`).
- Källtext: Scene Controller Configuration (45)
- Svensk Lokalise-text: Konfiguration av scenstyrenhet (45)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::48`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::48` (key ID `930901316`; sv translation ID `9688862113`).
- Källtext: Binary Sensor (48)
- Svensk Lokalise-text: Binär sensor (48)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::49`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::49` (key ID `930901317`; sv translation ID `9688862177`).
- Källtext: Multilevel Sensor (49)
- Svensk Lokalise-text: Flernivåsensor (49)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::50`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::50` (key ID `930901318`; sv translation ID `9688862241`).
- Källtext: Meter (50)
- Svensk Lokalise-text: Mätare (50)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::51`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::51` (key ID `930901319`; sv translation ID `9688862305`).
- Källtext: Color Switch (51)
- Svensk Lokalise-text: Färgbrytare (51)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::52`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::52` (key ID `930901320`; sv translation ID `9688862369`).
- Källtext: Network Management Inclusion (52)
- Svensk Lokalise-text: Inkludering för nätverkshantering (52)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::53`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::53` (key ID `930901321`; sv translation ID `9688862433`).
- Källtext: Pulse Meter (53)
- Svensk Lokalise-text: Pulsmätare (53)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::54`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::54` (key ID `930901322`; sv translation ID `9688862497`).
- Källtext: Basic Tariff Information (54)
- Svensk Lokalise-text: Grundläggande tariffinformation (54)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::55`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::55` (key ID `930901323`; sv translation ID `9688862561`).
- Källtext: HRV Status (55)
- Svensk Lokalise-text: HRV-status (55)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::57`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::57` (key ID `930901324`; sv translation ID `9688862625`).
- Källtext: HRV Control (57)
- Svensk Lokalise-text: HRV-styrning (57)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::58`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::58` (key ID `930901325`; sv translation ID `9688862689`).
- Källtext: Demand Control Plan Configuration (58)
- Svensk Lokalise-text: Konfiguration av behovsstyrningsplan (58)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::59`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::59` (key ID `930901326`; sv translation ID `9688862753`).
- Källtext: Demand Control Plan Monitor (59)
- Svensk Lokalise-text: Övervakning av behovsstyrningsplan (59)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::60`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::60` (key ID `930901327`; sv translation ID `9688862817`).
- Källtext: Meter Table Configuration (60)
- Svensk Lokalise-text: Konfiguration av mätartabell (60)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::61`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::61` (key ID `930901328`; sv translation ID `9688862881`).
- Källtext: Meter Table Monitor (61)
- Svensk Lokalise-text: Övervakning av mätartabell (61)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::62`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::62` (key ID `930901329`; sv translation ID `9688862945`).
- Källtext: Meter Table Push Configuration (62)
- Svensk Lokalise-text: Pushkonfiguration för mätartabell (62)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::63`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::63` (key ID `930901330`; sv translation ID `9688863009`).
- Källtext: Prepayment (63)
- Svensk Lokalise-text: Förskottsbetalning (63)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::64`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::64` (key ID `930901331`; sv translation ID `9688863073`).
- Källtext: Thermostat Mode (64)
- Svensk Lokalise-text: Termostatläge (64)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::65`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::65` (key ID `930901332`; sv translation ID `9688863137`).
- Källtext: Prepayment Encapsulation (65)
- Svensk Lokalise-text: Inkapsling av förskottsbetalning (65)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::66`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::66` (key ID `930901333`; sv translation ID `9688863201`).
- Källtext: Thermostat Operating State (66)
- Svensk Lokalise-text: Termostatens driftstatus (66)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::67`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::67` (key ID `930901334`; sv translation ID `9688863265`).
- Källtext: Thermostat Setpoint (67)
- Svensk Lokalise-text: Termostatens börvärde (67)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::68`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::68` (key ID `930901335`; sv translation ID `9688863329`).
- Källtext: Thermostat Fan Mode (68)
- Svensk Lokalise-text: Termostatens fläktläge (68)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::69`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::69` (key ID `930901336`; sv translation ID `9688863393`).
- Källtext: Thermostat Fan State (69)
- Svensk Lokalise-text: Termostatens fläktstatus (69)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::70`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::70` (key ID `930901337`; sv translation ID `9688863457`).
- Källtext: Climate Control Schedule (70)
- Svensk Lokalise-text: Schema för klimatstyrning (70)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::71`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::71` (key ID `930901338`; sv translation ID `9688863521`).
- Källtext: Thermostat Setback (71)
- Svensk Lokalise-text: Termostatens temperatursänkning (71)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::72`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::72` (key ID `930901339`; sv translation ID `9688863585`).
- Källtext: Rate Table Configuration (72)
- Svensk Lokalise-text: Konfiguration av pristabell (72)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::73`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::73` (key ID `930901340`; sv translation ID `9688863649`).
- Källtext: Rate Table Monitor (73)
- Svensk Lokalise-text: Övervakning av pristabell (73)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::74`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::74` (key ID `930901341`; sv translation ID `9688863713`).
- Källtext: Tariff Table Configuration (74)
- Svensk Lokalise-text: Konfiguration av tarifftabell (74)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::75`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::75` (key ID `930901342`; sv translation ID `9688863777`).
- Källtext: Tariff Table Monitor (75)
- Svensk Lokalise-text: Övervakning av tarifftabell (75)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::76`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::76` (key ID `930901343`; sv translation ID `9688863841`).
- Källtext: Door Lock Logging (76)
- Svensk Lokalise-text: Loggning av dörrlås (76)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::77`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::77` (key ID `930901344`; sv translation ID `9688863905`).
- Källtext: Network Management Basic Node (77)
- Svensk Lokalise-text: Grundnod för nätverkshantering (77)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::78`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::78` (key ID `930901345`; sv translation ID `9688863969`).
- Källtext: Schedule Entry Lock (78)
- Svensk Lokalise-text: Låsning av schemapost (78)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::79`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::79` (key ID `930901346`; sv translation ID `9688864033`).
- Källtext: Z/IP 6LoWPAN (79)
- Svensk Lokalise-text: Z/IP 6LoWPAN (79)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::80`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::80` (key ID `930901347`; sv translation ID `9688864097`).
- Källtext: Basic Window Covering (80)
- Svensk Lokalise-text: Grundläggande styrning av fönsterskydd (80)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::81`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::81` (key ID `930901348`; sv translation ID `9688864161`).
- Källtext: Move To Position Window Covering (81)
- Svensk Lokalise-text: Flytta fönsterskydd till position (81)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::82`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::82` (key ID `930901349`; sv translation ID `9688864225`).
- Källtext: Network Management Proxy (82)
- Svensk Lokalise-text: Proxy för nätverkshantering (82)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::83`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::83` (key ID `930901350`; sv translation ID `9688864289`).
- Källtext: Schedule (83)
- Svensk Lokalise-text: Schema (83)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::84`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::84` (key ID `930901351`; sv translation ID `9688864353`).
- Källtext: Network Management Primary (84)
- Svensk Lokalise-text: Primär nätverkshantering (84)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::85`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::85` (key ID `930901352`; sv translation ID `9688864417`).
- Källtext: Transport Service (85)
- Svensk Lokalise-text: Transporttjänst (85)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::86`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::86` (key ID `930901353`; sv translation ID `9688864481`).
- Källtext: CRC-16 Encapsulation (86)
- Svensk Lokalise-text: CRC-16-inkapsling (86)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::87`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::87` (key ID `930901354`; sv translation ID `9688864545`).
- Källtext: Application Capability (87)
- Svensk Lokalise-text: Programfunktion (87)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::88`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::88` (key ID `930901355`; sv translation ID `9688864609`).
- Källtext: Z/IP ND (88)
- Svensk Lokalise-text: Z/IP ND (88)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::89`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::89` (key ID `930901356`; sv translation ID `9688864673`).
- Källtext: Association Group Information (89)
- Svensk Lokalise-text: Information om associeringsgrupp (89)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::90`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::90` (key ID `930901357`; sv translation ID `9688864737`).
- Källtext: Device Reset Locally (90)
- Svensk Lokalise-text: Återställ enheten lokalt (90)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::91`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::91` (key ID `930901358`; sv translation ID `9688864801`).
- Källtext: Central Scene (91)
- Svensk Lokalise-text: Central scen (91)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::92`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::92` (key ID `930901359`; sv translation ID `9688864865`).
- Källtext: IP Association (92)
- Svensk Lokalise-text: IP-associering (92)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::93`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::93` (key ID `930901360`; sv translation ID `9688864929`).
- Källtext: Anti-Theft (93)
- Svensk Lokalise-text: Stöldskydd (93)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::94`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::94` (key ID `930901361`; sv translation ID `9688864993`).
- Källtext: Z-Wave Plus Info (94)
- Svensk Lokalise-text: Information om Z-Wave Plus (94)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::95`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::95` (key ID `930901362`; sv translation ID `9688865057`).
- Källtext: Z/IP Gateway (95)
- Svensk Lokalise-text: Z/IP-gateway (95)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::96`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::96` (key ID `930901363`; sv translation ID `9688865121`).
- Källtext: Multi Channel (96)
- Svensk Lokalise-text: Flerkanalig (96)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::97`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::97` (key ID `930901364`; sv translation ID `9688865185`).
- Källtext: Z/IP Portal (97)
- Svensk Lokalise-text: Z/IP-portal (97)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::98`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::98` (key ID `930901365`; sv translation ID `9688865249`).
- Källtext: Door Lock (98)
- Svensk Lokalise-text: Dörrlås (98)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

### `component::zwave_js::selector::command_class::options::99`
- Lokalise-nyckel: `component::zwave_js::selector::command_class::options:::99` (key ID `930901366`; sv translation ID `9688865313`).
- Källtext: User Code (99)
- Svensk Lokalise-text: Användarkod (99)
- Status: befintlig och sparad; `is_unverified=false`; källmatch=True. Källmatch och mål verifierade live; värdet oförändrat sedan tidigare rapport.
- Uppföljning: rätta det extra terminala kolonet när `Manage keys` finns.

## Fyra blad som redan täcks

- Källblad `component::denon_rs232::selector::model::options::other` → liveägare `component::denon_rs232::selector::model::options`; svensk live-text `{"one":"Annat","other":"Annat"}`; `is_unverified=false`. Tidigare komplett granskning bibehålls, ingen dubbelöversättning görs.
- Källblad `component::light::services::turn_on::fields::rgbw_color::description` → liveägare `component::light::common::field_rgbw_color_description`; svensk live-text `Färgen i RGBW-format. En lista med fyra heltal mellan 0 och 255 som representerar värdena för rött, grönt, blått och vitt.`; `is_unverified=false`. Tidigare komplett granskning bibehålls, ingen dubbelöversättning görs.
- Källblad `component::roborock::entity::select::cleaning_cycles::state::two` → liveägare `component::roborock::entity::select::cleaning_cycles::state`; svensk live-text `{"one":"1\u00d7","other":"2\u00d7"}`; `is_unverified=false`. Tidigare komplett granskning bibehålls, ingen dubbelöversättning görs.

## Den enda nyckeln som saknas

- Fullständig nyckel: `component::lametric::selector::sound::options::win2`.
- Källtext: `Win 2`.
- Lokalt förslag (ännu inte sparat i Lokalise): `Vinst 2`. Befintlig LaMetric-etikett `Win` är `Vinst 1`; sifferdelen följer ljud-ID:t. Den officiella [HA-integrationsdokumentationen](https://www.home-assistant.io/integrations/lametric/) listar `win2` som fast enhetsljud; därför lämnas identifieraren `2` oförändrad.
- API-behörighet: Lokalise kräver `Manage keys` för nyckelskapande; tomt POST-test svarade `403 Forbidden`. Ingen faktisk nyckel skapades.

## Lokalise-granskningsflagga

- På användarens tidigare instruktion försökte jag sätta `is_reviewed=true` för 324 strängar som granskats i batcherna 0331–0334. Den första uppdateringsbegäran till `PUT /translations/{id}` svarade `403 Forbidden`; inget anrop lyckades och efterföljande GET bekräftade `is_reviewed=false` samt oförändrad svensk text.
- API:t tillåter textuppdateringar (`is_unverified=false`), men den här rollen saknar rätt att ändra granskningsstatus. Lokalises rollbeskrivningar anger att Reviewer hanterar översättningsstatusar ([API-dokumentation om roller](https://developers.lokalise.com/reference/update-a-contributor)).

## Verktyg och minne

- **svlang:** tidigare granskningens ordformer oförändrade; TMX-kontroll av struktur körd efter uppdatering.
- **hunspell-sv:** de 198 befintliga värdena återanvänds efter liveverifiering; inga ordlisteträffar användes som facit.
- **swedish-foss-terminology:** inget termbanksproblem i enum-/alternativlistan.
- **swedish-tm:** 198 befintliga mål läggs till/uppdateras som `verified-existing`; `Vinst 2` läggs till separat med `locally-proposed-unsaved`.
