# Home Assistant Core – övriga aktuella Lokalise-luckor 2026-12-22

## Omfattning

Ytterligare 134 tomma svenska mål (109 befintliga Core-nycklar, 21 nyinkomna Bosch/Škoda/Sonos/Rehlko-nycklar och 4 nyinkomna Zendure-nycklar) granskades och skrevs till Lokalise. Exakt key name, key ID, English-källtext och svensk translation ID verifierades före varje skrivning. Alla 134 översättningar lästes tillbaka från API:t och matchade förslagen exakt.

## Granskningsverktyg

- l10n-lint: 0 fel och 0 varningar för de granskade batcherna. I 109-strängars batchen fanns en informativ längdnotis för ”Upload” → ”Uppladdningshastighet”; hastighetsbetydelsen behölls.
- msgfmt --check --check-format: godkänd för samtliga batcher.
- svlang skrivregler, svengelska och consistency: utan fel/fynd i samtliga batcher.
- Hunspell-sv: träffar består av tekniska identifierare, produktnamn och fältvärden (bland annat EAN, EVSE, VoIP, Rehlko och `hacs.json`).
- Swedish TM användes för exakta matchningar: ”Sleep” → ”Insomningstimer” finns för en LG-fjärrkontrollskod, men för SwitchBot-ljuseffekten valdes ”Sömnläge”; ”Starlight” → ”Stjärnljus” och ”Bypass” → ”Bypass” användes i motsvarande tekniska sammanhang. ”Maximum charging current” följer TM: ”Maximal laddningsström”.
- Swedish FOSS terminology kontrollerades för bland annat färg, ljusstyrka, inkommande/utgående, aviseringar, virtuella miljöer och temperatur. Generiska träffar följdes bara när betydelsen passade; tekniskt ”Generator” och Matter-/batteritermer behåller sin domänbetydelse.
- Platshållare kontrollerades mot källtext. Markdown-länkar och alla Sonos-adresser/variabler bevaras; mismatchar: 0.

## Källkontext

Lokal HA Core-checkout i arbetsytan är `45570187c1096169efe67aad1dcf0890aef6f935` (2026-11-30). De livehämtade nycklarna och engelska texterna i denna rapport kontrollerades direkt i Lokalise. Checkouten saknar Zendure-integrationen och nyare nyckelvägar för de nytillkomna batcherna. Därför anges ingen lokal kodrevision som exakt källa till dessa nya rader.

## Granskade och verifierade Lokalise-värden

