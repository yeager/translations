# Home Assistant Core: radgranskning 18158–18277

Alla 120 positioner granskades mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; samtliga nycklar finns i manifestet. Ändringar sparades och verifierades med API-återläsning.

## Täckning och verifiering

- 115 poster matchar aktuell källtext; 2 är referenser som verifierats mot sina ägare.
- 3 nycklar saknar aktuell källväg; samtliga var tidigare rapporterade.
- 32 rättelser sparades och lästes tillbaka. Platshållare 120/120, tomma mål 0, pluralnycklar 0.
- Hunspell saknade inga ord i ändringarna; `svlang` skrivregler och anglicismkontroll gav inga fynd.
- TMX validerar med 57 775 enheter, varav 56 592 med Lokalise-ID; 120 enheter lades till eller ersattes.

## Sparade ändringar

### `component::goalzero::entity::binary_sensor::input_detected::name`

- Engelska: Input detected
- Före: Ingång detekterad
- Efter: Ingångssignal detekterad
- Kommentar: Sensor av typen effekt visar att en ingångssignal har identifierats; den nuvarande ordföljden är onaturlig.

### `component::goalzero::entity::sensor::amps_in::name`

- Engelska: Current in
- Före: Ström in
- Efter: Ingående ström
- Kommentar: Goal Zero-sensorn mäter ström i ampere; använder naturlig svensk riktningsterm.

### `component::goalzero::entity::sensor::amps_out::name`

- Engelska: Current out
- Före: Ström ut
- Efter: Utgående ström
- Kommentar: Goal Zero-sensorn mäter ström i ampere; använder naturlig svensk riktningsterm.

### `component::goalzero::entity::sensor::soc_percent::name`

- Engelska: State of charge percent
- Före: Laddningsstatus procent
- Efter: Laddningsgrad
- Kommentar: Sensorn visar batteriets laddning i procent, inte ett laddningsstatusläge.

### `component::goalzero::entity::sensor::time_to_empty_full::name`

- Engelska: Time to empty/full
- Före: Tid till tom/full
- Efter: Tid tills batteriet är tomt eller fulladdat
- Kommentar: Gör tydligt vad som blir tomt/fulladdat och undviker snedstreck i etiketten.

### `component::goalzero::entity::sensor::timestamp::name`

- Engelska: Total run time
- Före: Total körtid
- Efter: Total drifttid
- Kommentar: Sensorvärdet är ackumulerad drifttid för kraftstationen.

### `component::goalzero::entity::sensor::wifi_strength::name`

- Engelska: Wi-Fi strength
- Före: WiFi-styrka
- Efter: Wi-Fi-signalstyrka
- Kommentar: Etablerad svensk stavning och förtydligar att signalen avses.

### `component::goalzero::entity::switch::v12_port_status::name`

- Engelska: 12V port status
- Före: Status för 12V-port
- Efter: Status för 12 V-port
- Kommentar: Sätter mellanrum mellan tal och enhet enligt svensk skrivning.

### `component::huawei_lte::entity::binary_sensor::sms_storage_full::name`

- Engelska: SMS storage full
- Före: SMS-lagring fullt
- Efter: SMS-lagringen är full
- Kommentar: Rättar kongruens och gör statusen till en fullständig svensk fras.

### `component::huawei_lte::entity::sensor::current_connection_download::name`

- Engelska: Current connection download
- Före: Aktuell anslutning nedladdning
- Efter: Nedladdning under aktuell anslutning
- Kommentar: Rättar ordföljd och anger att datamängden hör till den aktiva anslutningen.

### `component::huawei_lte::entity::sensor::current_connection_duration::name`

- Engelska: Current connection duration
- Före: Aktuell anslutningstid
- Efter: Anslutningstid för aktuell anslutning
- Kommentar: Rättar den tvetydiga sammansättningen.

### `component::huawei_lte::entity::sensor::current_connection_upload::name`

- Engelska: Current connection upload
- Före: Aktuell anslutning uppladdning
- Efter: Uppladdning under aktuell anslutning
- Kommentar: Rättar ordföljd och anger att datamängden hör till den aktiva anslutningen.

### `component::huawei_lte::entity::sensor::current_day_transfer::name`

- Engelska: Current day transfer
- Före: Aktuell dag överföring
- Efter: Dataöverföring i dag
- Kommentar: Rättar ordföljd och anger att det gäller överförd datamängd.

