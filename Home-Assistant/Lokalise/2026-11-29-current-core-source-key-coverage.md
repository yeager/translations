# Home Assistant Core – färsk källnyckeltäckning

Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a` (`home-assistant/core` branch `dev`).
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`. API-indexet hämtades 2026-11-29 med 156 sidor à 500 nycklar; totalt 77,746 poster, varav 77,726 aktiva.

## Sammanfattning

- Aktuell upstream-källa innehåller **68,569 översättningsnycklar**.
- **68,366** nycklar finns i Lokalise med engelska och svensk måltext; **203** saknas helt.
- **3** engelska källtexter skiljer sig från upstream; redovisas nedan.
- Olösta referenser i aktuell källa: **0**.
- **32** gamla Lokalise-poster saknar användbar engelsk källtext; samtliga är fullständiga nyckelvägar som inte längre motsvarar en textbladnyckel i aktuell Core-källa. De ska inte fyllas med gissad svenska.
- Bland aktiva Lokalise-nycklar finns **9,360** som saknar motsvarande nyckel i aktuell Core-källa; sannolikt historiska borttagna nycklar, kräver separat livscykelkontroll.
- De 75 tidigare tomma svenska målen granskades, sparades och lästes tillbaka i Lokalise; se `2026-11-28-empty-targets-75-reviewed.md`.

## Källtexter som saknas i Lokalise

Fullständig nyckel och aktuell upstream-text. Källreferenser visas upplösta. Dessa 203 nycklar är kvarstående täckningshinder; tidigare `POST /keys`- och filimportförsök gav HTTP 403.

