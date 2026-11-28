# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 472** en tidigare granskning utan efterföljande ändring. **370** poster har förnyad granskning; **468** återstår. Senaste batchen granskade 24 poster och synkade ett inaktuellt delat KNX-referensmål via API. Nästa nyckel-ID: **930876633**. Se [senaste batchrapport](2026-11-28-reviewed-live-delta-929930015-930876629.md) och [fullständig kö](2026-11-28-live-change-pending.md).

## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Äldre export |
|---:|---|---|---|---|
| 929930015 | `component::knx::triggers::telegram::fields::destination::description` | The trigger will listen to telegrams sent or received on these group addresses. If no address is selected, the trigger will fire for every group address. | Utlösaren lyssnar efter telegram som skickas till eller tas emot via de här gruppadresserna. Om ingen adress väljs utlöses den för alla gruppadresser. | Utlösaren kommer att lyssna på telegram som skickas eller tas emot på dessa gruppadresser. Om ingen adress väljs, aktiveras utlösaren för alla gruppadresser. |
| 929930027 | `component::knx::triggers::telegram::fields::type::description` | KNX datapoint type used to decode the telegram payload, for example "9.001" or "temperature". If omitted, the datapoint type from the ETS project is used, when available. | KNX-datapunkttypen används för att avkoda telegrammets nyttolast, till exempel ”9.001” eller ”temperature”. Om fältet utelämnas används datapunkttypen från ETS-projektet, om sådan finns. | KNX-datapunktstyp som används för att avkoda telegrammets nyttolast, till exempel ”9.001” eller ”temperature”. Om detta utelämnas används datapunktstypen från ETS-projektet, om sådan finns tillgänglig. |
| 929930029 | `component::knx::triggers::telegram::name` | KNX telegram received or sent | Mottaget eller skickat KNX-telegram | KNX-telegram mottaget eller skickat |
| 929976987 | `component::flow_it::entity::switch::flow_in::name` | Air intake | Tilluft | Luftintag |
| 929976988 | `component::flow_it::entity::switch::flow_out::name` | Air exhaust | Frånluft | Luftutsläpp |
| 929983246 | `component::victron_gx::entity::sensor::platform_venus_firmware_progress::name` | Firmware update progress | Förlopp för uppdatering av fast programvara | Förlopp för firmwareuppdatering |
| 929983247 | `component::victron_gx::entity::sensor::platform_venus_firmware_state::name` | Firmware update state | Status för uppdatering av fast programvara | Status för firmwareuppdatering |
| 929983249 | `component::victron_gx::entity::sensor::platform_venus_firmware_state::state::downloading_and_installing` | Downloading and installing | Laddar ned och installerar | Nedladdning och installation |
| 929983253 | `component::victron_gx::entity::sensor::platform_venus_firmware_state::state::rebooting` | Rebooting | Startar om | Omstart |
| 929983254 | `component::victron_gx::entity::sensor::platform_venus_firmware_state::state::update_file_not_found` | Update file not found | Uppdateringsfilen hittades inte | Uppdateringsfil hittades inte |
| 930806177 | `component::weheat::entity::sensor::cooling_blocked_by::name` | Cooling blocked by | Orsak till att kylning blockeras | Kylning blockeras av |
| 930806181 | `component::weheat::entity::sensor::cooling_blocked_by::state::dtc` | Cooling fault active | Aktivt kylfel | Kylfel är aktivt |
| 930806182 | `component::weheat::entity::sensor::cooling_blocked_by::state::exponential_backoff` | Waiting for restart delay | Väntar på att fördröjningen före omstart ska löpa ut | Väntar på fördröjning före omstart |
| 930806183 | `component::weheat::entity::sensor::cooling_blocked_by::state::heat_cool_delay` | Waiting for heating to cooling delay | Väntar på att spärrtiden mellan uppvärmning och kylning ska löpa ut | Väntar på fördröjning mellan värme och kyla |
| 930806188 | `component::weheat::entity::sensor::cooling_blocked_by::state::water_temperature` | Water not warmer than cooling curve | Vattentemperaturen ligger inte över kylkurvan | Vattnet är inte varmare än kylkurvan |
| 930806190 | `component::weheat::entity::sensor::cooling_conditions_met::name` | Cooling conditions met | Villkor för kylning uppfyllda | Kylvillkor uppfyllda |
| 930806197 | `component::weheat::entity::sensor::cooling_pause_reason::state::outside_colder_than_water_temperature` | Outside colder than water | Utomhustemperaturen är lägre än vattentemperaturen | Det är kallare ute än vattentemperaturen |
| 930806202 | `component::weheat::entity::sensor::cooling_state::name` | Cooling state | Kylstatus | Kylningsstatus |
| 930806208 | `component::weheat::entity::sensor::cooling_state::state::standby_run_cp` | Standby, pump running | Viloläge, pumpen går | Vänteläge, pumpen går |
| 930806223 | `component::weheat::entity::sensor::cooling_wait_until::name` | Cooling wait until | Kylning tillgänglig från | Kylning väntar till |
| 930806224 | `component::weheat::entity::sensor::last_cooling_time::name` | Last cooling | Tidpunkt för senaste kylning | Senaste kylning |
| 930876623 | `component::neopool::entity::binary_sensor::hidro_chlorine_shock_mode::name` | Hydrolysis chlorine shock mode (boost) | Hydrolysens klorchockläge (boost) | Klorchockläge för hydrolys (boost) |
| 930876627 | `component::neopool::entity::binary_sensor::ion_low::name` | Ionizer production problem | Problem med jonisatorns produktion | Problem med joniseringsproduktion |
| 930876629 | `component::neopool::entity::binary_sensor::ion_program_time_exceeded::name` | Ionizer program time exceeded | Tidsgränsen för joniseringsprogrammet har överskridits | Joniseringsprogrammets tid överskriden |
| 930876633 | `component::neopool::entity::binary_sensor::ph_module_control_status::name` | pH flow detection control | Styrstatus för pH-flödesdetektering | pH-flödesdetekteringskontroll |
| 930877580 | `component::color_extractor::exceptions::path_not_allowed::message` | Path {file_path} is not allowed, add it to allowlist_external_dirs. | Sökvägen {file_path} är inte tillåten. Lägg till den i listan allowlist_external_dirs. | Sökvägen {file_path} är inte tillåten. Lägg till den i allowlist_external_dirs. |
| 930877582 | `component::color_extractor::exceptions::url_not_allowed::message` | URL {url} is not allowed, add it to allowlist_external_urls. | Webbadressen {url} är inte tillåten. Lägg till den i listan allowlist_external_urls. | URL:en {url} är inte tillåten. Lägg till den i allowlist_external_urls. |
| 930877689 | `component::weheat::entity::binary_sensor::cooling_start_condition_contact_not_blocked::name` | Cooling contact not blocking | Extern kontakt blockerar inte kylningen | Kylkontakten blockerar inte |
| 930877690 | `component::weheat::entity::binary_sensor::cooling_start_condition_control_method::name` | Cooling allowed by control method | Styrmetoden tillåter kylning | Kylning tillåts av styrmetoden |
| 930877693 | `component::weheat::entity::binary_sensor::cooling_start_condition_exponential_backoff::name` | No cooling back-off waiting time | Ingen väntetid före omstart av kylningen | Ingen väntetid för nedtrappning av kylning |
