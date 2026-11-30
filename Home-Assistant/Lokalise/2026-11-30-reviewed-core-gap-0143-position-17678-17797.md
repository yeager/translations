# Home Assistant Core: radgranskning 17678–17797

Granskningen omfattar alla 120 poster i positionerna 17678–17797. Lokalise-värden hämtades via API och granskades mot HA Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Manifestet innehåller samtliga granskade nycklar och den kanoniska TMX-filen uppdaterades efter verifierad API-återläsning.

## Täckning och verifiering

- 109 poster matchar aktuell källtext och 11 är referenser; alla 11 referenskanter matchar både engelsk och svensk ägartext.
- Inga poster saknar källtext i snapshoten; 4 nycklar förekommer i tidigare rapporter och verifierades på nytt.
- 46 rättelser sparades och lästes tillbaka via Lokalise API.
- Platshållare 120/120 matchar. Tomma mål: 0. Pluralnycklar: 0.
- Hunspell `sv_SE` och `sv_SE_expanded`: inga okända ord i ändringarna. `svlang` skrivregler och anglicismkontroll: inga fynd.
- TMX validerar med 57 319 enheter, varav 56 136 med Lokalise-ID. Batchen lade till eller ersatte 120 enheter.

## Ändringar

### `component::motion_blinds::entity::sensor::bottom_battery::name`

- Engelska: Bottom battery
- Före: Botten batteri
- Efter: Batteri i nedre rullgardin
- Kommentar: Sammansatt sensorbenämning med tydligt samband mellan batteriet och den nedre gardinen.

### `component::motion_blinds::entity::sensor::top_battery::name`

- Engelska: Top battery
- Före: Topp batteri
- Efter: Batteri i övre rullgardin
- Kommentar: Sammansatt sensorbenämning med tydligt samband mellan batteriet och den övre gardinen.

### `component::islamic_prayer_times::selector::calculation_method::options::egypt`

- Engelska: Egyptian General Authority of Survey
- Före: Egyptian General Authority of Survey
- Efter: Egyptiska allmänna myndigheten för undersökning
- Kommentar: Beskrivande myndighetsnamn översatt till svenska.

### `component::islamic_prayer_times::selector::calculation_method::options::france`

- Engelska: Union Organization islamic de France
- Före: Union Organization islamic de France
- Efter: Frankrikes islamiska organisation
- Kommentar: Källans engelska organisationsnamn är grammatiskt felaktigt; översatt begripligt utan att göra anspråk på officiellt franskt namn.

### `component::islamic_prayer_times::selector::calculation_method::options::karachi`

- Engelska: University of Islamic Sciences, Karachi
- Före: University of Islamic Sciences, Karachi
- Efter: Universitetet för islamiska vetenskaper i Karachi
- Kommentar: Beskrivande institutionsnamn översatt och ortnamnet behållet.

### `component::islamic_prayer_times::selector::calculation_method::options::makkah`

- Engelska: Umm Al-Qura University, Makkah
- Före: Umm Al-Qura University, Makkah
- Efter: Umm al-Qura-universitetet i Mecka
- Kommentar: Svensk ortform och naturlig ordföljd; egennamnet bevarat.

### `component::islamic_prayer_times::selector::calculation_method::options::turkey`

- Engelska: Diyanet İşleri Başkanlığı, Turkey
- Före: Diyanet İşleri Başkanlığı, Turkey
- Efter: Diyanet İşleri Başkanlığı, Turkiet
- Kommentar: Officiellt turkiskt myndighetsnamn bevarat; landsnamnet översatt.

### `component::schlage::entity::binary_sensor::keypad_disabled::name`

- Engelska: Keypad disabled
- Före: Knappsats inaktiverad
- Efter: Knappsats avaktiverad
- Kommentar: Avaktiverad är idiomatisk statusbeskrivning för att funktionen har stängts av.

### `component::nut::entity::sensor::input_bypass_current::name`