| Fullständig nyckel | Engelsk källtext |
|---|---|
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::0` | Off |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::1` | 1 day |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::180` | 180 days |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::30` | 30 days |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::7` | 7 days |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::8` | 8 days |
| `component::airgradient::entity::select::co2_automatic_baseline_calibration::state::90` | 90 days |
| `component::denon_rs232::selector::model::options::other` | Other |
| `component::hdfury::entity::select::opmode::state::0` | Mode 0 - Splitter TX0/TX1 FRL5 VRR |
| `component::hdfury::entity::select::opmode::state::1` | Mode 1 - Splitter TX0/TX1 UPSCALE FRL5 |
| `component::hdfury::entity::select::opmode::state::2` | Mode 2 - Matrix TMDS |
| `component::hdfury::entity::select::opmode::state::3` | Mode 3 - Matrix FRL->TMDS |
| `component::hdfury::entity::select::opmode::state::4` | Mode 4 - Matrix DOWNSCALE |
| `component::hdfury::entity::select::opmode::state::5` | Mode 5 - Matrix RX0:FRL5 + RX1-3:TMDS |
| `component::hdfury::entity::select::portseltx0::state::0` | Input 0 |
| `component::hdfury::entity::select::portseltx0::state::1` | Input 1 |
| `component::hdfury::entity::select::portseltx0::state::2` | Input 2 |
| `component::hdfury::entity::select::portseltx0::state::3` | Input 3 |
| `component::hdfury::entity::select::portseltx0::state::4` | Copy TX1 |
| `component::hdfury::entity::select::portseltx1::state::0` | Input 0 |
| `component::hdfury::entity::select::portseltx1::state::1` | Input 1 |
| `component::hdfury::entity::select::portseltx1::state::2` | Input 2 |
| `component::hdfury::entity::select::portseltx1::state::3` | Input 3 |
| `component::hdfury::entity::select::portseltx1::state::4` | Copy TX0 |
| `component::huawei_lte::entity::sensor::operator_search_mode::state::0` | Auto |
| `component::huawei_lte::entity::sensor::operator_search_mode::state::1` | Manual |
| `component::lametric::selector::sound::options::win2` | Win 2 |
| `component::light::services::turn_on::fields::rgbw_color::description` | The color in RGBW format. A list of four integers between 0 and 255 representing the values of red, green, blue, and white. |
| `component::music_assistant::entity::select::sleep::state::0` | Off |
| `component::music_assistant::entity::select::sleep::state::120` | 120 minutes |
| `component::music_assistant::entity::select::sleep::state::30` | 30 minutes |
| `component::music_assistant::entity::select::sleep::state::60` | 60 minutes |
| `component::music_assistant::entity::select::sleep::state::90` | 90 minutes |
| `component::my_pv::entity::select::bstmode::state::0` | Off |
| `component::my_pv::entity::select::bstmode::state::1` | On |
| `component::my_pv::entity::select::bstmode::state::3` | Relay |
| `component::my_pv::entity::select::bstmode::state::4` | SELV relay |
| `component::my_pv::entity::select::bstmode::state::5` | AUX relay |
| `component::my_pv::entity::sensor::cur_eth_mode::state::0` | LAN |
| `component::my_pv::entity::sensor::cur_eth_mode::state::1` | WLAN |
| `component::my_pv::entity::sensor::cur_eth_mode::state::2` | AP |
| `component::my_pv::entity::sensor::screen_mode_flag::state::0` | Standby |
| `component::my_pv::entity::sensor::screen_mode_flag::state::1` | Heat |
| `component::my_pv::entity::sensor::screen_mode_flag::state::2` | Boost |
| `component::my_pv::entity::sensor::screen_mode_flag::state::3` | Heating finished |
| `component::my_pv::entity::sensor::screen_mode_flag::state::4` | No connection / Disabled |
| `component::my_pv::entity::sensor::screen_mode_flag::state::5` | Failure |
| `component::my_pv::entity::sensor::screen_mode_flag::state::6` | Block active |
| `component::my_pv::entity::sensor::wifi_signal::state::0` | Poor |
| `component::my_pv::entity::sensor::wifi_signal::state::1` | Low |
| `component::my_pv::entity::sensor::wifi_signal::state::2` | Average |
| `component::my_pv::entity::sensor::wifi_signal::state::3` | Good |
| `component::my_pv::entity::sensor::wifi_signal::state::4` | Strong |
| `component::roborock::entity::select::cleaning_cycles::state::one` | 1x |
| `component::roborock::entity::select::cleaning_cycles::state::two` | 2x |
| `component::schlage::entity::select::auto_lock_time::state::0` | Disabled |
| `component::schlage::entity::select::auto_lock_time::state::120` | 2 minutes |
| `component::schlage::entity::select::auto_lock_time::state::15` | 15 seconds |
| `component::schlage::entity::select::auto_lock_time::state::1800` | 30 minutes |
| `component::schlage::entity::select::auto_lock_time::state::240` | 4 minutes |
| `component::schlage::entity::select::auto_lock_time::state::30` | 30 seconds |
| `component::schlage::entity::select::auto_lock_time::state::300` | 5 minutes |
| `component::schlage::entity::select::auto_lock_time::state::360` | 6 minutes |
| `component::schlage::entity::select::auto_lock_time::state::5` | 5 seconds |
| `component::schlage::entity::select::auto_lock_time::state::60` | 1 minute |
| `component::schlage::entity::select::auto_lock_time::state::600` | 10 minutes |
| `component::schlage::entity::select::auto_lock_time::state::900` | 15 minutes |
| `component::tuya::entity::select::basic_anti_flicker::state::0` | Disabled |
| `component::tuya::entity::select::basic_anti_flicker::state::1` | 50 Hz |
| `component::tuya::entity::select::basic_anti_flicker::state::2` | 60 Hz |
| `component::tuya::entity::select::basic_nightvision::state::0` | Automatic |
| `component::tuya::entity::select::basic_nightvision::state::1` | Off |
| `component::tuya::entity::select::basic_nightvision::state::2` | On |
| `component::tuya::entity::select::decibel_sensitivity::state::0` | Low sensitivity |
| `component::tuya::entity::select::decibel_sensitivity::state::1` | High sensitivity |
| `component::tuya::entity::select::ipc_work_mode::state::0` | Low power mode |
| `component::tuya::entity::select::ipc_work_mode::state::1` | Continuous working mode |
| `component::tuya::entity::select::motion_sensitivity::state::0` | Low |
| `component::tuya::entity::select::motion_sensitivity::state::1` | Medium |
| `component::tuya::entity::select::motion_sensitivity::state::2` | High |
| `component::wled::entity::select::live_override::state::0` | Off |
| `component::wled::entity::select::live_override::state::1` | On |
| `component::wled::entity::select::live_override::state::2` | Until device restarts |
| `component::zwave_js::selector::command_class::options::0` | No Operation (0) |
| `component::zwave_js::selector::command_class::options::100` | Humidity Control Setpoint (100) |
| `component::zwave_js::selector::command_class::options::102` | Barrier Operator (102) |
| `component::zwave_js::selector::command_class::options::103` | Network Management Installation and Maintenance (103) |
| `component::zwave_js::selector::command_class::options::104` | Z/IP Naming and Location (104) |
| `component::zwave_js::selector::command_class::options::105` | Mailbox (105) |
| `component::zwave_js::selector::command_class::options::106` | Window Covering (106) |
| `component::zwave_js::selector::command_class::options::107` | Irrigation (107) |
| `component::zwave_js::selector::command_class::options::108` | Supervision (108) |
| `component::zwave_js::selector::command_class::options::109` | Humidity Control Mode (109) |
| `component::zwave_js::selector::command_class::options::110` | Humidity Control Operating State (110) |
| `component::zwave_js::selector::command_class::options::111` | Entry Control (111) |
| `component::zwave_js::selector::command_class::options::112` | Configuration (112) |
| `component::zwave_js::selector::command_class::options::113` | Notification (113) |
| `component::zwave_js::selector::command_class::options::114` | Manufacturer Specific (114) |
| `component::zwave_js::selector::command_class::options::115` | Powerlevel (115) |
| `component::zwave_js::selector::command_class::options::116` | Inclusion Controller (116) |
| `component::zwave_js::selector::command_class::options::117` | Protection (117) |
| `component::zwave_js::selector::command_class::options::118` | Lock (118) |
| `component::zwave_js::selector::command_class::options::119` | Node Naming and Location (119) |
| `component::zwave_js::selector::command_class::options::120` | Node Provisioning (120) |
| `component::zwave_js::selector::command_class::options::121` | Sound Switch (121) |
| `component::zwave_js::selector::command_class::options::122` | Firmware Update Meta Data (122) |
| `component::zwave_js::selector::command_class::options::123` | Grouping Name (123) |
| `component::zwave_js::selector::command_class::options::124` | Remote Association Activation (124) |
| `component::zwave_js::selector::command_class::options::125` | Remote Association Configuration (125) |
| `component::zwave_js::selector::command_class::options::126` | Anti-Theft Unlock (126) |
| `component::zwave_js::selector::command_class::options::128` | Battery (128) |
| `component::zwave_js::selector::command_class::options::129` | Clock (129) |
| `component::zwave_js::selector::command_class::options::130` | Hail (130) |
| `component::zwave_js::selector::command_class::options::132` | Wake Up (132) |
| `component::zwave_js::selector::command_class::options::133` | Association (133) |
| `component::zwave_js::selector::command_class::options::134` | Version (134) |
| `component::zwave_js::selector::command_class::options::135` | Indicator (135) |
| `component::zwave_js::selector::command_class::options::136` | Proprietary (136) |
| `component::zwave_js::selector::command_class::options::137` | Language (137) |
| `component::zwave_js::selector::command_class::options::138` | Time (138) |
| `component::zwave_js::selector::command_class::options::139` | Time Parameters (139) |
| `component::zwave_js::selector::command_class::options::140` | Geographic Location (140) |
| `component::zwave_js::selector::command_class::options::142` | Multi Channel Association (142) |
| `component::zwave_js::selector::command_class::options::143` | Multi Command (143) |
| `component::zwave_js::selector::command_class::options::144` | Energy Production (144) |
| `component::zwave_js::selector::command_class::options::145` | Manufacturer Proprietary (145) |
| `component::zwave_js::selector::command_class::options::146` | Screen Meta Data (146) |
| `component::zwave_js::selector::command_class::options::147` | Screen Attributes (147) |
| `component::zwave_js::selector::command_class::options::148` | Simple AV Control (148) |
| `component::zwave_js::selector::command_class::options::152` | Security (152) |
| `component::zwave_js::selector::command_class::options::154` | IP Configuration (154) |
| `component::zwave_js::selector::command_class::options::155` | Association Command Configuration (155) |
| `component::zwave_js::selector::command_class::options::156` | Alarm Sensor (156) |
| `component::zwave_js::selector::command_class::options::157` | Alarm Silence (157) |
| `component::zwave_js::selector::command_class::options::158` | Sensor Configuration (158) |
| `component::zwave_js::selector::command_class::options::159` | Security 2 (159) |
| `component::zwave_js::selector::command_class::options::160` | IR Repeater (160) |
| `component::zwave_js::selector::command_class::options::161` | Authentication (161) |
| `component::zwave_js::selector::command_class::options::162` | Authentication Media Write (162) |
| `component::zwave_js::selector::command_class::options::163` | Generic Schedule (163) |
| `component::zwave_js::selector::command_class::options::32` | Basic (32) |
| `component::zwave_js::selector::command_class::options::33` | Controller Replication (33) |
| `component::zwave_js::selector::command_class::options::34` | Application Status (34) |
| `component::zwave_js::selector::command_class::options::35` | Z/IP (35) |
| `component::zwave_js::selector::command_class::options::37` | Binary Switch (37) |
| `component::zwave_js::selector::command_class::options::38` | Multilevel Switch (38) |
| `component::zwave_js::selector::command_class::options::39` | All Switch (39) |
| `component::zwave_js::selector::command_class::options::40` | Binary Toggle Switch (40) |
| `component::zwave_js::selector::command_class::options::41` | Multilevel Toggle Switch (41) |
| `component::zwave_js::selector::command_class::options::43` | Scene Activation (43) |
| `component::zwave_js::selector::command_class::options::44` | Scene Actuator Configuration (44) |
| `component::zwave_js::selector::command_class::options::45` | Scene Controller Configuration (45) |
| `component::zwave_js::selector::command_class::options::48` | Binary Sensor (48) |
| `component::zwave_js::selector::command_class::options::49` | Multilevel Sensor (49) |
| `component::zwave_js::selector::command_class::options::50` | Meter (50) |
| `component::zwave_js::selector::command_class::options::51` | Color Switch (51) |
| `component::zwave_js::selector::command_class::options::52` | Network Management Inclusion (52) |
| `component::zwave_js::selector::command_class::options::53` | Pulse Meter (53) |
| `component::zwave_js::selector::command_class::options::54` | Basic Tariff Information (54) |
| `component::zwave_js::selector::command_class::options::55` | HRV Status (55) |
| `component::zwave_js::selector::command_class::options::57` | HRV Control (57) |
| `component::zwave_js::selector::command_class::options::58` | Demand Control Plan Configuration (58) |
| `component::zwave_js::selector::command_class::options::59` | Demand Control Plan Monitor (59) |
| `component::zwave_js::selector::command_class::options::60` | Meter Table Configuration (60) |
| `component::zwave_js::selector::command_class::options::61` | Meter Table Monitor (61) |
| `component::zwave_js::selector::command_class::options::62` | Meter Table Push Configuration (62) |
| `component::zwave_js::selector::command_class::options::63` | Prepayment (63) |
| `component::zwave_js::selector::command_class::options::64` | Thermostat Mode (64) |
| `component::zwave_js::selector::command_class::options::65` | Prepayment Encapsulation (65) |
| `component::zwave_js::selector::command_class::options::66` | Thermostat Operating State (66) |
| `component::zwave_js::selector::command_class::options::67` | Thermostat Setpoint (67) |
| `component::zwave_js::selector::command_class::options::68` | Thermostat Fan Mode (68) |
| `component::zwave_js::selector::command_class::options::69` | Thermostat Fan State (69) |
| `component::zwave_js::selector::command_class::options::70` | Climate Control Schedule (70) |
| `component::zwave_js::selector::command_class::options::71` | Thermostat Setback (71) |
| `component::zwave_js::selector::command_class::options::72` | Rate Table Configuration (72) |
| `component::zwave_js::selector::command_class::options::73` | Rate Table Monitor (73) |
| `component::zwave_js::selector::command_class::options::74` | Tariff Table Configuration (74) |
| `component::zwave_js::selector::command_class::options::75` | Tariff Table Monitor (75) |
| `component::zwave_js::selector::command_class::options::76` | Door Lock Logging (76) |
| `component::zwave_js::selector::command_class::options::77` | Network Management Basic Node (77) |
| `component::zwave_js::selector::command_class::options::78` | Schedule Entry Lock (78) |
| `component::zwave_js::selector::command_class::options::79` | Z/IP 6LoWPAN (79) |
| `component::zwave_js::selector::command_class::options::80` | Basic Window Covering (80) |
| `component::zwave_js::selector::command_class::options::81` | Move To Position Window Covering (81) |
| `component::zwave_js::selector::command_class::options::82` | Network Management Proxy (82) |
| `component::zwave_js::selector::command_class::options::83` | Schedule (83) |
| `component::zwave_js::selector::command_class::options::84` | Network Management Primary (84) |
| `component::zwave_js::selector::command_class::options::85` | Transport Service (85) |
| `component::zwave_js::selector::command_class::options::86` | CRC-16 Encapsulation (86) |
| `component::zwave_js::selector::command_class::options::87` | Application Capability (87) |
| `component::zwave_js::selector::command_class::options::88` | Z/IP ND (88) |
| `component::zwave_js::selector::command_class::options::89` | Association Group Information (89) |
| `component::zwave_js::selector::command_class::options::90` | Device Reset Locally (90) |
| `component::zwave_js::selector::command_class::options::91` | Central Scene (91) |
| `component::zwave_js::selector::command_class::options::92` | IP Association (92) |
| `component::zwave_js::selector::command_class::options::93` | Anti-Theft (93) |
| `component::zwave_js::selector::command_class::options::94` | Z-Wave Plus Info (94) |
| `component::zwave_js::selector::command_class::options::95` | Z/IP Gateway (95) |
| `component::zwave_js::selector::command_class::options::96` | Multi Channel (96) |
| `component::zwave_js::selector::command_class::options::97` | Z/IP Portal (97) |
| `component::zwave_js::selector::command_class::options::98` | Door Lock (98) |
| `component::zwave_js::selector::command_class::options::99` | User Code (99) |

