# HA Core – 120 radgranskningar i batch 0340

Datum: 2026-12-02. Källrevision: `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`. Granskningen omfattar nästa 120 nycklar utan tidigare radspår enligt den strikta täckningskontrollen. Alla 120 hämtades från Lokalise live och matchades mot aktuell Core-källtext, inklusive referensupplösning.

113 befintliga texter behölls; 7 rättelser sparades via API och återlästes. Inga tomma mål, pluralnycklar, `is_unverified=true` eller platshållarmismatchar. `is_reviewed`-flaggan kan inte sättas med den tillgängliga API-behörigheten (tidigare 403).

## Radgranskning

| Fullständig nyckel | Befintlig text | Granskat resultat | Förslag | Kommentar |
|---|---|---|---|---|
| component::bitvis::entity::sensor::power_reactive_export::name | Reaktiv effektexport | Reaktiv effektexport | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bitvis::entity::sensor::power_reactive_import::name | Reaktiv effektimport | Reaktiv effektimport | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bitvis::entity::sensor::power_reactive_phase_export::name | Reaktiv effektexport {phase} | Reaktiv effektexport {phase} | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bitvis::entity::sensor::power_reactive_phase_import::name | Reaktiv effektimport {phase} | Reaktiv effektimport {phase} | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bitvis::entity::sensor::wifi_rssi::name | Wi-Fi-signalstyrka | Wi-Fi-signalstyrka | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::entity::sensor::fill_level::name | Fyllnadsnivå | Fyllnadsnivå | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::entity::sensor::gauge_pressure::name | Manometertryck | Manometertryck | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::entity::sensor::liquid_height::name | Vätskenivå | Vätskenivå | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::entity::sensor::volume::name | Volym | Volym | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::issues::probe_not_configured::description | Sensorn {sensor_name} i {device_name} rapporterar att dess givare inte är konfigurerad och därför inte ger några mätvärden.<br><br>Gå till enhetens inställningar i wBox-appen och konfigurera givaren eller sensorn. När den är konfigurerad börjar sensorn åter ge mätvärden och problemet försvinner automatiskt. | Sensorn {sensor_name} i {device_name} rapporterar att dess givare inte är konfigurerad och därför inte ger några mätvärden.<br><br>Gå till enhetens inställningar i wBox-appen och konfigurera givaren eller sensorn. När den är konfigurerad börjar sensorn åter ge mätvärden och problemet försvinner automatiskt. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blebox::issues::probe_not_configured::title | {device_name}: givaren {sensor_name} är inte konfigurerad | {device_name}: givaren {sensor_name} är inte konfigurerad | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::blink::exceptions::migration_reauth_required::message | Det går inte att migrera konfigurationsposten från version {version}. Ny autentisering krävs | Det går inte att migrera konfigurationsposten från version {version}. Ny autentisering krävs | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetooth::exceptions::adapter_not_found::message | Bluetooth-adapter med adressen {address} hittades inte | Bluetooth-adapter med adressen {address} hittades inte | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::abort::already_configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::error::cannot_connect | Det gick inte att ansluta | Det gick inte att ansluta | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::error::invalid_serial | Enheten svarade men rapporterade inget serienummer, vilket behövs för att identifiera den. | Enheten svarade men rapporterade inget serienummer, vilket behövs för att identifiera den. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::error::unknown | Oväntat fel | Oväntat fel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data::host | Värd | Värd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data::port | Port | Port | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data::unit_id | Enhets-ID | Enhets-ID | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data_description::host | Värdnamnet eller IP-adressen till din BLUETTI-kraftstation. | Värdnamnet eller IP-adressen till din BLUETTI-kraftstation. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data_description::port | TCP-porten som enheten lyssnar på för Modbus-begäranden. Standardvärdet för BLUETTI är 502. | TCP-porten som enheten lyssnar på för Modbus-begäranden. Standardvärdet för BLUETTI är 502. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::data_description::unit_id | Modbus-enhets-ID:t för kraftstationen. Standardvärdet för BLUETTI är 1. | Modbus-enhets-ID:t för kraftstationen. Standardvärdet för BLUETTI är 1. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::config::step::user::description | Anslut till din BLUETTI-kraftstation via Modbus för att övervaka den lokalt. | Anslut till din BLUETTI-kraftstation via Modbus för att övervaka den lokalt. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::ac_output_voltage::name | Utgående växelspänning | Utgående växelspänning | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::cell_count::name | Antal celler | Antal celler | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::dc_pv_input_count::name | Antal likströmsingångar från solpaneler | Antal likströmsingångar från solpaneler | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_count::name | Antal växelriktare | Antal växelriktare | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_current::name | Växelriktarström | Växelriktarström | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_status::name | Växelriktarstatus | Växelriktarstatus | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_status::state::inverter_fault | Fel | Fel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_status::state::stop | Stoppad | Stoppad | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::inverter_voltage::name | Växelriktarspänning | Växelriktarspänning | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::pv_input_type::state::adapter | Adapter | Adapter | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::pv_input_type::state::car | Bil | Bil | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::pv_input_type::state::other | Övrigt | Övrigt | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::pv_input_type::state::reserve | Reserverad | Reserverad | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::temperature_sensor_count::name | Antal temperatursensorer | Antal temperatursensorer | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::entity::sensor::total_inverter_power::name | Sammanlagd växelriktareffekt | Sammanlagd växelriktareffekt | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::exceptions::link_settings_in_use::message | Enheten kan inte konfigureras med dessa anslutningsinställningar: {error} | Enheten kan inte konfigureras med dessa anslutningsinställningar: {error} | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bluetti_modbus::exceptions::wrong_device::message | Enheten på den här adressen skiljer sig från den enhet som den här posten konfigurerades för. | Enheten på den här adressen skiljer sig från den enhet som den här posten konfigurerades för. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bond::config::abort::wrong_device | Åtkomsttoken hör till en annan Bond-enhet än den konfigurerade. | Åtkomsttoken hör till en annan Bond-enhet än den konfigurerade. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bond::config::step::reauth_confirm::data::access_token | Åtkomsttoken | Åtkomsttoken | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bond::config::step::reauth_confirm::description | Åtkomsttoken för Bond-enheten på {host} är inte längre giltig. Ange den nya åtkomsttoken. | Åtkomsttoken för Bond-enheten på {host} är inte längre giltig. Ange den nya åtkomsttoken. | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bond::config::step::reauth_confirm::title | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::device::intrusion_system::name | Larmsystem | Larmsystem | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::button::smoke_test::name | Starta självtest | Starta självtest | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::idle_off | Vänteläge | Vänteläge | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::intrusion_alarm | Intrångslarm | Intrångslarm | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::intrusion_alarm_off_requested | Avstängning av intrångslarm begärd | Avstängning av intrångslarm begärd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::intrusion_alarm_on_requested | Aktivering av intrångslarm begärd | Aktivering av intrångslarm begärd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::primary_alarm | Primärt larm | Primärt larm | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::event::smoke_detector_alarm::state_attributes::event_type::state::secondary_alarm | Sekundärt larm | Sekundärt larm | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::number::energy_saving_enter_duration::name | Tid tills energisparläge aktiveras | Tid tills energisparläge aktiveras | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::number::energy_saving_power_threshold::name | Effekttröskel för energisparläge | Effekttröskel för energisparläge | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::number::impulse_length::name | Pulsbredd | Pulsbredd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::number::offset::name | Temperaturförskjutning | Temperaturförskjutning | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::display_direction::name | Bildskärmsorientering | Bildskärmsorientering | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::display_direction::state::normal | Normal | Normal | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::display_direction::state::reversed | Roterad 180° | Roterad 180° | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::displayed_temperature::name | Visad temperatur | Visad temperatur | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::displayed_temperature::state::measured | Uppmätt | Uppmätt | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::displayed_temperature::state::setpoint | Inställd temperatur | Inställd temperatur | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::name | Värmartyp | Värmartyp | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::convector_active | Aktiv konvektor (med fläkt) | Aktiv konvektor (med fläkt) | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::convector_passive | Passiv konvektor (utan fläkt) | Passiv konvektor (utan fläkt) | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::floor_heating | Golvvärme | Golvvärme | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::floor_heating_low_energy | Energisnål golvvärme | Energisnål golvvärme | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::radiator | Radiator | Radiator | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::heater_type::state::volt_free_heating | Centralvärme | Centralvärme | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::motion_sensitivity::name | Rörelsekänslighet | Rörelsekänslighet | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::motion_sensitivity::state::high | Hög | Hög | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::motion_sensitivity::state::low | Låg | Låg | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::motion_sensitivity::state::middle | Medel | Medel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::siren_sound_level::name | Sirenvolym | Sirenljudnivå | Sirenljudnivå | Värdet är ljudnivån på sirenen; Sirenvolym är oidiomatiskt. |
| component::bosch_shc::entity::select::siren_sound_level::state::high | Hög | Hög | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::siren_sound_level::state::medium | Medel | Medel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::smoke_sensitivity::name | Rökkänslighet | Rökkänslighet | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::smoke_sensitivity::state::high | Hög | Hög | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::smoke_sensitivity::state::low | Låg | Låg | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::smoke_sensitivity::state::middle | Medel | Medel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::state_after_power_outage::name | Tillstånd efter strömavbrott | Tillstånd efter strömavbrott | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::state_after_power_outage::state::last_state | Senaste tillstånd | Senaste tillstånd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::state_after_power_outage::state::off | Av | Av | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::state_after_power_outage::state::on | På | På | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::switch_type::name | Brytartyp | Brytartyp | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::switch_type::state::no_switch | Ingen brytare | Ingen brytare | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::switch_type::state::none | Ingen | Ingen | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::switch_type::state::pushbutton | Tryckknapp | Tryckknapp | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::switch_type::state::switch | Vippbrytare | Vippbrytare | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::name | Sensoranslutning | Sensoranslutning | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::state::floor_sensor_connected | Golvgivare ansluten | Golvgivare ansluten | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::state::floor_sensor_displayed | Kabeltemperaturgivare (utan reglering) | Kabeltemperaturgivare (utan reglering) | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::state::floor_sensor_displayed_and_used_for_regulation | Kabeltemperaturgivare (med reglering) | Kabeltemperaturgivare (med reglering) | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::state::floor_sensor_used_for_regulation | Golvsensor som används för reglering | Golvgivare som används för reglering | Golvgivare som används för reglering | Samordnar svensk term med intilliggande golvgivartexter. |
| component::bosch_shc::entity::select::terminal_type::state::not_connected | Ej använd | Ej använd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::terminal_type::state::outdoor_sensor_connected | Sensor för utomhustemperatur | Utomhustemperaturgivare | Utomhustemperaturgivare | Kompakt svensk sammansättning för givartypen. |
| component::bosch_shc::entity::select::terminal_type::state::volt_free_sensor_connected | Spänningsfri sensor ansluten | Potentialfri givare ansluten | Potentialfri givare ansluten | Samordnar sensor/givare och potentialfri kontakt i samma anslutningsval. |
| component::bosch_shc::entity::select::terminal_type::state::volt_free_sensor_connected_and_used_for_operation | Potentialfri kontakt | Potentialfri kontakt | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::valve_type::name | Ventiltyp | Ventiltyp | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::valve_type::state::normally_close | Normalt stängd | Normalt stängd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::valve_type::state::normally_open | Normalt öppen | Normalt öppen | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::vibration_sensitivity::name | Vibrationskänslighet | Vibrationskänslighet | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::vibration_sensitivity::state::high | Hög | Hög | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::vibration_sensitivity::state::low | Låg | Låg | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::vibration_sensitivity::state::medium | Medel | Medel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::select::vibration_sensitivity::state::very_high | Väldigt hög | Mycket hög | Mycket hög | Naturligare standardterm för känslighetsnivå. |
| component::bosch_shc::entity::select::vibration_sensitivity::state::very_low | Väldigt låg | Mycket låg | Mycket låg | Naturligare standardterm för känslighetsnivå. |
| component::bosch_shc::entity::sensor::open_windows_doors::name | Öppna dörrar och fönster | Antal öppna dörrar och fönster | Antal öppna dörrar och fönster | Källkoden visar att sensorn returnerar ett numeriskt antal öppningar, inte en lista eller uppmaning. |
| component::bosch_shc::entity::sensor::valve_tappet_state::name | Ventilmotorstatus | Ventilmotorstatus | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::error | Fel | Fel | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::fix_motor_logic_in_progress | Korrigering av motorlogik pågår | Korrigering av motorlogik pågår | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::fix_motor_logic_requested | Korrigering av motorlogik begärd | Korrigering av motorlogik begärd | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::fix_motor_logic_successful | Korrigering av motorlogik lyckades | Korrigering av motorlogik lyckades | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::in_start_position | I startposition | I startposition | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::no_motor_error | Fel: ingen motor upptäcktes | Fel: ingen motor upptäcktes | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::no_valve_body_error | Fel: inget ventilhus upptäcktes | Fel: inget ventilhus upptäcktes | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::not_available | Inte tillgänglig | Inte tillgänglig | — | Befintlig svenska bedömdes korrekt mot källtext och sammanhang. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::range_too_big | Intervallet är för stort | Intervallet är för stort | — | OSÄKERT: Översättningen följer den korta källtexten, men exakt vilket ventil-/ställdonintervall avses kräver kontroll mot Bosch-dokumentation. |
| component::bosch_shc::entity::sensor::valve_tappet_state::state::range_too_small | Intervallet är för litet | Intervallet är för litet | — | OSÄKERT: Översättningen följer den korta källtexten, men exakt vilket ventil-/ställdonintervall avses kräver kontroll mot Bosch-dokumentation. |

## Osäkra referens-/facktermer

- Bosch `Range too big` och `Range too small` behölls som `Intervallet är för stort` respektive `Intervallet är för litet`. Källan placerar dem under ventilmotorns status, men beskriver inte vilket mätintervall som avses; kontrollera Bosch-dokumentation innan en mer specifik term väljs.

## Kontroller

- `svlang skrivregler`: inga skrivregelfel i målen.
- `hunspell-sv`: träffarna var produktnamn, förkortningar, enhetssymboler och tekniska facktermer; de bedömdes manuellt mot sammanhanget.
- Termbankens svenska FOSS-termer och Home Assistant-TMX användes som stöd; etablerad HA-terminologi, källfunktion och referensmål vägde tyngst.
- Alla API-mål hade `is_unverified=false`; Lokalise-flaggan `is_reviewed` saknar behörighet.
- `live-readback.json` innehåller fullständig live-käll- och måltext. API-sparningen och efterföljande GET finns i `changes-readback.json`.