### `component::huawei_lte::entity::sensor::current_month_download::name`

- Engelska: Current month download
- Före: Aktuell månad nedladdning
- Efter: Nedladdning denna månad
- Kommentar: Rättar ordföljd och tydliggör perioden.

### `component::huawei_lte::entity::sensor::current_month_upload::name`

- Engelska: Current month upload
- Före: Aktuell månad uppladdning
- Efter: Uppladdning denna månad
- Kommentar: Rättar ordföljd och tydliggör perioden.

### `component::huawei_lte::entity::sensor::downlink_bandwidth::name`

- Engelska: Downlink bandwidth
- Före: Nedlänk bandbredd
- Efter: Bandbredd för nedlänken
- Kommentar: Rättar ordföljd i den sammansatta nätverkstermen.

### `component::huawei_lte::entity::sensor::downlink_frequency::name`

- Engelska: Downlink frequency
- Före: Nedlänk frekvens
- Efter: Nedlänksfrekvens
- Kommentar: Naturlig svensk sammansättning.

### `component::huawei_lte::entity::sensor::downlink_mcs::name`

- Engelska: Downlink MCS
- Före: Nedlänk MCS
- Efter: MCS för nedlänken
- Kommentar: Sätter nätverksförkortningen efter den beskrivande delen.

### `component::huawei_lte::entity::sensor::lte_downlink_frequency::name`

- Engelska: LTE downlink frequency
- Före: LTE nedlänk frekvens
- Efter: LTE-nedlänksfrekvens
- Kommentar: Rättar svensk sammansättning och bindestreck kring LTE.

### `component::huawei_lte::entity::sensor::lte_uplink_frequency::name`

- Engelska: LTE uplink frequency
- Före: LTE upplänk frekvens
- Efter: LTE-upplänksfrekvens
- Kommentar: Rättar svensk sammansättning och bindestreck kring LTE.

### `component::huawei_lte::entity::sensor::sms_deleted_device::name`

- Engelska: SMS deleted (device)
- Före: SMS raderat (enhet)
- Efter: Raderade SMS (enhet)
- Kommentar: Rättar ordföljd; sensorn räknar raderade meddelanden.

### `component::huawei_lte::entity::sensor::sms_unread::name`

- Engelska: SMS unread
- Före: SMS olästa
- Efter: Olästa SMS
- Kommentar: Naturlig svensk ordföljd.

### `component::huawei_lte::entity::sensor::sms_unread_device::name`

- Engelska: SMS unread (device)
- Före: SMS olästa (enhet)
- Efter: Olästa SMS (enhet)
- Kommentar: Naturlig svensk ordföljd.

### `component::huawei_lte::entity::sensor::sms_unread_sim::name`

- Engelska: SMS unread (SIM)
- Före: SMS olästa (SIM)
- Efter: Olästa SMS (SIM)
- Kommentar: Naturlig svensk ordföljd.

### `component::huawei_lte::entity::sensor::total_download::name`

- Engelska: Total download
- Före: Total nedladdning
- Efter: Nedladdad datamängd totalt
- Kommentar: Anger att sensorn avser kumulativ mängd data, inte en nedladdningsåtgärd.

### `component::huawei_lte::entity::sensor::total_upload::name`

- Engelska: Total upload
- Före: Total uppladdning
- Efter: Uppladdad datamängd totalt
- Kommentar: Anger att sensorn avser kumulativ mängd data, inte en uppladdningsåtgärd.

### `component::huawei_lte::entity::sensor::transmit_power::name`

- Engelska: Transmit power
- Före: Sändareffekt
- Efter: Sändningseffekt
- Kommentar: Etablerad term för radiofrekvensens transmit power.

### `component::huawei_lte::entity::sensor::uplink_bandwidth::name`

- Engelska: Uplink bandwidth
- Före: Upplänk bandbredd
- Efter: Bandbredd för upplänken
- Kommentar: Rättar ordföljd i den sammansatta nätverkstermen.

### `component::huawei_lte::entity::sensor::uplink_frequency::name`

- Engelska: Uplink frequency
- Före: Upplänk frekvens
- Efter: Upplänksfrekvens
- Kommentar: Naturlig svensk sammansättning.

### `component::huawei_lte::entity::sensor::uplink_mcs::name`

- Engelska: Uplink MCS
- Före: Upplänk MCS
- Efter: MCS för upplänken
- Kommentar: Sätter nätverksförkortningen efter den beskrivande delen.