## Engelska källtexter som skiljer sig

| Fullständig nyckel | Upstream | Lokalise |
|---|---|
| `component::lyric::application_credentials::description` | ["To be able to log in to Honeywell Lyric the integration requires a client ID and secret. To acquire those, please follow the following steps.\n\n1. Go to the [Honeywell Lyric Developer Apps Dashboard]({developer_dashboard_url}).\n1. Sign up for a developer account if you don't have one yet. This is a separate account from your Honeywell account.\n1. Log in with your Honeywell Lyric developer account.\n1. Go to the **My Apps** section.\n1. Press the **CREATE NEW APP** button.\n1. Give the application a name of your choice.\n1. Set the **Callback URL** to `{redirect_url}`.\n1. Save your changes.\\n1. Copy the **Consumer Key** and paste it here as the **Client ID**, then copy the **Consumer Secret** and paste it here as the **Client Secret**."] | ["To be able to log in to Honeywell Lyric the integration requires a client ID and secret. To acquire those, please follow the following steps.\n\n1. Go to the [Honeywell Lyric Developer Apps Dashboard]({developer_dashboard_url}).\n1. Sign up for a developer account if you don't have one yet. This is a separate account from your Honeywell account.\n1. Log in with your Honeywell Lyric developer account.\n1. Go to the **My Apps** section.\n1. Press the **CREATE NEW APP** button.\n1. Give the application a name of your choice.\n1. Set the **Callback URL** to `{redirect_url}`.\n1. Save your changes.\n1. Copy the **Consumer Key** and paste it here as the **Client ID**, then copy the **Consumer Secret** and paste it here as the **Client Secret**."] |
| `component::telegram_bot::services::edit_message::fields::title::description` | ["Optional title for your notification. Will be composed as '%title\\n%message'."] | ["Optional title for your notification. Will be composed as '%title\n%message'."] |
| `component::telegram_bot::services::send_message::fields::title::description` | ["Optional title for your notification. Will be composed as '%title\\n%message'."] | ["Optional title for your notification. Will be composed as '%title\n%message'."] |