- Engelska: Input bypass current
- Före: Förbikopplingsingång ström
- Efter: Ström på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_bypass_l1_current::name`

- Engelska: Input bypass L1 current
- Före: Förbikopplingsingång L1 ström
- Efter: Ström på L1 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd och behåller fasbeteckningen.

### `component::nut::entity::sensor::input_bypass_l1_n_voltage::name`

- Engelska: Input bypass L1-N voltage
- Före: Förbikopplingsingång L1-N spänning
- Efter: Spänning mellan L1 och N på förbikopplingsingången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::input_bypass_l1_realpower::name`

- Engelska: Input bypass L1 real power
- Före: Förbikopplingsingång L1 aktiv effekt
- Efter: Aktiv effekt på L1 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_bypass_l2_current::name`

- Engelska: Input bypass L2 current
- Före: Förbikopplingsingång L2 ström
- Efter: Ström på L2 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd och behåller fasbeteckningen.

### `component::nut::entity::sensor::input_bypass_l2_n_voltage::name`

- Engelska: Input bypass L2-N voltage
- Före: Förbikopplingsingång L2-N spänning
- Efter: Spänning mellan L2 och N på förbikopplingsingången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::input_bypass_l2_realpower::name`

- Engelska: Input bypass L2 real power
- Före: Förbikopplingsingång L2 aktiv effekt
- Efter: Aktiv effekt på L2 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_bypass_l3_current::name`

- Engelska: Input bypass L3 current
- Före: Förbikopplingsingång L3 ström
- Efter: Ström på L3 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd och behåller fasbeteckningen.

### `component::nut::entity::sensor::input_bypass_l3_n_voltage::name`

- Engelska: Input bypass L3-N voltage
- Före: Förbikopplingsingång L3-N spänning
- Efter: Spänning mellan L3 och N på förbikopplingsingången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::input_bypass_l3_realpower::name`

- Engelska: Input bypass L3 real power
- Före: Förbikopplingsingång L3 aktiv effekt
- Efter: Aktiv effekt på L3 på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_bypass_realpower::name`

- Engelska: Input bypass real power
- Före: Förbikopplingsingång aktiv effekt
- Efter: Aktiv effekt på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_bypass_voltage::name`

- Engelska: Input bypass voltage
- Före: Förbikopplingsingång spänning
- Efter: Spänning på förbikopplingsingången
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l1_current::name`

- Engelska: Input L1 current
- Före: Ingång L1 ström
- Efter: Ström på ingång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l1_frequency::name`

- Engelska: Input L1 line frequency
- Före: Ingång L1 nätfrekvens
- Efter: Nätfrekvens på ingång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l1_n_voltage::name`

- Engelska: Input L1 voltage
- Före: Ingång L1 spänning
- Efter: Spänning på ingång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l1_realpower::name`

- Engelska: Input L1 real power
- Före: Ingång L1 aktiv effekt
- Efter: Aktiv effekt på ingång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l2_current::name`

- Engelska: Input L2 current
- Före: Ingång L2 ström
- Efter: Ström på ingång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l2_frequency::name`

- Engelska: Input L2 line frequency
- Före: Ingång L2 nätfrekvens
- Efter: Nätfrekvens på ingång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l2_n_voltage::name`

- Engelska: Input L2 voltage
- Före: Ingång L2 spänning
- Efter: Spänning på ingång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l2_realpower::name`

- Engelska: Input L2 real power
- Före: Ingång L2 aktiv effekt
- Efter: Aktiv effekt på ingång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l3_current::name`

- Engelska: Input L3 current
- Före: Ingång L3 ström
- Efter: Ström på ingång L3
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l3_frequency::name`

- Engelska: Input L3 line frequency
- Före: Ingång L3 nätfrekvens
- Efter: Nätfrekvens på ingång L3
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l3_n_voltage::name`

- Engelska: Input L3 voltage
- Före: Ingång L3 spänning
- Efter: Spänning på ingång L3
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::input_l3_realpower::name`