### `component::huawei_lte::entity::sensor::wifi_clients_connected::name`

- Engelska: Wi-Fi clients connected
- Före: WiFi-klienter anslutna
- Efter: Anslutna Wi-Fi-klienter
- Kommentar: Etablerad svensk skrivning och naturlig ordföljd.

### `component::huawei_lte::entity::switch::wifi_guest_network::name`

- Engelska: Wi-Fi guest network
- Före: WiFi gästnätverk
- Efter: Wi-Fi-gästnätverk
- Kommentar: Etablerad svensk skrivning av Wi-Fi och korrekt sammansättning.

## Källfrånvarande uppföljningar

- `component::withings::config::abort::oauth_error` — befintlig översättning: Ogiltiga data för åtkomsttoken mottogs.; källan saknas i aktuell snapshot och nyckeln har tidigare rapporterats.
- `component::vulcan::entity::calendar::calendar::name` — befintlig översättning: Kalender; källan saknas i aktuell snapshot och nyckeln har tidigare rapporterats.
- `component::sun::entity::sensor::solar_rising::name` — befintlig översättning: Stigande sol; källan saknas i aktuell snapshot och nyckeln har tidigare rapporterats.

## Terminologisk bedömning

Goal Zero-procenten har etiketten ”Laddningsgrad”. Huawei LTE-etiketter använder svensk ordföljd för ned-/upplänk, datamängder och SMS-status. Radioförkortningar som ARFCN, EARFCN, CQI, MCS, RSCP, RSRP, RSRQ, RSSI, SINR, LAC och PLMN är tekniska identifierare och har behållits.

## Samtliga granskade nycklar