## Lokalise-poster utan aktiv källbladnyckel

| ID | Fullständig nyckel | Källa | Befintlig svenska | Bedömning |
|---:|---|---|---|---|
| 47617056 | `component::arcam_fmj::config::error` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 51117063 | `component::firmata::config::step` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 53172166 | `component::rfxtrx` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 53177741 | `component::rfxtrx::config::error` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 53177742 | `component::rfxtrx::config::step` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 56140725 | `component::dsmr::config::error` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 56140726 | `component::dsmr::config::step` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 70588913 | `component::roku::config::step::discovery_confirm::data` | key path absent from current source | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 90914990 | `component::kraken::config::error` | key path absent from current source | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 90914991 | `component::kraken::config::step::user::data` | key path absent from current source | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 114851247 | `component::switchbot::config::error` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 155095490 | `component::onewire::options::step::ack_no_options::data` | key path absent from current source | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 167250841 | `component::roon::config::step::user` | current source path is a container, not a string leaf | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 169802377 | `component::slimproto::config::step::user` | current source path is a container, not a string leaf | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 243435748 | `component::demo::issues::cold_tea::fix_flow::step` | key path absent from current source | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 420674188 | `component::cloud::config::step` | key path absent from current source | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 448847378 | `component::homeassistant::config::step` | current source path is a container, not a string leaf | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 497080706 | `component::kitchen_sink::options::step::init::data` | current source path is a container, not a string leaf | "{\"one\":\"Tom\",\"other\":\"Tomma\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 538279366 | `component::sensor::issues::units_changed::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 538279368 | `component::sensor::issues::unsupported_state_class::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 539885575 | `component::sensor::issues::state_class_removed::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 583783856 | `component::roborock::services::set_vacuum_goto_position::fields::x_coord::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 583783858 | `component::roborock::services::set_vacuum_goto_position::fields::y_coord::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 625224017 | `component::sensor::issues::mean_type_changed::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 738636767 | `component::actron_air::config::step::connection_error::data` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 738636770 | `component::actron_air::config::step::timeout::data` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 803789213 | `component::vacuum::issues::segments_changed::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 807016177 | `component::vacuum::issues::segments_mapping_not_configured::description` | key path absent from current source | "" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 839758710 | `component::github::config::step` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 870971048 | `component::klik_aan_klik_uit::config::error` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 900413154 | `component::monzo::config::step::approval_timeout::data` | current source path is a container, not a string leaf | "{\"one\":\"\",\"other\":\"\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |
| 900413157 | `component::monzo::config::step::connection_error::data` | current source path is a container, not a string leaf | "{\"one\":\"Tom\",\"other\":\"Tom\"}" | Behåll som källmetadata-uppföljning; ingen ny översättning utan giltig källsträng. |

## Nästa arbete

1. Lös Lokalise-behörighet för att skapa/importera de 203 saknade nycklarna; därefter granska och spara varje svensk måltext.
2. Rätta, återaktivera eller dokumenterat avföra de 32 källtomma/inaktuella Lokalise-posterna.
3. Följ upp de tre engelska källdrifterna med upstream-ändring eller källkontroll.
4. Granska de 9 360 aktiva översättningsnycklar som inte finns i nuvarande Core-källa och redovisa arkivstatus separat.