- Engelska: Input L3 real power
- Före: Ingång L3 aktiv effekt
- Efter: Aktiv effekt på ingång L3
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l1_current::name`

- Engelska: Output L1 current
- Före: Utgång L1 ström
- Efter: Ström på utgång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l1_n_voltage::name`

- Engelska: Output L1-N voltage
- Före: Utgång L1-N spänning
- Efter: Spänning mellan L1 och N på utgången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::output_l1_power_percent::name`

- Engelska: Output L1 power usage
- Före: Utgång L1 strömförbrukning
- Efter: Effektuttag på utgång L1
- Kommentar: Källan avser effektuttag i procent, inte elektrisk strömförbrukning.

### `component::nut::entity::sensor::output_l1_realpower::name`

- Engelska: Output L1 real power
- Före: Utgång L1 aktiv effekt
- Efter: Aktiv effekt på utgång L1
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l2_current::name`

- Engelska: Output L2 current
- Före: Utgång L2 ström
- Efter: Ström på utgång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l2_n_voltage::name`

- Engelska: Output L2-N voltage
- Före: Utgång L2-N spänning
- Efter: Spänning mellan L2 och N på utgången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::output_l2_power_percent::name`

- Engelska: Output L2 power usage
- Före: Utgång L2 strömförbrukning
- Efter: Effektuttag på utgång L2
- Kommentar: Källan avser effektuttag i procent, inte elektrisk strömförbrukning.

### `component::nut::entity::sensor::output_l2_realpower::name`