- 18158: `component::binary_sensor::entity_component::tamper::name` — Tamper → Sabotage
- 18159: `component::binary_sensor::entity_component::tamper::state::off` — Clear → Klar
- 18160: `component::binary_sensor::entity_component::tamper::state::on` — Tampering detected → Sabotage upptäckt
- 18161: `component::goalzero::entity::binary_sensor::app_online::name` — App online → Appen är online
- 18162: `component::goalzero::entity::binary_sensor::backlight::name` — Backlight → Bakgrundsbelysning
- 18163: `component::goalzero::entity::binary_sensor::input_detected::name` — Input detected → Ingångssignal detekterad
- 18164: `component::goalzero::entity::sensor::amps_in::name` — Current in → Ingående ström
- 18165: `component::goalzero::entity::sensor::amps_out::name` — Current out → Utgående ström
- 18166: `component::goalzero::entity::sensor::ip_addr::name` — IP address → IP-adress
- 18167: `component::goalzero::entity::sensor::soc_percent::name` — State of charge percent → Laddningsgrad
- 18168: `component::goalzero::entity::sensor::ssid::name` — Wi-Fi SSID → Wi-Fi-SSID
- 18169: `component::goalzero::entity::sensor::time_to_empty_full::name` — Time to empty/full → Tid tills batteriet är tomt eller fulladdat
- 18170: `component::goalzero::entity::sensor::timestamp::name` — Total run time → Total drifttid
- 18171: `component::goalzero::entity::sensor::watts_in::name` — Power in → Effekt in
- 18172: `component::goalzero::entity::sensor::watts_out::name` — Power out → Effekt ut
- 18173: `component::goalzero::entity::sensor::wh_out::name` — Energy out → Energi ut
- 18174: `component::goalzero::entity::sensor::wh_stored::name` — Energy stored → Lagrad energi
- 18175: `component::goalzero::entity::sensor::wifi_strength::name` — Wi-Fi strength → Wi-Fi-signalstyrka
- 18176: `component::goalzero::entity::switch::ac_port_status::name` — AC port status → Status för AC-port
- 18177: `component::goalzero::entity::switch::usb_port_status::name` — USB port status → Status för USB-port
- 18178: `component::goalzero::entity::switch::v12_port_status::name` — 12V port status → Status för 12 V-port
- 18179: `component::system_bridge::entity::media_player::media::name` — Media → Media
- 18180: `component::idasen_desk::config::error::auth_failed` — Unable to authenticate with the desk. This is usually solved by using an ESPHome Bluetooth Proxy. Please check the integration documentation for alternative workarounds. → Det går inte att autentisera med skrivbordet. Det kan vanligtvis lösas genom att använda en ESPHome Bluetooth-proxy. Se integrationens dokumentation för alternativa lösningar.
- 18181: `component::withings::config::abort::oauth_error` — Received invalid token data. → Ogiltiga data för åtkomsttoken mottogs.
- 18182: `component::huawei_lte::entity::binary_sensor::24ghz_wifi_status::name` — Wi-Fi status (2.4GHz) → 2,4 GHz Wi-Fi-status
- 18183: `component::huawei_lte::entity::binary_sensor::5ghz_wifi_status::name` — Wi-Fi status (5GHz) → 5 GHz Wi-Fi-status
- 18184: `component::huawei_lte::entity::binary_sensor::mobile_connection::name` — Mobile connection → Mobilanslutning
- 18185: `component::huawei_lte::entity::binary_sensor::sms_storage_full::name` — SMS storage full → SMS-lagringen är full
- 18186: `component::huawei_lte::entity::binary_sensor::wifi_status::name` — Wi-Fi status → Wi-Fi-status
- 18187: `component::huawei_lte::entity::sensor::arfcn::name` — ARFCN → ARFCN
- 18188: `component::huawei_lte::entity::sensor::band::name` — Band → Band
- 18189: `component::huawei_lte::entity::sensor::base_station_identity_code::name` — Base station identity code → Basstationens identitetskod
- 18190: `component::huawei_lte::entity::sensor::cell_id::name` — Cell ID → Cell-ID
- 18191: `component::huawei_lte::entity::sensor::cqi0::name` — CQI 0 → CQI 0
- 18192: `component::huawei_lte::entity::sensor::cqi1::name` — CQI 1 → CQI 1
- 18193: `component::huawei_lte::entity::sensor::current_connection_download::name` — Current connection download → Nedladdning under aktuell anslutning
- 18194: `component::huawei_lte::entity::sensor::current_connection_duration::name` — Current connection duration → Anslutningstid för aktuell anslutning
- 18195: `component::huawei_lte::entity::sensor::current_connection_upload::name` — Current connection upload → Uppladdning under aktuell anslutning
- 18196: `component::huawei_lte::entity::sensor::current_day_transfer::name` — Current day transfer → Dataöverföring i dag
- 18197: `component::huawei_lte::entity::sensor::current_download_rate::name` — Current download rate → Aktuell nedladdningshastighet
- 18198: `component::huawei_lte::entity::sensor::current_month_download::name` — Current month download → Nedladdning denna månad
- 18199: `component::huawei_lte::entity::sensor::current_month_upload::name` — Current month upload → Uppladdning denna månad
- 18200: `component::huawei_lte::entity::sensor::current_upload_rate::name` — Current upload rate → Aktuell uppladdningshastighet
- 18201: `component::huawei_lte::entity::sensor::downlink_bandwidth::name` — Downlink bandwidth → Bandbredd för nedlänken
- 18202: `component::huawei_lte::entity::sensor::downlink_frequency::name` — Downlink frequency → Nedlänksfrekvens
- 18203: `component::huawei_lte::entity::sensor::downlink_mcs::name` — Downlink MCS → MCS för nedlänken
- 18204: `component::huawei_lte::entity::sensor::earfcn::name` — EARFCN → EARFCN
- 18205: `component::huawei_lte::entity::sensor::ecio::name` — EC/IO → EC/IO
- 18206: `component::huawei_lte::entity::sensor::enodeb_id::name` — eNodeB ID → eNodeB-ID
- 18207: `component::huawei_lte::entity::sensor::lac::name` — LAC → LAC
- 18208: `component::huawei_lte::entity::sensor::lte_downlink_frequency::name` — LTE downlink frequency → LTE-nedlänksfrekvens
- 18209: `component::huawei_lte::entity::sensor::lte_uplink_frequency::name` — LTE uplink frequency → LTE-upplänksfrekvens
- 18210: `component::huawei_lte::entity::sensor::operator_code::name` — Operator code → Operatörskod
- 18211: `component::huawei_lte::entity::sensor::operator_name::name` — Operator name → Operatörens namn
- 18212: `component::huawei_lte::entity::sensor::operator_search_mode::name` — Operator search mode → Operatörens sökläge
- 18213: `component::huawei_lte::entity::sensor::pci::name` — PCI → PCI
- 18214: `component::huawei_lte::entity::sensor::plmn::name` — PLMN → PLMN
- 18215: `component::huawei_lte::entity::sensor::primary_dns_server::name` — Primary DNS server → Primär DNS-server
- 18216: `component::huawei_lte::entity::sensor::primary_ipv6_dns_server::name` — Primary IPv6 DNS server → Primär IPv6 DNS-server
- 18217: `component::huawei_lte::entity::sensor::rac::name` — RAC → RAC
- 18218: `component::huawei_lte::entity::sensor::rrc_status::name` — RRC status → RRC-status
- 18219: `component::huawei_lte::entity::sensor::rscp::name` — RSCP → RSCP
- 18220: `component::huawei_lte::entity::sensor::rsrp::name` — RSRP → RSRP
- 18221: `component::huawei_lte::entity::sensor::rsrq::name` — RSRQ → RSRQ
- 18222: `component::huawei_lte::entity::sensor::rssi::name` — RSSI → RSSI
- 18223: `component::huawei_lte::entity::sensor::secondary_dns_server::name` — Secondary DNS server → Sekundär DNS-server
- 18224: `component::huawei_lte::entity::sensor::secondary_ipv6_dns_server::name` — Secondary IPv6 DNS server → Sekundär IPv6 DNS-server
- 18225: `component::huawei_lte::entity::sensor::sinr::name` — SINR → SINR
- 18226: `component::huawei_lte::entity::sensor::sms_capacity_device::name` — SMS capacity (device) → SMS-kapacitet (enhet)
- 18227: `component::huawei_lte::entity::sensor::sms_capacity_sim::name` — SMS capacity (SIM) → SMS-kapacitet (SIM)
- 18228: `component::huawei_lte::entity::sensor::sms_deleted_device::name` — SMS deleted (device) → Raderade SMS (enhet)
- 18229: `component::huawei_lte::entity::sensor::sms_drafts_device::name` — SMS drafts (device) → SMS-utkast (enhet)
- 18230: `component::huawei_lte::entity::sensor::sms_drafts_sim::name` — SMS drafts (SIM) → SMS-utkast (SIM)
- 18231: `component::huawei_lte::entity::sensor::sms_inbox_device::name` — SMS inbox (device) → SMS-inkorg (enhet)
- 18232: `component::huawei_lte::entity::sensor::sms_inbox_sim::name` — SMS inbox (SIM) → SMS-inkorg (SIM)
- 18233: `component::huawei_lte::entity::sensor::sms_messages_sim::name` — SMS messages (SIM) → SMS-meddelanden (SIM)
- 18234: `component::huawei_lte::entity::sensor::sms_outbox_device::name` — SMS outbox (device) → SMS-utkorg (enhet)
- 18235: `component::huawei_lte::entity::sensor::sms_outbox_sim::name` — SMS outbox (SIM) → SMS-utkorg (SIM)
- 18236: `component::huawei_lte::entity::sensor::sms_unread::name` — SMS unread → Olästa SMS
- 18237: `component::huawei_lte::entity::sensor::sms_unread_device::name` — SMS unread (device) → Olästa SMS (enhet)
- 18238: `component::huawei_lte::entity::sensor::sms_unread_sim::name` — SMS unread (SIM) → Olästa SMS (SIM)
- 18239: `component::huawei_lte::entity::sensor::tac::name` — TAC → TAC
- 18240: `component::huawei_lte::entity::sensor::tdd::name` — TDD → TDD
- 18241: `component::huawei_lte::entity::sensor::total_connected_duration::name` — Total connected duration → Total anslutningstid
- 18242: `component::huawei_lte::entity::sensor::total_download::name` — Total download → Nedladdad datamängd totalt
- 18243: `component::huawei_lte::entity::sensor::total_upload::name` — Total upload → Uppladdad datamängd totalt
- 18244: `component::huawei_lte::entity::sensor::transmission_mode::name` — Transmission mode → Överföringsläge
- 18245: `component::huawei_lte::entity::sensor::transmit_power::name` — Transmit power → Sändningseffekt
- 18246: `component::huawei_lte::entity::sensor::uplink_bandwidth::name` — Uplink bandwidth → Bandbredd för upplänken
- 18247: `component::huawei_lte::entity::sensor::uplink_frequency::name` — Uplink frequency → Upplänksfrekvens
- 18248: `component::huawei_lte::entity::sensor::uplink_mcs::name` — Uplink MCS → MCS för upplänken
- 18249: `component::huawei_lte::entity::sensor::uptime::name` — Uptime → Drifttid
- 18250: `component::huawei_lte::entity::sensor::wan_ip_address::name` — WAN IP address → WAN IP-adress
- 18251: `component::huawei_lte::entity::sensor::wan_ipv6_address::name` — WAN IPv6 address → WAN IPv6-adress
- 18252: `component::huawei_lte::entity::sensor::wifi_clients_connected::name` — Wi-Fi clients connected → Anslutna Wi-Fi-klienter
- 18253: `component::huawei_lte::entity::switch::mobile_data::name` — Mobile data → Mobildata
- 18254: `component::huawei_lte::entity::switch::wifi_guest_network::name` — Wi-Fi guest network → Wi-Fi-gästnätverk
- 18255: `component::radarr::entity::sensor::queue::name` — Queue → Kö
- 18256: `component::hue::entity::sensor::zigbee_connectivity::name` — Zigbee connectivity → Zigbee-anslutning
- 18257: `component::hue::entity::switch::light_sensor_enabled::name` — Light sensor enabled → Ljussensor aktiverad
- 18258: `component::hue::entity::switch::motion_sensor_enabled::name` — Motion sensor enabled → Rörelsesensor aktiverad
- 18259: `component::vulcan::entity::calendar::calendar::name` — Calendar → Kalender
- 18260: `component::zha::issues::inconsistent_network_settings::fix_flow::step::init::description` — Your Zigbee adapter's network settings are inconsistent with the most recent network backup. This usually happens if another Zigbee integration (e.g. Zigbee2MQTT or deCONZ) has overwritten them.