| Lokalise key | English source | Svenska | Readback |
|---|---|---|---|
| `component::matter::entity::select::all_buttons_led_off_color::name` | All buttons LED off color | LED-färg när alla knappar är släckta | verified |
| `component::matter::entity::select::led_brightness_mode::name` | LED brightness mode | LED-ljusstyrkeläge | verified |
| `component::matter::entity::select::led_off_color::name` | LED off color | LED-färg när den är släckt | verified |
| `component::matter::entity::select::led_off_white_tone::name` | LED off white tone | Vitt ljus när den är släckt | verified |
| `component::matter::entity::select::led_on_white_tone::name` | LED on white tone | Vitt ljus när den är tänd | verified |
| `component::matter::entity::switch::power_lock::name` | Power lock | Strömlås | verified |
| `component::matter::entity::binary_sensor::evse_discharging_status::name` | Discharging status | Urladdningsstatus | verified |
| `component::matter::entity::sensor::evse_max_discharge_current::name` | Max discharge current | Maximal urladdningsström | verified |
| `component::matter::entity::sensor::evse_session_energy_discharged::name` | Session energy discharged | Urladdad energi under sessionen | verified |
| `component::matter::entity::switch::evse_discharging_switch::name` | Enable discharging | Aktivera urladdning | verified |
| `component::matter::exceptions::evse_discharge_circuit_capacity_unknown::message` | Can't enable discharging: the EVSE has no circuit capacity configured (it reports 0 A). | Det går inte att aktivera urladdning: ingen kapacitet har angetts för EVSE-kretsen (den rapporterar 0 A). | verified |
| `component::balboa::config::step::discovery_confirm::description` | Do you want to set up the spa at {host}? | Vill du konfigurera spabadet på {host}? | verified |
| `component::openevse::config::step::discovery_confirm::description` | Do you want to set up {name}? | Vill du konfigurera {name}? | verified |
| `component::velbus::config::step::discovery_confirm::description` | Do you want to set up {name}? | Vill du konfigurera {name}? | verified |
| `component::indevolt::entity::sensor::battery_pack_1_soh::name` | Battery pack 1 SOH | SOH för batteripaket 1 | verified |
| `component::indevolt::entity::sensor::battery_pack_2_soh::name` | Battery pack 2 SOH | SOH för batteripaket 2 | verified |
| `component::indevolt::entity::sensor::battery_pack_3_soh::name` | Battery pack 3 SOH | SOH för batteripaket 3 | verified |
| `component::indevolt::entity::sensor::battery_pack_4_soh::name` | Battery pack 4 SOH | SOH för batteripaket 4 | verified |
| `component::indevolt::entity::sensor::battery_pack_5_soh::name` | Battery pack 5 SOH | SOH för batteripaket 5 | verified |
| `component::indevolt::entity::sensor::main_soh::name` | Main SOH | SOH för huvudbatteriet | verified |
| `component::midea::entity::sensor::humidity_level::name` | Humidity level | Luftfuktighet | verified |
| `component::matter::entity::sensor::energy_periodic::name` | Periodic energy | Energi under perioden | verified |
| `component::matter::entity::sensor::energy_periodic_exported::name` | Periodic energy exported | Exporterad energi under perioden | verified |
| `component::hassio::system_health::info::virtualization` | Virtualization | Virtualisering | verified |
| `component::cloud::system_health::info::certificate_alternative_names` | Certificate alternative names | Alternativa certifikatnamn | verified |
| `component::cloud::system_health::info::certificate_expire_date` | Certificate expiration date | Certifikatets utgångsdatum | verified |
| `component::cloud::system_health::info::certificate_fingerprint` | Certificate fingerprint | Certifikatets fingeravtryck | verified |
| `component::cloud::system_health::info::cloud_ice_servers_enabled` | ICE servers enabled | ICE-servrar aktiverade | verified |
| `component::cloud::system_health::info::iot_last_disconnect_clean` | Relayer last disconnect clean | Senaste frånkopplingen från reläservern avslutades korrekt | verified |
| `component::cloud::system_health::info::iot_last_disconnect_reason` | Relayer last disconnect reason | Orsak till senaste frånkopplingen från reläservern | verified |
| `component::cloud::system_health::info::iot_state` | Relayer state | Reläserverns status | verified |
| `component::cloud::system_health::info::iot_tries` | Relayer reconnection attempts | Antal återanslutningsförsök till reläservern | verified |
| `component::islamic_prayer_times::options::step::custom::description` | Configure custom solar depression angles for prayer time calculations. | Konfigurera egna vinklar för solens läge under horisonten vid beräkning av bönetider. | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::asr_offset` | Asr | Asr | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::dhuhr_offset` | Dhuhr | Dhuhr | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::fajr_offset` | Fajr | Fajr | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::isha_offset` | Isha | Isha | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::maghrib_offset` | Maghrib | Maghrib | verified |
| `component::islamic_prayer_times::options::step::custom::sections::offsets::data::midnight_offset` | Midnight | Midnatt | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::party` | Party | Fest | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::rainbow` | Rainbow | Regnbåge | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::rock` | Rock | Rock | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::romance` | Romance | Romantik | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::sleep` | Sleep | Sömnläge | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::starlight` | Starlight | Stjärnljus | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::starlit_sky` | Starlit Sky | Stjärnhimmel | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::sunrise` | Sunrise | Soluppgång | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::sunset` | Sunset | Solnedgång | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::valentine_day` | Valentine's Day | Alla hjärtans dag | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::vitality` | Vitality | Vitalitet | verified |
| `component::switchbot_cloud::entity::light::color_light::state_attributes::effect::state::waves` | Waves | Vågor | verified |
| `component::switchbot_cloud::entity::light::main_light::name` | Main light | Huvudbelysning | verified |
| `component::switchbot_cloud::exceptions::missing_static_color::message` | A static RGB color is required to cancel the current light effect. | En fast RGB-färg krävs för att avbryta den aktuella ljuseffekten. | verified |
| `component::bosch_shc::entity::sensor::energy_yield::name` | Energy yield | Energiproduktion | verified |
| `component::unifi::entity::sensor::speedtest_download::name` | Speedtest download | Nedladdningshastighet | verified |
| `component::unifi::entity::sensor::speedtest_ping::name` | Speedtest ping | Svarstid | verified |
| `component::unifi::entity::sensor::speedtest_upload::name` | Speedtest upload | Uppladdningshastighet | verified |
| `component::tesla_fleet::exceptions::rear_trunk_state_unknown::message` | The rear trunk position is unknown, so it cannot be opened or closed. Wake the vehicle and try again. | Bakluckans läge är okänt, så den kan inte öppnas eller stängas. Väck bilen och försök igen. | verified |
| `component::marketplace::exceptions::version_repository_manifest_invalid::message` | The hacs.json file of version {version} of {repository} is not a valid JSON object. | Filen hacs.json för version {version} av {repository} är inte ett giltigt JSON-objekt. | verified |
| `component::marketplace::exceptions::version_repository_manifest_status::message` | The hacs.json file of version {version} of {repository} could not be downloaded, {url} answered with status {status}. | Filen hacs.json för version {version} av {repository} kunde inte hämtas. {url} svarade med status {status}. | verified |
| `component::matter::entity::switch::led_idle_sensing::name` | LED idle sensing | LED-avkänning i viloläge | verified |
| `component::systemmonitor::options::step::init::sections::legacy::data::resources` | Resources | Resurser | verified |
| `component::systemmonitor::options::step::init::sections::legacy::data_description::resources` | Deselect a resource to remove it. Removed disks that are not mounted also have their sensors removed. | Avmarkera en resurs för att ta bort den. Sensorerna för borttagna diskar som inte är monterade tas också bort. | verified |
| `component::systemmonitor::options::step::init::sections::legacy::description` | Resources that were imported from the YAML configuration. | Resurser som importerats från YAML-konfigurationen. | verified |
| `component::systemmonitor::options::step::init::sections::legacy::name` | Imported YAML resources | Importerade YAML-resurser | verified |
| `component::bosch_shc::entity::switch::pre_alarm_enabled::name` | Pre-alarm | Förlarm | verified |
| `component::kodi::exceptions::communication_error::message` | Could not communicate with {name}. | Det gick inte att kommunicera med {name}. | verified |
| `component::kodi::exceptions::invalid_media_id::message` | Media ID {media_id} is not a number. | Medie-ID:t {media_id} är inte ett tal. | verified |
| `component::kodi::exceptions::invalid_seek_position::message` | Seek position {position} is out of range. | Sökpositionen {position} ligger utanför intervallet. | verified |
| `component::kodi::exceptions::kodi_error::message` | {name} returned an error or an invalid response. | {name} returnerade ett fel eller ett ogiltigt svar. | verified |
| `component::kodi::exceptions::kodi_off::message` | Cannot run the action while {name} is off. | Åtgärden kan inte köras när {name} är avstängd. | verified |
| `component::kodi::exceptions::no_active_player::message` | Shuffle cannot be set while {name} is not playing anything. | Det går inte att aktivera slumpvis uppspelning när {name} inte spelar något. | verified |
| `component::kodi::exceptions::no_active_player_seek::message` | Cannot seek while {name} is not playing anything. | Det går inte att söka när {name} inte spelar något. | verified |
| `component::wake_on_lan::config::error::invalid_address` | The broadcast address is not a valid IP address or hostname. | Sändningsadressen är inte en giltig IP-adress eller ett giltigt värdnamn. | verified |
| `component::wake_on_lan::config::error::invalid_mac_address` | The MAC address is not valid. Use the format AA:BB:CC:DD:EE:FF. | MAC-adressen är ogiltig. Använd formatet AA:BB:CC:DD:EE:FF. | verified |
| `component::wake_on_lan::options::error::invalid_address` | The broadcast address is not a valid IP address or hostname. | Sändningsadressen är inte en giltig IP-adress eller ett giltigt värdnamn. | verified |
| `component::zwave_js::entity::number::wake_up_interval::name` | Wake-up interval | Uppvakningsintervall | verified |
| `component::zwave_js::exceptions::invalid_wake_up_interval::message` | {value} is not a wake-up interval this device supports. | {value} är inte ett uppvakningsintervall som enheten stöder. | verified |
| `component::homee::entity::sensor::ventilation_level::name` | Ventilation Level | Ventilationsnivå | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::name` | Boiler operating phase | Pannans driftfas | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::cleaning` | Cleaning | Rengöring | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::cleaning_grate` | Cleaning grate | Rengöring av rostret | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::fill_combustion_chamber` | Filling combustion chamber | Fyller förbränningskammaren | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::filltime_ignition` | Igniting | Tänder | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::flush_combustion_chamber` | Flushing combustion chamber | Spolar förbränningskammaren | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::load` | Load operation | Drift | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::off` | Off | Av | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::refill_ignition` | Re-igniting | Tänder på nytt | verified |
| `component::vicare::entity::sensor::boiler_operating_phase::state::trailing_load` | Run-on | Eftergång | verified |
| `component::bosch_shc::entity::button::intrusion_alarm_mute::name` | Mute alarm | Tysta larmet | verified |
| `component::bosch_shc::entity::switch::rcd_warning::name` | RCD warning | Varning för jordfelsbrytaren | verified |
| `component::vitesy::entity::sensor::volatile_organic_compounds_index::name` | Volatile organic compounds index | Index för flyktiga organiska föreningar | verified |
| `component::prana::entity::sensor::extract_temperature::name` | Extract temperature | Frånluftstemperatur | verified |
| `component::prana::entity::sensor::supply_temperature::name` | Supply temperature | Tilluftstemperatur | verified |
| `component::fastdotcom::entity::sensor::unloaded_ping::name` | Unloaded ping | Ping utan belastning | verified |
| `component::fastdotcom::entity::sensor::upload::name` | Upload | Uppladdningshastighet | verified |
| `component::skoda::entity::binary_sensor::charging_cable_lock::name` | Charging cable lock | Lås för laddkabeln | verified |
| `component::sfr_box::entity::event::voip_callhistorylist::name` | VoIP call history | VoIP-samtalshistorik | verified |
| `component::sfr_box::entity::event::voip_callhistorylist::state_attributes::event_type::state::incoming` | Incoming | Inkommande | verified |
| `component::sfr_box::entity::event::voip_callhistorylist::state_attributes::event_type::state::missed` | Missed | Missat | verified |
| `component::sfr_box::entity::event::voip_callhistorylist::state_attributes::event_type::state::outgoing` | Outgoing | Utgående | verified |
| `component::starlink::entity::sensor::obstruction::name` | Obstruction | Hinder | verified |
| `component::starlink::entity::sensor::obstruction_duration::name` | Obstruction duration | Hindertid | verified |
| `component::starlink::entity::sensor::obstruction_interval::name` | Obstruction interval | Hinderintervall | verified |
| `component::engie_be::device::ean_electricity::name` | Electricity (EAN {ean}) | El (EAN {ean}) | verified |
| `component::engie_be::device::ean_gas::name` | Gas (EAN {ean}) | Gas (EAN {ean}) | verified |
| `component::engie_be::device::ean_unknown::name` | EAN {ean} | EAN {ean} | verified |
| `component::engie_be::exceptions::remove_device_active_service_point::message` | This metering point is still part of your ENGIE account and is added back automatically. | Den här mätpunkten ingår fortfarande i ditt ENGIE-konto och läggs automatiskt till igen. | verified |
| `component::engie_be::exceptions::remove_device_unverifiable::message` | This device could not be verified against your ENGIE account. Try again later. | Det gick inte att verifiera enheten mot ditt ENGIE-konto. Försök igen senare. | verified |
| `component::bosch_smart_camera::entity::number::speaker_level::name` | Speaker level | Högtalarnivå | verified |
| `component::bosch_smart_camera::exceptions::invalid_speaker_level::message` | The speaker level must be a number between 0 and 100. | Högtalarnivån måste vara ett tal mellan 0 och 100. | verified |
| `component::bosch_smart_camera::exceptions::speaker_level_failed::message` | Unable to change the speaker level at Bosch. | Det går inte att ändra högtalarnivån hos Bosch. | verified |
| `component::skoda::entity::select::max_charging_current::name` | Maximum charging current | Maximal laddningsström | verified |
| `component::skoda::entity::switch::reduced_charging_current::name` | Reduced charging current | Reducerad laddström | verified |
| `component::sonos::issues::subscriptions_failed_advertise::description` | Falling back to polling for {speaker_name}, functionality may be limited.<br><br>Sonos device at {device_ip} cannot reach Home Assistant at {listener_address} (advertising as {advertise_ip}).<br><br>See our [documentation]({sub_fail_url}) for more information on how to solve this issue. | Övergår till regelbundna förfrågningar för {speaker_name}; vissa funktioner kan vara begränsade.<br><br>Sonos-enheten på {device_ip} kan inte nå Home Assistant på {listener_address} (annonserar sig som {advertise_ip}).<br><br>Mer information om hur du åtgärdar problemet finns i [dokumentationen]({sub_fail_url}). | verified |
| `component::sonos::issues::subscriptions_failed_advertise::title` | Networking error: subscriptions failed for {speaker_name} | Nätverksfel: prenumerationerna misslyckades för {speaker_name} | verified |
| `component::rehlko::exceptions::device_not_found::message` | The selected device is not a Rehlko generator. | Den valda enheten är inte en Rehlko-generator. | verified |
| `component::rehlko::selector::message_type::options::alerts` | Alerts | Larm | verified |
| `component::rehlko::selector::message_type::options::events` | Events | Händelser | verified |
| `component::rehlko::selector::message_type::options::notifications` | Notifications | Aviseringar | verified |
| `component::rehlko::services::get_messages::description` | Gets the alerts, events or notifications of a generator, newest first. | Hämtar en generators larm, händelser eller aviseringar, med de senaste först. | verified |
| `component::rehlko::services::get_messages::fields::device_id::description` | The generator to get the messages of. | Generatorn vars meddelanden ska hämtas. | verified |
| `component::rehlko::services::get_messages::fields::device_id::name` | Generator | Generator | verified |
| `component::rehlko::services::get_messages::fields::last_message_id::description` | Only return the messages newer than the message with this ID. If the message is no longer listed, all messages are returned. | Returnera endast meddelanden som är nyare än meddelandet med detta ID. Om meddelandet inte längre finns i listan returneras alla meddelanden. | verified |
| `component::rehlko::services::get_messages::fields::last_message_id::name` | Last message ID | Senaste meddelandets ID | verified |
| `component::rehlko::services::get_messages::fields::limit::description` | The maximum number of messages to return, newest first. | Maximalt antal meddelanden som ska returneras, med de senaste först. | verified |
| `component::rehlko::services::get_messages::fields::limit::name` | Limit | Maximalt antal | verified |
| `component::rehlko::services::get_messages::fields::message_type::description` | The type of messages to get. | Typ av meddelanden som ska hämtas. | verified |
| `component::rehlko::services::get_messages::fields::message_type::name` | Message type | Meddelandetyp | verified |
| `component::rehlko::services::get_messages::name` | Get messages | Hämta meddelanden | verified |
| `component::zendure::entity::binary_sensor::battery_heating::name` | Battery heating | Batteriuppvärmning | verified |
| `component::zendure::entity::binary_sensor::bypass::name` | Bypass | Bypass | verified |
| `component::zendure::entity::binary_sensor::reverse_flow::name` | Reverse flow | Omvänt flöde | verified |
| `component::zendure::entity::binary_sensor::soc_calibration::name` | Battery calibration | Batterikalibrering | verified |

## Kvarvarande tomma mål vid slutkontroll

En ny livefråga till Lokalise efter uppladdning gav 25 tomma svenska mål: 8 nycklar har tom engelsk källtext och 17 har tomma pluralmallar (`{"one":"","other":""}`). Inga tomma mål med användbar engelsk källtext återstod vid kontrollen. Dessa 25 lämnades orörda eftersom källtext/pluralinnehåll saknas.