- Engelska: Output L2 real power
- Före: Utgång L2 aktiv effekt
- Efter: Aktiv effekt på utgång L2
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l3_current::name`

- Engelska: Output L3 current
- Före: Utgång L3 ström
- Efter: Ström på utgång L3
- Kommentar: Rättar svensk ordföljd.

### `component::nut::entity::sensor::output_l3_n_voltage::name`

- Engelska: Output L3-N voltage
- Före: Utgång L3-N spänning
- Efter: Spänning mellan L3 och N på utgången
- Kommentar: Förklarar fas- och neutralledarbeteckningarna tydligare.

### `component::nut::entity::sensor::output_l3_power_percent::name`

- Engelska: Output L3 power usage
- Före: Utgång L3 strömförbrukning
- Efter: Effektuttag på utgång L3
- Kommentar: Källan avser effektuttag i procent, inte elektrisk strömförbrukning.

### `component::nut::entity::sensor::output_l3_realpower::name`

- Engelska: Output L3 real power
- Före: Utgång L3 aktiv effekt
- Efter: Aktiv effekt på utgång L3
- Kommentar: Rättar svensk ordföljd.

### `component::withings::entity::sensor::hydration::name`

- Engelska: Hydration
- Före: Vätskebalans
- Efter: Kroppsvatten
- Kommentar: Withings-mätvärdet är en vattenmassa i kilogram, inte en allmän vätskebalans.

### `component::withings::entity::sensor::pulse_wave_velocity::name`

- Engelska: Pulse wave velocity
- Före: Pulsvågens hastighet
- Efter: Pulsvågshastighet
- Kommentar: Etablerad sammansatt term för pulse wave velocity.

## Osäkerhet och uppföljning

- Beräkningsmetoderna för bönetider är huvudsakligen officiella myndighets- och organisationsnamn; de har behållits där översättning skulle riskera att ändra egennamnet. Metoden för Frankrike har ett felaktigt engelskt källnamn i upstream; den har översatts beskrivande som ”Frankrikes islamiska organisation” och bör jämföras med avsedd officiell organisationsform när upstream förtydligar namnet.
- Batterietiketterna för Motionblinds saknar enhetsbeskrivning i Core; ”nedre/övre rullgardin” följer integrationens Bottom/Top-delning, men verifiera mot fysisk produkt vid behov.

## Samtliga granskade nycklar

- 17678: `component::zha::options::abort::wrong_firmware_installed` — Your device is running the wrong firmware and cannot be used with ZHA until the correct firmware is installed. [A repair has been created]({repair_url}) with more information and instructions for how to fix this. → Enhetens fasta programvara är felaktig och den kan inte användas med ZHA förrän rätt programvara har installerats. [En reparation har skapats]({repair_url}) med mer information och instruktioner om hur du åtgärdar det här.
- 17679: `component::template::config::step::binary_sensor::data::state` — State → Tillstånd
- 17680: `component::template::config::step::sensor::data::state` — State → Tillstånd
- 17681: `component::template::options::step::binary_sensor::data::state` — State → Tillstånd
- 17682: `component::template::options::step::sensor::data::state` — State → Tillstånd
- 17683: `component::private_ble_device::config::abort::bluetooth_not_available` — At least one Bluetooth adapter or remote Bluetooth proxy must be configured to track Private BLE Devices. → Minst en Bluetooth-adapter eller Bluetooth-proxy måste vara konfigurerad för att spåra privata BLE-enheter.
- 17684: `component::private_ble_device::config::error::irk_not_found` — The provided IRK does not match any BLE devices that Home Assistant can see. → Den angivna IRK:n matchar inte någon BLE-enhet som Home Assistant kan se.
- 17685: `component::private_ble_device::config::error::irk_not_valid` — The key does not look like a valid IRK. → Nyckeln ser inte ut som en giltig IRK.
- 17686: `component::private_ble_device::config::flow_title` — {name} → {name}
- 17687: `component::private_ble_device::config::step::user::data::irk` — IRK → IRK
- 17688: `component::private_ble_device::config::step::user::description` — What is the IRK (Identity Resolving Key) of the BLE device you want to track? → Vad är IRK-nyckeln (Identity Resolving Key) för BLE-enheten som du vill spåra?
- 17689: `component::motion_blinds::entity::cover::bottom::name` — Bottom → Botten
- 17690: `component::motion_blinds::entity::cover::combined::name` — Combined → Kombinerad
- 17691: `component::motion_blinds::entity::cover::top::name` — Top → Topp
- 17692: `component::motion_blinds::entity::sensor::bottom_battery::name` — Bottom battery → Batteri i nedre rullgardin
- 17693: `component::motion_blinds::entity::sensor::top_battery::name` — Top battery → Batteri i övre rullgardin
- 17694: `component::private_ble_device::entity::sensor::estimated_distance::name` — Estimated distance → Uppskattat avstånd
- 17695: `component::private_ble_device::entity::sensor::power::name` — Power → Ström
- 17696: `component::islamic_prayer_times::selector::calculation_method::options::custom` — Custom → Anpassad
- 17697: `component::islamic_prayer_times::selector::calculation_method::options::egypt` — Egyptian General Authority of Survey → Egyptiska allmänna myndigheten för undersökning
- 17698: `component::islamic_prayer_times::selector::calculation_method::options::france` — Union Organization islamic de France → Frankrikes islamiska organisation
- 17699: `component::islamic_prayer_times::selector::calculation_method::options::gulf` — Gulf Region → Gulfregionen
- 17700: `component::islamic_prayer_times::selector::calculation_method::options::isna` — Islamic Society of North America → Islamic Society of North America
- 17701: `component::islamic_prayer_times::selector::calculation_method::options::jafari` — Shia Ithna-Ansari → Shia Ithna-Ansari
- 17702: `component::islamic_prayer_times::selector::calculation_method::options::karachi` — University of Islamic Sciences, Karachi → Universitetet för islamiska vetenskaper i Karachi
- 17703: `component::islamic_prayer_times::selector::calculation_method::options::kuwait` — Kuwait → Kuwait
- 17704: `component::islamic_prayer_times::selector::calculation_method::options::makkah` — Umm Al-Qura University, Makkah → Umm al-Qura-universitetet i Mecka
- 17705: `component::islamic_prayer_times::selector::calculation_method::options::moonsighting` — Moonsighting Committee Worldwide → Moonsighting Committee Worldwide
- 17706: `component::islamic_prayer_times::selector::calculation_method::options::mwl` — Muslim World League → Muslim World League
- 17707: `component::islamic_prayer_times::selector::calculation_method::options::qatar` — Qatar → Qatar
- 17708: `component::islamic_prayer_times::selector::calculation_method::options::russia` — Spiritual Administration of Muslims of Russia → Spiritual Administration of Muslims of Russia
- 17709: `component::islamic_prayer_times::selector::calculation_method::options::singapore` — Majlis Ugama Islam Singapura, Singapore → Majlis Ugama Islam Singapura, Singapore
- 17710: `component::islamic_prayer_times::selector::calculation_method::options::tehran` — Institute of Geophysics, University of Tehran → Institute of Geophysics, University of Tehran
- 17711: `component::islamic_prayer_times::selector::calculation_method::options::turkey` — Diyanet İşleri Başkanlığı, Turkey → Diyanet İşleri Başkanlığı, Turkiet
- 17712: `component::schlage::entity::binary_sensor::keypad_disabled::name` — Keypad disabled → Knappsats avaktiverad
- 17713: `component::nut::entity::sensor::input_bypass_current::name` — Input bypass current → Ström på förbikopplingsingången
- 17714: `component::nut::entity::sensor::input_bypass_l1_current::name` — Input bypass L1 current → Ström på L1 på förbikopplingsingången
- 17715: `component::nut::entity::sensor::input_bypass_l1_n_voltage::name` — Input bypass L1-N voltage → Spänning mellan L1 och N på förbikopplingsingången
- 17716: `component::nut::entity::sensor::input_bypass_l1_realpower::name` — Input bypass L1 real power → Aktiv effekt på L1 på förbikopplingsingången
- 17717: `component::nut::entity::sensor::input_bypass_l2_current::name` — Input bypass L2 current → Ström på L2 på förbikopplingsingången
- 17718: `component::nut::entity::sensor::input_bypass_l2_n_voltage::name` — Input bypass L2-N voltage → Spänning mellan L2 och N på förbikopplingsingången
- 17719: `component::nut::entity::sensor::input_bypass_l2_realpower::name` — Input bypass L2 real power → Aktiv effekt på L2 på förbikopplingsingången
- 17720: `component::nut::entity::sensor::input_bypass_l3_current::name` — Input bypass L3 current → Ström på L3 på förbikopplingsingången
- 17721: `component::nut::entity::sensor::input_bypass_l3_n_voltage::name` — Input bypass L3-N voltage → Spänning mellan L3 och N på förbikopplingsingången
- 17722: `component::nut::entity::sensor::input_bypass_l3_realpower::name` — Input bypass L3 real power → Aktiv effekt på L3 på förbikopplingsingången
- 17723: `component::nut::entity::sensor::input_bypass_realpower::name` — Input bypass real power → Aktiv effekt på förbikopplingsingången
- 17724: `component::nut::entity::sensor::input_bypass_voltage::name` — Input bypass voltage → Spänning på förbikopplingsingången
- 17725: `component::nut::entity::sensor::input_l1_current::name` — Input L1 current → Ström på ingång L1
- 17726: `component::nut::entity::sensor::input_l1_frequency::name` — Input L1 line frequency → Nätfrekvens på ingång L1
- 17727: `component::nut::entity::sensor::input_l1_n_voltage::name` — Input L1 voltage → Spänning på ingång L1
- 17728: `component::nut::entity::sensor::input_l1_realpower::name` — Input L1 real power → Aktiv effekt på ingång L1
- 17729: `component::nut::entity::sensor::input_l2_current::name` — Input L2 current → Ström på ingång L2
- 17730: `component::nut::entity::sensor::input_l2_frequency::name` — Input L2 line frequency → Nätfrekvens på ingång L2
- 17731: `component::nut::entity::sensor::input_l2_n_voltage::name` — Input L2 voltage → Spänning på ingång L2
- 17732: `component::nut::entity::sensor::input_l2_realpower::name` — Input L2 real power → Aktiv effekt på ingång L2
- 17733: `component::nut::entity::sensor::input_l3_current::name` — Input L3 current → Ström på ingång L3
- 17734: `component::nut::entity::sensor::input_l3_frequency::name` — Input L3 line frequency → Nätfrekvens på ingång L3
- 17735: `component::nut::entity::sensor::input_l3_n_voltage::name` — Input L3 voltage → Spänning på ingång L3
- 17736: `component::nut::entity::sensor::input_l3_realpower::name` — Input L3 real power → Aktiv effekt på ingång L3
- 17737: `component::nut::entity::sensor::output_l1_current::name` — Output L1 current → Ström på utgång L1
- 17738: `component::nut::entity::sensor::output_l1_n_voltage::name` — Output L1-N voltage → Spänning mellan L1 och N på utgången
- 17739: `component::nut::entity::sensor::output_l1_power_percent::name` — Output L1 power usage → Effektuttag på utgång L1
- 17740: `component::nut::entity::sensor::output_l1_realpower::name` — Output L1 real power → Aktiv effekt på utgång L1
- 17741: `component::nut::entity::sensor::output_l2_current::name` — Output L2 current → Ström på utgång L2
- 17742: `component::nut::entity::sensor::output_l2_n_voltage::name` — Output L2-N voltage → Spänning mellan L2 och N på utgången
- 17743: `component::nut::entity::sensor::output_l2_power_percent::name` — Output L2 power usage → Effektuttag på utgång L2
- 17744: `component::nut::entity::sensor::output_l2_realpower::name` — Output L2 real power → Aktiv effekt på utgång L2
- 17745: `component::nut::entity::sensor::output_l3_current::name` — Output L3 current → Ström på utgång L3
- 17746: `component::nut::entity::sensor::output_l3_n_voltage::name` — Output L3-N voltage → Spänning mellan L3 och N på utgången
- 17747: `component::nut::entity::sensor::output_l3_power_percent::name` — Output L3 power usage → Effektuttag på utgång L3
- 17748: `component::nut::entity::sensor::output_l3_realpower::name` — Output L3 real power → Aktiv effekt på utgång L3
- 17749: `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::state::dialing` — Dialing → Ringer upp
- 17750: `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::state::idle` — Idle → Inaktiv
- 17751: `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::state::ringing` — Ringing → Ringer
- 17752: `component::fritzbox_callmonitor::entity::sensor::fritzbox_callmonitor::state::talking` — Talking → Pratar
- 17753: `component::islamic_prayer_times::options::step::init::data::latitude_adjustment_method` — Latitude adjustment method → Metod för justering av latitud
- 17754: `component::islamic_prayer_times::options::step::init::data::midnight_mode` — Midnight mode → Midnattsläge
- 17755: `component::islamic_prayer_times::options::step::init::data::school` — School → Skola
- 17756: `component::islamic_prayer_times::selector::latitude_adjustment_method::options::angle_based` — Angle based → Vinkelbaserad
- 17757: `component::islamic_prayer_times::selector::latitude_adjustment_method::options::middle_of_the_night` — Middle of the night → Mitt i natten
- 17758: `component::islamic_prayer_times::selector::latitude_adjustment_method::options::one_seventh` — One seventh → En sjundedel
- 17759: `component::islamic_prayer_times::selector::midnight_mode::options::jafari` — Jafari (mid sunset to fajr) → Jafari (mitten av solnedgång till fajr)
- 17760: `component::islamic_prayer_times::selector::midnight_mode::options::standard` — Standard (mid sunset to sunrise) → Standard (mitten av solnedgång till soluppgång)
- 17761: `component::islamic_prayer_times::selector::school::options::hanafi` — Hanafi → Hanafi
- 17762: `component::islamic_prayer_times::selector::school::options::shafi` — Shafi → Shafi
- 17763: `component::waqi::config::abort::already_configured` — Service is already configured → Tjänsten är redan konfigurerad
- 17764: `component::waqi::config::error::cannot_connect` — Failed to connect → Det gick inte att ansluta
- 17765: `component::waqi::config::error::invalid_auth` — Invalid authentication → Ogiltig autentisering
- 17766: `component::waqi::config::error::unknown` — Unexpected error → Oväntat fel
- 17767: `component::waqi::config::step::user::data::api_key` — API key → API-nyckel
- 17768: `component::roborock::entity::binary_sensor::mop_attached::name` — Mop attached → Mopp monterad
- 17769: `component::roborock::entity::binary_sensor::mop_drying_status::name` — Mop drying → Torkning av mopp
- 17770: `component::roborock::entity::binary_sensor::water_box_attached::name` — Water box attached → Vattenbehållare monterad
- 17771: `component::withings::entity::binary_sensor::in_bed::name` — In bed → I sängen
- 17772: `component::withings::entity::sensor::average_heart_rate::name` — Average heart rate → Medelpuls
- 17773: `component::withings::entity::sensor::average_respiratory_rate::name` — Average respiratory rate → Genomsnittlig andningsfrekvens
- 17774: `component::withings::entity::sensor::body_temperature::name` — Body temperature → Kroppstemperatur
- 17775: `component::withings::entity::sensor::bone_mass::name` — Bone mass → Benmassa
- 17776: `component::withings::entity::sensor::breathing_disturbances_intensity::name` — Breathing disturbances intensity → Intensitet för andningsstörningar
- 17777: `component::withings::entity::sensor::deep_sleep::name` — Deep sleep → Djupsömn
- 17778: `component::withings::entity::sensor::diastolic_blood_pressure::name` — Diastolic blood pressure → Diastoliskt blodtryck
- 17779: `component::withings::entity::sensor::fat_free_mass::name` — Fat free mass → Fettfri massa
- 17780: `component::withings::entity::sensor::fat_mass::name` — Fat mass → Fettmassa
- 17781: `component::withings::entity::sensor::fat_ratio::name` — Fat ratio → Fettprocent
- 17782: `component::withings::entity::sensor::heart_pulse::name` — Heart pulse → Hjärtpuls
- 17783: `component::withings::entity::sensor::height::name` — Height → Höjd
- 17784: `component::withings::entity::sensor::hydration::name` — Hydration → Kroppsvatten
- 17785: `component::withings::entity::sensor::light_sleep::name` — Light sleep → Lätt sömn
- 17786: `component::withings::entity::sensor::maximum_heart_rate::name` — Maximum heart rate → Maxpuls
- 17787: `component::withings::entity::sensor::maximum_respiratory_rate::name` — Maximum respiratory rate → Maximal andningsfrekvens
- 17788: `component::withings::entity::sensor::minimum_respiratory_rate::name` — Minimum respiratory rate → Minsta andningsfrekvens
- 17789: `component::withings::entity::sensor::muscle_mass::name` — Muscle mass → Muskelmassa
- 17790: `component::withings::entity::sensor::pulse_wave_velocity::name` — Pulse wave velocity → Pulsvågshastighet
- 17791: `component::withings::entity::sensor::rem_sleep::name` — REM sleep → REM-sömn
- 17792: `component::withings::entity::sensor::skin_temperature::name` — Skin temperature → Hudtemperatur
- 17793: `component::withings::entity::sensor::sleep_score::name` — Sleep score → Sömnpoäng
- 17794: `component::withings::entity::sensor::snoring::name` — Snoring → Snarkning
- 17795: `component::withings::entity::sensor::snoring_episode_count::name` — Snoring episode count → Antal snarkningsepisoder
- 17796: `component::withings::entity::sensor::spo2::name` — SpO2 → SpO2
- 17797: `component::withings::entity::sensor::systolic_blood_pressure::name` — Systolic blood pressure → Systoliskt blodtryck