{diff}

If you did not intentionally change your network settings, restore from the most recent backup: your devices will not work otherwise. → Din Zigbee-adapters nätverksinställningar stämmer inte överens med den senaste säkerhetskopian av nätverket. Detta händer vanligtvis om en annan Zigbee-integration (t.ex. Zigbee2MQTT eller deCONZ) har skrivit över inställningarna.

{diff}

Om du inte avsiktligt har ändrat dina nätverksinställningar, återställ från den senaste säkerhetskopian: dina enheter kommer inte att fungera annars.
- 18261: `component::zha::issues::inconsistent_network_settings::fix_flow::step::init::menu_options::restore_old_settings` — Restore backup (recommended) → Återställ säkerhetskopia (rekommenderas)
- 18262: `component::zha::issues::inconsistent_network_settings::fix_flow::step::init::menu_options::use_new_settings` — Keep the new settings → Behåll de nya inställningarna
- 18263: `component::zha::issues::inconsistent_network_settings::fix_flow::step::init::title` — Zigbee network settings have changed → Inställningarna för Zigbee-nätverket har ändrats
- 18264: `component::zha::issues::inconsistent_network_settings::title` — Zigbee network settings have changed → Inställningarna för Zigbee-nätverket har ändrats
- 18265: `component::philips_js::options::step::init::data_description::allow_notify` — Allow the usage of data notification service on TV instead of periodic polling. This allows faster reaction to state changes on the TV, however, some TV's will stop responding with this activated due to firmware bugs. → Tillåt användning av dataaviseringstjänst på TV:n istället för periodisk pollning. Detta möjliggör kortare reaktionstid när TV:n ändrar tillstånd. Denna funktion kan dock göra att vissa TV-apparater slutar svara på grund av buggar i deras inbyggda programvara.
- 18266: `component::minecraft_server::entity::sensor::edition::name` — Edition → Utgåva
- 18267: `component::minecraft_server::entity::sensor::game_mode::name` — Game mode → Spelläge
- 18268: `component::minecraft_server::entity::sensor::map_name::name` — Map name → Kartans namn
- 18269: `component::sun::entity::sensor::solar_rising::name` — Solar rising → Stigande sol
- 18270: `component::google_travel_time::options::step::init::data::traffic_model` — Traffic model → Trafikmodell
- 18271: `component::google_travel_time::selector::avoid::options::ferries` — Ferries → Färjor
- 18272: `component::google_travel_time::selector::avoid::options::highways` — Highways → Motorvägar
- 18273: `component::google_travel_time::selector::avoid::options::indoor` — Indoor → Inomhus
- 18274: `component::google_travel_time::selector::avoid::options::none` — Avoid nothing → Undvik ingenting
- 18275: `component::google_travel_time::selector::avoid::options::tolls` — Tolls → Vägtullar
- 18276: `component::google_travel_time::selector::mode::options::bicycling` — Bicycling → Cykel
- 18277: `component::google_travel_time::selector::mode::options::driving` — Driving → Med bil
