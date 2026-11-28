# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77,619** Core-nycklar med svensk/engelsk text (77,621 segment). Av **3,310** poster som skiljer sig från föregående snapshot matchar **2,483** fortfarande en tidigare dokumenterad nyckel, källtext och svensk text med gransknings-/readback-status. **187** poster har förnyad granskning; **640** återstår. Den här omgången sparade och API-läste tillbaka 20 korrigeringar, varav tio retroaktiva delade Victron-mål. Nästa nyckel-ID: **828725895**. Samtliga liveändringar finns i JSON-filen bredvid, sorterade efter Lokalise-nyckel-ID.

## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Äldre export |
|---:|---|---|---|---|
| 828725895 | `component::victron_gx::entity::sensor::battery_min_voltage_cell_id::name` | Minimum voltage cell ID | ID för cellen med lägst spänning | Lägsta spänning cell-ID |
| 828725901 | `component::victron_gx::entity::sensor::battery_nr_modules_offline::name` | Number of modules offline | Antal moduler som inte är anslutna | Antal moduler offline |
| 828725903 | `component::victron_gx::entity::sensor::battery_nr_modules_online::name` | Number of modules online | Antal anslutna moduler | Antal moduler online |
| 828725906 | `component::victron_gx::entity::sensor::battery_soc::name` | Charge | Laddningsnivå | Laddning |
| 828725917 | `component::victron_gx::entity::sensor::charger_dc_current::name` | DC output current | DC-utgångsström | DC-utgång ström |
| 828725918 | `component::victron_gx::entity::sensor::charger_dc_voltage::name` | DC output voltage | DC-utgångsspänning | DC-utgång spänning |
| 828725921 | `component::victron_gx::entity::sensor::charger_error_code::state::bms_connection_lost` | BMS connection lost | Anslutningen till BMS har brutits | BMS-anslutningen förlorad |
| 828725922 | `component::victron_gx::entity::sensor::charger_error_code::state::bulk_time_limit_exceeded` | Bulk time limit exceeded | Tidsgränsen för bulkladdning har överskridits | Tidsgränsen för bulköverföring har överskridits |
| 828725923 | `component::victron_gx::entity::sensor::charger_error_code::state::charger_current_reversed` | Charger current reversed | Omvänt strömflöde genom laddaren | Laddström omvänd |
| 828725924 | `component::victron_gx::entity::sensor::charger_error_code::state::charger_over_current` | Charger over current | Överström i laddaren | Laddare överström |
| 828725926 | `component::victron_gx::entity::sensor::charger_error_code::state::converter_issue` | Converter issue | Problem med omvandlaren | Problem med konverterare |
| 828725928 | `component::victron_gx::entity::sensor::charger_error_code::state::factory_calibration_data_lost` | Factory calibration data lost | Fabrikens kalibreringsdata har gått förlorade | Fabriksinställningarna har gått förlorade |
| 828725930 | `component::victron_gx::entity::sensor::charger_error_code::state::input_shutdown_battery_voltage_too_high` | Input shutdown (battery voltage too high) | Ingången stängdes av eftersom batterispänningen är för hög | Ingångsavstängning (överspänning i batteri) |
| 828725931 | `component::victron_gx::entity::sensor::charger_error_code::state::input_shutdown_reverse_current` | Input shutdown (reverse current) | Ingången stängdes av på grund av omvänt strömflöde | Ingångsavstängning (omvänd ström) |
| 828725934 | `component::victron_gx::entity::sensor::charger_error_code::state::lost_communication_with_device` | Lost communication with device | Kommunikationen med enheten har brutits | Förlorade kommunikation med enheten |
| 828725937 | `component::victron_gx::entity::sensor::charger_error_code::state::synchronized_charging_config_issue` | Synchronized charging config issue | Problem med konfigurationen för synkroniserad laddning | Problem med konfiguration av synkroniserad laddning |
| 828725938 | `component::victron_gx::entity::sensor::charger_error_code::state::terminals_overheated` | Terminals overheated | Anslutningarna är överhettade | Terminaler överhettade |
| 828725948 | `component::victron_gx::entity::sensor::charger_state::state::equalize` | Equalize | Utjämningsladdning | Utjämna |
| 828725951 | `component::victron_gx::entity::sensor::charger_state::state::float` | Float | Underhållsladdning | Flytande |
| 828725952 | `component::victron_gx::entity::sensor::charger_state::state::inverting` | Inverting | Växelriktning | Växelriktar |
| 828725953 | `component::victron_gx::entity::sensor::charger_state::state::low_power` | Low power | Låg effekt | Låg ström |
| 828725958 | `component::victron_gx::entity::sensor::charger_state::state::recharging` | Recharging | Återladdar | Uppladdar |
| 828725977 | `component::victron_gx::entity::sensor::dcdc_state::state::equalize` | Equalize | Utjämningsladdning | Utjämna |
| 831003718 | `component::lunatone::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. |
| 832433445 | `component::unifi_discovery::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. |
| 836231067 | `component::kiosker::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. |
| 836276599 | `component::duco::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. |
| 836505138 | `component::victron_gx::common::bms_connection_lost` | BMS connection lost | Anslutningen till BMS har brutits | BMS-anslutningen förlorad |
| 836505140 | `component::victron_gx::common::bulk_time_limit_exceeded` | Bulk time limit exceeded | Tidsgränsen för bulkladdning har överskridits | Tidsgränsen för bulköverföring har överskridits |
| 836505141 | `component::victron_gx::common::charger_current_reversed` | Charger current reversed | Omvänt strömflöde genom laddaren | Laddström omvänd |
