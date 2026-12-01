# Home Assistant Core – radgranskning 77 747–77 866

- Granskade indexrader: 120; 5 med fullständig tidigare rapport kontrollerades mot aktuell källa och livevärde och lämnades utan dubbelarbete.
- Källrevision: `8c163ad0e1c52436cdd7f31bee4b27dbc54c786b` (`origin/dev`).
- Lokalise: 39 ändringar i intervallet samt 8 retroaktiva ägarposter; samtliga 47 värden lästes tillbaka.
- Källupplösning: 120/120 engelska källor matchar efter att 34 strängreferenser lösts till 33 liveägare.
- QA: inga pluralposter; 0 platshållaravvikelser; alla mål är icke-tomma och `is_unverified=false`.
- TMX: samma 47 ändringar/retroaktiva ägare skrivs in i kanoniskt HA-minne.

## Rader

### 77747 · `component::miele::entity::sensor::charcoal_filter_saturation::name`
- Källtext: Charcoal filter saturation
- Källfil: `homeassistant/components/miele/strings.json`; direkt källa.
- Befintlig svenska: Mättnad av kolfilter
- Förslag och Lokalise-återläsning: Mättnadsgrad för kolfiltret
- Motivering: Anger tydligt att värdet avser filtrets mättnadsgrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77748 · `component::miele::entity::sensor::grease_filter_saturation::name`
- Källtext: Grease filter saturation
- Källfil: `homeassistant/components/miele/strings.json`; direkt källa.
- Befintlig svenska: Mättnad av fettfilter
- Förslag och Lokalise-återläsning: Mättnadsgrad för fettfiltret
- Motivering: Anger tydligt att värdet avser filtrets mättnadsgrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77749 · `component::dwd_weather_warnings::exceptions::cannot_connect::message`
- Källtext: An error occurred while fetching data from DWD servers. Check whether the DWD servers are up and whether your region identifier or device tracker is valid.
- Källfil: `homeassistant/components/dwd_weather_warnings/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Ett fel uppstod vid hämtning av data från DWD-servrarna. Kontrollera om DWD-servrarna är igång och om din regionkod eller enhetsspårare är giltig.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77750 · `component::dwd_weather_warnings::exceptions::invalid_config::message`
- Källtext: The configuration is invalid. Either a region identifier or a device tracker is required.
- Källfil: `homeassistant/components/dwd_weather_warnings/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Konfigurationen är ogiltig. Antingen en regionidentifierare eller en enhetsspårare krävs.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77751 · `component::izone::config::abort::host_updated`
- Källtext: Updated the address of {title}.
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Adressen till {title} har uppdaterats.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77752 · `component::izone::config::error::invalid_host`
- Källtext: Invalid hostname or IP address
- Källfil: `homeassistant/components/izone/strings.json`; referens till `common::config_flow::error::invalid_host`.
- Granskad svenska, oförändrad: Ange ett giltigt värdnamn eller en giltig IP-adress.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77753 · `component::izone::config::error::ipv6_not_supported`
- Källtext: iZone Smart Hubs only support IPv4. Enter an IPv4 address or a hostname.
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: iZone Smart Hubs stöder endast IPv4. Ange en IPv4-adress eller ett värdnamn.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77754 · `component::izone::config::step::confirm_update_host::description`
- Källtext: Controller {controller_uid} ({title}) is already set up at {old_host}. Save {new_host} as its address?
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Befintlig svenska: Kontrollern {controller_uid} ({title}) är redan konfigurerad på {old_host}. Ska {new_host} sparas som dess adress?
- Förslag och Lokalise-återläsning: Styrenheten {controller_uid} ({title}) är redan konfigurerad med adressen {old_host}. Ska den nya adressen {new_host} sparas?
- Motivering: Använder etablerad svenska för controller och förtydligar att den nya adressen ska sparas.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77755 · `component::vesync::exceptions::command_failed::message`
- Källtext: Failed to send command to VeSync: {message}
- Källfil: `homeassistant/components/vesync/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Det gick inte att skicka kommandot till VeSync: {message}
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77756 · `component::vesync::exceptions::command_failed_no_response::message`
- Källtext: Failed to send command to VeSync, no response received
- Källfil: `homeassistant/components/vesync/strings.json`; direkt källa.
- Befintlig svenska: Det gick inte att skicka kommando till VeSync, inget svar mottogs
- Förslag och Lokalise-återläsning: Det gick inte att skicka kommandot till VeSync. Inget svar mottogs.
- Motivering: Rättar den saknade bestämda formen och gör felmeddelandet idiomatiskt.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77757 · `component::google_health::entity::sensor::average_heart_rate::name`
- Källtext: Average heart rate
- Källfil: `homeassistant/components/google_health/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Medelpuls
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77758 · `component::google_health::entity::sensor::heart_rate::name`
- Källtext: Heart rate
- Källfil: `homeassistant/components/google_health/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Puls
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77759 · `component::google_health::entity::sensor::maximum_heart_rate::name`
- Källtext: Maximum heart rate
- Källfil: `homeassistant/components/google_health/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Maxpuls
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77760 · `component::google_health::entity::sensor::minimum_heart_rate::name`
- Källtext: Minimum heart rate
- Källfil: `homeassistant/components/google_health/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Lägsta puls
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77761 · `component::fritz::entity::sensor::connection_type::name`
- Källtext: WAN access type
- Källfil: `homeassistant/components/fritz/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Typ av WAN-anslutning
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77762 · `component::miele::entity::sensor::program_id::state::seed_bread`
- Källtext: Seed bread
- Källfil: `homeassistant/components/miele/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Fröbröd
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77763 · `component::nina::config::step::reconfigure::data::_a_to_d`
- Källtext: City/county (A-D)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_a_to_d`.
- Granskad svenska, oförändrad: Kommun/län (A–D)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77764 · `component::nina::config::step::reconfigure::data::_e_to_h`
- Källtext: City/county (E-H)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_e_to_h`.
- Granskad svenska, oförändrad: Kommun/län (E–H)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77765 · `component::nina::config::step::reconfigure::data::_i_to_l`
- Källtext: City/county (I-L)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_i_to_l`.
- Granskad svenska, oförändrad: Kommun/län (I–L)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77766 · `component::nina::config::step::reconfigure::data::_m_to_q`
- Källtext: City/county (M-Q)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_m_to_q`.
- Granskad svenska, oförändrad: Kommun/län (M–Q)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77767 · `component::nina::config::step::reconfigure::data::_r_to_u`
- Källtext: City/county (R-U)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_r_to_u`.
- Granskad svenska, oförändrad: Kommun/län (R–U)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77768 · `component::nina::config::step::reconfigure::data::_v_to_z`
- Källtext: City/county (V-Z)
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data::_v_to_z`.
- Granskad svenska, oförändrad: Kommun/län (V–Z)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77769 · `component::nina::config::step::reconfigure::data_description::_a_to_d`
- Källtext: City/county (A-D) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_a_to_d`.
- Befintlig svenska: Stad/län (A–D) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (A–D) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_a_to_d`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77770 · `component::nina::config::step::reconfigure::data_description::_e_to_h`
- Källtext: City/county (E-H) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_e_to_h`.
- Befintlig svenska: Stad/län (E–H) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (E–H) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_e_to_h`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77771 · `component::nina::config::step::reconfigure::data_description::_i_to_l`
- Källtext: City/county (I-L) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_i_to_l`.
- Befintlig svenska: Stad/län (I–L) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (I–L) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_i_to_l`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77772 · `component::nina::config::step::reconfigure::data_description::_m_to_q`
- Källtext: City/county (M-Q) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_m_to_q`.
- Befintlig svenska: Stad/län (M–Q) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (M–Q) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_m_to_q`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77773 · `component::nina::config::step::reconfigure::data_description::_r_to_u`
- Källtext: City/county (R-U) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_r_to_u`.
- Befintlig svenska: Stad/län (R–U) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (R–U) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_r_to_u`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77774 · `component::nina::config::step::reconfigure::data_description::_v_to_z`
- Källtext: City/county (V-Z) to receive warnings for
- Källfil: `homeassistant/components/nina/strings.json`; referens till `component::nina::config::step::user::data_description::_v_to_z`.
- Befintlig svenska: Stad/län (V–Z) för varningar.
- Förslag och Lokalise-återläsning: Kommun/län (V–Z) som du vill få varningar för.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::nina::config::step::user::data_description::_v_to_z`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77775 · `component::nina::config::step::reconfigure::title`
- Källtext: Select city/county
- Källfil: `homeassistant/components/nina/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Välj kommun/län
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77776 · `component::engie_be::exceptions::remove_device_active_agreement::message`
- Källtext: This household still has an active agreement at ENGIE. To remove it, delete the ENGIE Belgium integration.
- Källfil: `homeassistant/components/engie_be/strings.json`; direkt källa.
- Befintlig svenska: Detta hushåll har fortfarande ett giltigt avtal hos ENGIE. För att ta bort det måste du radera integrationen med ENGIE Belgium.
- Förslag och Lokalise-återläsning: Hushållet har fortfarande ett aktivt avtal hos ENGIE. Ta bort ENGIE Belgium-integrationen för att ta bort enheten.
- Motivering: Skiljer ett aktivt avtal från ett giltigt avtal och återger borttagningskontexten från koden.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77777 · `component::engie_be::exceptions::remove_device_not_loaded::message`
- Källtext: ENGIE Belgium is not loaded. Try again once the integration is running.
- Källfil: `homeassistant/components/engie_be/strings.json`; direkt källa.
- Befintlig svenska: ENGIE Belgium har inte laddats. Försök igen när integrationen är igång.
- Förslag och Lokalise-återläsning: ENGIE Belgium-integrationen har inte lästs in. Försök igen när integrationen är igång.
- Motivering: Förtydligar att det är integrationen som inte är inläst.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77778 · `component::environment_canada::options::step::init::data_description::radar_layer`
- Källtext: Precipitation type shows rain, snow and mixed precipitation together. Rain and Snow show intensity, and offer more options on the next page.
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Nederbördstypen visar regn, snö och blandad nederbörd tillsammans. Regn och snö visar intensitet och erbjuder fler alternativ på nästa sida.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77779 · `component::environment_canada::options::step::radar::sections::image::data::radar_fps`
- Källtext: Loop frame rate
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Bildfrekvens för loop
- Förslag och Lokalise-återläsning: Bildfrekvens för radarslingan
- Motivering: Tydliggör att frekvensen avser Environment Canadas radarslinga.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77780 · `component::environment_canada::options::step::radar::sections::image::data::radar_interpolation`
- Källtext: Smooth radar image
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Jämn radarbild
- Förslag och Lokalise-återläsning: Jämna ut radarbilden
- Motivering: Återger booleska etiketten som en åtgärd.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77781 · `component::environment_canada::options::step::radar::sections::image::data_description::radar_fps`
- Källtext: Frame rate of the radar animation
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Bildfrekvens för radaranimationen
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77782 · `component::environment_canada::options::step::radar::sections::image::data_description::radar_interpolation`
- Källtext: Smooth the radar image instead of leaving it pixelated (uses more bandwidth)
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Jämna ut radarbilden istället för att lämna den pixlig (använder mer bandbredd)
- Förslag och Lokalise-återläsning: Jämna ut radarbilden i stället för att låta den vara pixlig (använder mer bandbredd).
- Motivering: Gör beskrivningen naturligare och behåller den uttryckliga bandbreddskonsekvensen.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77783 · `component::environment_canada::options::step::radar::sections::image::name`
- Källtext: Image
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Bild
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77784 · `component::environment_canada::options::step::radar::sections::map::data::radar_radius`
- Källtext: Map radius
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Kartans radie
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77785 · `component::environment_canada::options::step::radar::sections::map::data_description::radar_radius`
- Källtext: Radius of the radar map in kilometres
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Radarkartans radie i kilometer
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77786 · `component::environment_canada::options::step::radar::sections::map::name`
- Källtext: Map
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Karta
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77787 · `component::environment_canada::options::step::radar::sections::radar::data::radar_colors`
- Källtext: Colour scale
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Färgskala
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77788 · `component::environment_canada::options::step::radar::sections::radar::data::radar_legend`
- Källtext: Show legend
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Visa teckenförklaring
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77789 · `component::environment_canada::options::step::radar::sections::radar::data::radar_opacity`
- Källtext: Radar opacity
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Radaropacitet
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77790 · `component::environment_canada::options::step::radar::sections::radar::data_description::radar_colors`
- Källtext: Number of colours in the radar scale
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Antal färger på radarskalan
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77791 · `component::environment_canada::options::step::radar::sections::radar::data_description::radar_opacity`
- Källtext: Opacity of the radar layer overlay (0-100)
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Radarlagrets opacitet (0–100)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77792 · `component::environment_canada::options::step::radar::sections::radar::name`
- Källtext: Radar
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Radar
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77793 · `component::environment_canada::options::step::radar::sections::time::data::radar_duration`
- Källtext: Past minutes
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Senaste minuterna
- Förslag och Lokalise-återläsning: Minuter bakåt
- Motivering: Gör inmatningsriktningen tydlig.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77794 · `component::environment_canada::options::step::radar::sections::time::data::radar_future_minutes`
- Källtext: Future minutes
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Kommande minuterna
- Förslag och Lokalise-återläsning: Minuter framåt
- Motivering: Gör inmatningsriktningen tydlig.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77795 · `component::environment_canada::options::step::radar::sections::time::data::radar_timestamp`
- Källtext: Show timestamp
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Visa tidsstämpel
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77796 · `component::environment_canada::options::step::radar::sections::time::data_description::radar_duration`
- Källtext: How far back the radar animation goes, in minutes (0 for the full available history)
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Hur långt tillbaka i tiden radaranimationen sträcker sig, i minuter (0 för hela den tillgängliga historiken)
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77797 · `component::environment_canada::options::step::radar::sections::time::data_description::radar_future_minutes`
- Källtext: Extend the radar loop past now using Environment Canada's short-term forecast (nowcast) layer, in minutes (up to 72, the limit of the available data)
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Befintlig svenska: Förläng radarslingan bortom nuet med hjälp av Environment Canadas korttidsprognoslager (nowcast), i minuter (upp till 72, vilket är gränsen för tillgängliga data)
- Förslag och Lokalise-återläsning: Förläng radarslingan förbi nuet med hjälp av korttidsprognosen (nowcast) från Environment Canada. Ange antal minuter (högst 72, vilket är gränsen för tillgängliga data).
- Motivering: Gör det tydligt att värdet anges i minuter och behåller den officiella tjänstens namn och datagränsen.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77798 · `component::environment_canada::options::step::radar::sections::time::name`
- Källtext: Time
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Tid
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77799 · `component::environment_canada::options::step::radar::title`
- Källtext: Radar camera options
- Källfil: `homeassistant/components/environment_canada/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Alternativ för radarkamera
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77800 · `component::zwave_js::issues::deprecated_mains_disconnected::description`
- Källtext: The binary sensor `{entity_id}` is deprecated and will be removed in Home Assistant 2027.7. It has been replaced with the binary sensor `{replacement_entity_id}`.

The entity was found in the following automations or scripts:
{items}

Please update the above automations or scripts to use the binary sensor `{replacement_entity_id}` and disable the binary sensor `{entity_id}` and then restart Home Assistant, to fix this issue.

Note that `{replacement_entity_id}` has the opposite state: it is on when AC mains power is connected and off when it is disconnected. Invert the triggers and conditions that use `{entity_id}` when you replace it.
- Källfil: `homeassistant/components/zwave_js/strings.json`; direkt källa.
- Befintlig svenska: Den binära sensorn `{entity_id}` är utfasad och kommer att tas bort i Home Assistant 2027.7. Den har ersatts med den binära sensorn `{replacement_entity_id}`.

Entiteten hittades i följande automatiseringar eller skript:
{items}

Uppdatera ovanstående automatiseringar eller skript så att de använder den binära sensorn `{replacement_entity_id}` och inaktivera den binära sensorn `{entity_id}`. Starta sedan om Home Assistant för att åtgärda problemet.

Observera att `{replacement_entity_id}` har motsatt tillstånd: den är på när nätströmmen är ansluten och av när den är frånkopplad. Invertera utlösare och villkor som använder `{entity_id}` när du byter ut den.
- Förslag och Lokalise-återläsning: Den binära sensorn `{entity_id}` är utfasad och kommer att tas bort i Home Assistant 2027.7. Den har ersatts av den binära sensorn `{replacement_entity_id}`.

Entiteten hittades i följande automatiseringar eller skript:
{items}

Uppdatera automatiseringarna eller skripten ovan så att de använder den binära sensorn `{replacement_entity_id}`. Inaktivera sedan den binära sensorn `{entity_id}` och starta om Home Assistant för att åtgärda problemet.

Observera att `{replacement_entity_id}` har motsatt tillstånd: den är på när nätströmmen är ansluten och av när den är frånkopplad. Invertera utlösarna och villkoren som använder `{entity_id}` när du ersätter den.
- Motivering: Rättar referensen till den nya sensorn och gör instruktionerna stegvisa; alla fyra platshållare bevaras.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77801 · `component::zwave_js::issues::deprecated_mains_disconnected::title`
- Källtext: Deprecation: {entity_name}
- Källfil: `homeassistant/components/zwave_js/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Utfasning: {entity_name}
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77802 · `component::teslemetry::issues::ble_key_rejected::fix_flow::abort::bluetooth_not_available`
- Källtext: At least one Bluetooth adapter or remote Bluetooth proxy must be configured to re-approve the key over Bluetooth.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Befintlig svenska: Minst en Bluetooth-adapter eller en fjärrstyrd Bluetooth-proxy måste konfigureras för att godkänna nyckeln på nytt via Bluetooth.
- Förslag och Lokalise-återläsning: Minst en Bluetooth-adapter eller en fjärransluten Bluetooth-proxy måste konfigureras för att godkänna nyckeln på nytt via Bluetooth.
- Motivering: ”Remote Bluetooth proxy” avser en nätverksansluten proxy, inte en fjärrstyrd enhet.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77803 · `component::teslemetry::issues::ble_key_rejected::fix_flow::abort::bluetooth_not_loaded`
- Källtext: Bluetooth control of this vehicle is not loaded, so its key cannot be checked. Make sure the Teslemetry integration is set up correctly, then try again.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Bluetooth-styrningen för detta fordon är inte laddad, så dess nyckel kan inte kontrolleras. Se till att Teslemetry-integrationen är korrekt konfigurerad och försök sedan igen.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77804 · `component::teslemetry::issues::ble_key_rejected::fix_flow::abort::issue_resolved`
- Källtext: A Bluetooth command to this vehicle has since succeeded, so its key is no longer rejected.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Befintlig svenska: Ett Bluetooth-kommando till detta fordon har sedan dess genomförts, så dess nyckel avvisas inte längre.
- Förslag och Lokalise-återläsning: Ett Bluetooth-kommando till fordonet har sedan dess lyckats, så nyckeln avvisas inte längre.
- Motivering: Rättar den oidiomatiska tidskonstruktionen.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77805 · `component::teslemetry::issues::ble_key_rejected::fix_flow::abort::reconfigure`
- Källtext: Continue re-approving the key in the vehicle's Bluetooth reconfiguration.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Fortsätt att godkänna nyckeln på nytt vid omkonfigureringen av fordonets Bluetooth.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77806 · `component::teslemetry::issues::ble_key_rejected::fix_flow::error::cannot_connect`
- Källtext: Could not reach {vehicle} over Bluetooth. Make sure it is within range of a Bluetooth adapter or proxy, then try again.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Befintlig svenska: Det gick inte att ansluta till {vehicle} via Bluetooth. Se till att den befinner sig inom räckvidden för en Bluetooth-adapter eller en proxy, och försök sedan igen.
- Förslag och Lokalise-återläsning: Det gick inte att nå {vehicle} via Bluetooth. Se till att fordonet är inom räckvidd för en Bluetooth-adapter eller proxy och försök sedan igen.
- Motivering: Förbättrar verbvalet och undviker ett pronomen med osäker syftning; placeholder bevaras en gång.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77807 · `component::teslemetry::issues::ble_key_rejected::fix_flow::error::unknown`
- Källtext: Unexpected error
- Källfil: `homeassistant/components/teslemetry/strings.json`; referens till `common::config_flow::error::unknown`.
- Granskad svenska, oförändrad: Oväntat fel
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77808 · `component::teslemetry::issues::ble_key_rejected::fix_flow::step::confirm::description`
- Källtext: {vehicle} has stopped accepting Home Assistant's Bluetooth key, so commands are being sent through the cloud instead. This usually means the key was removed from the vehicle's Locks screen.

Make sure {vehicle} is within range of a Bluetooth adapter or proxy, then select **Submit** to check the key again. If the vehicle still rejects it, you will reconfigure the vehicle's Bluetooth connection and re-approve the key with your key card.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Granskad svenska, oförändrad: {vehicle} har slutat acceptera Home Assistants Bluetooth-nyckel, så kommandon skickas istället via molnet. Detta innebär oftast att nyckeln har tagits bort från fordonets låsskärm.

Se till att {vehicle} befinner sig inom räckvidden för en Bluetooth-adapter eller proxy, och välj sedan **Skicka** för att kontrollera nyckeln igen. Om fordonet fortfarande avvisar den måste du konfigurera om fordonets Bluetooth-anslutning och godkänna nyckeln på nytt med ditt nyckelkort.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77809 · `component::teslemetry::issues::ble_key_rejected::fix_flow::step::confirm::title`
- Källtext: Re-approve the Bluetooth key for {vehicle}
- Källfil: `homeassistant/components/teslemetry/strings.json`; referens till `component::teslemetry::issues::ble_key_rejected::title`.
- Granskad svenska, oförändrad: Godkänn Bluetooth-nyckeln på nytt för {vehicle}
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77810 · `component::teslemetry::issues::ble_key_rejected::title`
- Källtext: Re-approve the Bluetooth key for {vehicle}
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Godkänn Bluetooth-nyckeln på nytt för {vehicle}
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77811 · `component::intesis_modbus::exceptions::gateway_initialising::message`
- Källtext: The gateway is starting up.
- Källfil: `homeassistant/components/intesis_modbus/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Gatewayen startar.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77812 · `component::lifx::entity::number::infrared_brightness::name`
- Källtext: Infrared brightness
- Källfil: `homeassistant/components/lifx/strings.json`; direkt källa.
- Status: tidigare fullständigt granskad; livekällan och livevärdet bekräftade. Redan fullständigt granskad i 2026-11-29-reviewed-core-gap-0084-position-10718-10837.md; aktuell källa och livevärde kontrollerade, ingen ny avvikelse.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77813 · `component::lifx::issues::deprecated_infrared_select::fix_flow::abort::already_removed`
- Källtext: The infrared brightness select on {device_name} has already been removed.
- Källfil: `homeassistant/components/lifx/strings.json`; direkt källa.
- Befintlig svenska: Alternativet för att välja infraröd ljusstyrka på {device_name} har redan tagits bort.
- Förslag och Lokalise-återläsning: Väljaren för infraröd ljusstyrka på {device_name} har redan tagits bort.
- Motivering: Använder korrekt UI-begrepp för Home Assistant-select-entiteten.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77814 · `component::lifx::issues::deprecated_infrared_select::fix_flow::abort::in_use`
- Källtext: The infrared brightness select (`{entity_id}`) on {device_name} was not removed because it is still used by:

{used_by}

1. Change each of them to set `{replacement_entity_id}` with the **Number: Set** action instead. It takes a percentage from 0 to 100, where 0 is the same as **Disabled**.
2. Open this repair again and select **Submit**.
- Källfil: `homeassistant/components/lifx/strings.json`; direkt källa.
- Befintlig svenska: Inställningen för infraröd ljusstyrka (`{entity_id}`) på {device_name} har inte tagits bort eftersom den fortfarande används av:

{used_by}

1. Ändra var och en av dem så att de istället ställer in `{replacement_entity_id}` med åtgärden **Number: Set**. Värdet anges i procent mellan 0 och 100, där 0 motsvarar **Inaktiverad**.
2. Öppna denna reparation igen och välj **Skicka**.
- Förslag och Lokalise-återläsning: Väljaren för infraröd ljusstyrka (`{entity_id}`) på {device_name} togs inte bort eftersom den fortfarande används av:

{used_by}

1. Ändra varje automation eller skript så att den i stället ställer in `{replacement_entity_id}` med åtgärden **Number: Set**. Den tar emot ett procentvärde från 0 till 100, där 0 motsvarar **Inaktiverad**.
2. Öppna den här reparationen igen och välj **Skicka**.
- Motivering: Förtydligar att det är väljaren som inte togs bort och behåller identifierare, listformat och UI-strängar.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77815 · `component::lifx::issues::deprecated_infrared_select::fix_flow::step::confirm::description`
- Källtext: The infrared brightness select (`{entity_id}`) on {device_name} only offers four fixed levels, so it has been replaced by `{replacement_entity_id}`, which can be set to any percentage.

Select **Submit** to remove the select.
- Källfil: `homeassistant/components/lifx/strings.json`; direkt källa.
- Befintlig svenska: Väljaren för infraröd ljusstyrka (`{entity_id}`) på {device_name} erbjuder endast fyra fasta nivåer, så den har ersatts av `{replacement_entity_id}`, som kan ställas in på valfri procentandel.

Välj **Skicka** för att ta bort väljaren.
- Förslag och Lokalise-återläsning: Väljaren för infraröd ljusstyrka (`{entity_id}`) på {device_name} erbjuder bara fyra fasta nivåer. Den har därför ersatts av `{replacement_entity_id}`, som kan ställas in på valfri procentandel.

Välj **Skicka** för att ta bort väljaren.
- Motivering: Gör orsakssambandet tydligt och använder samma UI-term som de andra LIFX-meddelandena.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77816 · `component::lifx::issues::deprecated_infrared_select::fix_flow::step::confirm::title`
- Källtext: The infrared brightness select on {device_name} is deprecated
- Källfil: `homeassistant/components/lifx/strings.json`; referens till `component::lifx::issues::deprecated_infrared_select::title`.
- Befintlig svenska: Funktionen för val av infraröd ljusstyrka på {device_name} är föråldrad
- Förslag och Lokalise-återläsning: Väljaren för infraröd ljusstyrka på {device_name} är föråldrad
- Motivering: Behåller konsekvent produktnamn och tar bort avslutande punkt i rubriken.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77817 · `component::lifx::issues::deprecated_infrared_select::title`
- Källtext: The infrared brightness select on {device_name} is deprecated
- Källfil: `homeassistant/components/lifx/strings.json`; direkt källa.
- Befintlig svenska: Funktionen för val av infraröd ljusstyrka på {device_name} är föråldrad
- Förslag och Lokalise-återläsning: Väljaren för infraröd ljusstyrka på {device_name} är föråldrad
- Motivering: Behåller konsekvent produktnamn och tar bort avslutande punkt i rubriken.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77818 · `component::energyid::services::get_directive_schedule::description`
- Källtext: Returns the complete current schedule for the selected EnergyID directive entities.
- Källfil: `homeassistant/components/energyid/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Returnerar det fullständiga aktuella schemat för de valda EnergyID-direktivsenheterna.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77819 · `component::energyid::services::get_directive_schedule::name`
- Källtext: Get directive schedule
- Källfil: `homeassistant/components/energyid/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Hämta schemat för direktiven
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77820 · `component::google_assistant::exceptions::yaml_config_removed::message`
- Källtext: Google Assistant is no longer in configuration.yaml, the entry will be removed
- Källfil: `homeassistant/components/google_assistant/strings.json`; direkt källa.
- Befintlig svenska: Google Assistant finns inte längre i configuration.yaml; posten kommer att tas bort
- Förslag och Lokalise-återläsning: Google Assistant finns inte längre i `configuration.yaml`. Konfigurationsposten kommer att tas bort.
- Motivering: Förtydligar vad som tas bort och markerar filnamnet som kod.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77821 · `component::recorder::issues::corrupt_database_files::fix_flow::abort::files_kept`
- Källtext: The corrupt database files are kept and this repair is ignored.
- Källfil: `homeassistant/components/recorder/strings.json`; direkt källa.
- Granskad svenska, oförändrad: De skadade databasfilerna behålls och reparationen ignoreras.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77822 · `component::recorder::issues::corrupt_database_files::fix_flow::step::init::description`
- Källtext: The recorder last found a corrupt database on {date} and moved it aside to start a new one. The database in use now is not affected. The corrupt database files are still kept in `{path}` and use {size} MB of disk space.

They may still contain history that can be recovered with SQLite tools. If you don't need them, delete them to free up disk space.
- Källfil: `homeassistant/components/recorder/strings.json`; direkt källa.
- Befintlig svenska: Recorder upptäckte senast en skadad databas i mappen {date} och flyttade den åt sidan för att starta en ny. Den databas som används just nu är inte påverkad. De skadade databasfilerna finns fortfarande kvar i `{path}` och upptar {size} MB diskutrymme.

De kan fortfarande innehålla historik som kan återställas med SQLite-verktyg. Om du inte behöver dem kan du ta bort dem för att frigöra diskutrymme.
- Förslag och Lokalise-återläsning: Recorder upptäckte senast en skadad databas den {date} och flyttade den åt sidan för att starta en ny. Databasen som används nu påverkas inte. De skadade databasfilerna finns kvar i `{path}` och upptar {size} MB diskutrymme.

De kan fortfarande innehålla historik som går att återställa med SQLite-verktyg. Om du inte behöver dem kan du ta bort dem för att frigöra diskutrymme.
- Motivering: Rättar den felaktiga översättningen av datum som mapp och återger övriga detaljer utan att ändra platshållare.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77823 · `component::recorder::issues::corrupt_database_files::fix_flow::step::init::menu_options::delete`
- Källtext: Delete the files
- Källfil: `homeassistant/components/recorder/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Ta bort filerna
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77824 · `component::recorder::issues::corrupt_database_files::fix_flow::step::init::menu_options::keep`
- Källtext: Keep the files
- Källfil: `homeassistant/components/recorder/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Behåll filerna
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77825 · `component::recorder::issues::corrupt_database_files::fix_flow::step::init::title`
- Källtext: Old corrupt database files use disk space
- Källfil: `homeassistant/components/recorder/strings.json`; referens till `component::recorder::issues::corrupt_database_files::title`.
- Befintlig svenska: Korrupta databasfiler behålls
- Förslag och Lokalise-återläsning: Gamla skadade databasfiler tar upp diskutrymme.
- Motivering: Referensmål uppdateras retroaktivt för att matcha ägarnyckeln `component::recorder::issues::corrupt_database_files::title`.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77826 · `component::samsung_infrared::config::abort::no_infrared_emitters`
- Källtext: No infrared emitter entities found. Please set up an infrared device first.
- Källfil: `homeassistant/components/samsung_infrared/strings.json`; referens till `component::infrared::common::no_infrared_emitters`.
- Granskad svenska, oförändrad: Inga entiteter för infraröda sändare hittades. Konfigurera först en infraröd enhet.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77827 · `component::izone::issues::deprecated_yaml::description`
- Källtext: The `izone:` section in your `configuration.yaml` file is no longer needed and will stop working in Home Assistant 2027.7. iZone controllers are set up from the UI: they show up as discovered devices, or you can add the iZone integration and search for them.

Remove the `izone:` section from your `configuration.yaml` file and restart Home Assistant to fix this issue.
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Avsnittet `izone:` i din `configuration.yaml`-fil behövs inte längre och kommer att sluta fungera i Home Assistant 2027.7. iZone-styrenheter konfigureras via användargränssnittet: de visas som upptäckta enheter, eller så kan du lägga till iZone-integrationen och söka efter dem.

Ta bort avsnittet `izone:` från din `configuration.yaml`-fil och starta om Home Assistant för att åtgärda detta problem.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77828 · `component::izone::issues::deprecated_yaml::title`
- Källtext: The iZone YAML configuration is being removed
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: iZone-konfigurationen i YAML-format tas bort
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77829 · `component::izone::issues::deprecated_yaml_exclude::description`
- Källtext: The `izone:` section in your `configuration.yaml` file is no longer needed and will stop working in Home Assistant 2027.7. iZone controllers are set up from the UI: they show up as discovered devices, or you can add the iZone integration and search for them.

The `exclude` option already has no effect: the controllers listed in it show up as discovered devices. To hide one you don't use, select **Ignore** on it.

Remove the `izone:` section from your `configuration.yaml` file and restart Home Assistant to fix this issue.
- Källfil: `homeassistant/components/izone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Avsnittet `izone:` i din `configuration.yaml`-fil behövs inte längre och kommer att sluta fungera i Home Assistant 2027.7. iZone-styrenheter konfigureras via användargränssnittet: de visas som upptäckta enheter, eller så kan du lägga till iZone-integrationen och söka efter dem.

Alternativet `exclude` har redan ingen effekt: de styrenheter som anges där visas som upptäckta enheter. För att dölja en som du inte använder väljer du **Ignorera** för den.

Ta bort avsnittet `izone:` från din `configuration.yaml`-fil och starta om Home Assistant för att åtgärda detta problem.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77830 · `component::izone::issues::deprecated_yaml_exclude::title`
- Källtext: The iZone YAML configuration is being removed
- Källfil: `homeassistant/components/izone/strings.json`; referens till `component::izone::issues::deprecated_yaml::title`.
- Granskad svenska, oförändrad: iZone-konfigurationen i YAML-format tas bort
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77831 · `component::zonneplan::exceptions::no_gas_prices::message`
- Källtext: The Zonneplan account has no gas prices
- Källfil: `homeassistant/components/zonneplan/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Zonneplan-kontot har inga gaspriser
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77832 · `component::zonneplan::services::get_gas_prices::description`
- Källtext: Returns the all-in gas prices from Zonneplan.
- Källfil: `homeassistant/components/zonneplan/strings.json`; direkt källa.
- Befintlig svenska: Visar de totala gaspriserna från Zonneplan.
- Förslag och Lokalise-återläsning: Returnerar de totala gaspriserna från Zonneplan.
- Motivering: Följer den verifierade parallellfrasen för Zonneplans elpriser och återger servicefunktionen som returnerar data.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77833 · `component::zonneplan::services::get_gas_prices::fields::config_entry::description`
- Källtext: The Zonneplan config entry to get the prices of.
- Källfil: `homeassistant/components/zonneplan/strings.json`; referens till `component::zonneplan::services::get_electricity_prices::fields::config_entry::description`.
- Granskad svenska, oförändrad: Zonneplan-konfigurationsposten vars priser ska hämtas.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77834 · `component::zonneplan::services::get_gas_prices::fields::config_entry::name`
- Källtext: Config entry
- Källfil: `homeassistant/components/zonneplan/strings.json`; referens till `component::zonneplan::services::get_electricity_prices::fields::config_entry::name`.
- Granskad svenska, oförändrad: Konfigurationspost
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77835 · `component::zonneplan::services::get_gas_prices::name`
- Källtext: Get gas prices
- Källfil: `homeassistant/components/zonneplan/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Hämta gaspriser
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77836 · `component::enphase_envoy::entity::number::generator_exercise_duration::name`
- Källtext: Exercise duration
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Befintlig svenska: Träningslängd
- Förslag och Lokalise-återläsning: Testkörningens längd
- Motivering: Generatorns “exercise” är en schemalagd testkörning, inte träning.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77837 · `component::enphase_envoy::entity::number::generator_exercise_interval::name`
- Källtext: Exercise interval
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Befintlig svenska: Träningsintervall
- Förslag och Lokalise-återläsning: Intervall mellan testkörningar
- Motivering: Generatorns “exercise” är en schemalagd testkörning, inte träning.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77838 · `component::enphase_envoy::entity::select::generator_exercise_day::name`
- Källtext: Exercise day
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Befintlig svenska: Träningsdag
- Förslag och Lokalise-återläsning: Testkörningsdag
- Motivering: Generatorns “exercise” är en schemalagd testkörning, inte träning.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77839 · `component::enphase_envoy::entity::select::generator_exercise_day::state::fri`
- Källtext: Friday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::friday`.
- Granskad svenska, oförändrad: Fredag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77840 · `component::enphase_envoy::entity::select::generator_exercise_day::state::mon`
- Källtext: Monday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::monday`.
- Granskad svenska, oförändrad: Måndag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77841 · `component::enphase_envoy::entity::select::generator_exercise_day::state::sat`
- Källtext: Saturday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::saturday`.
- Granskad svenska, oförändrad: Lördag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77842 · `component::enphase_envoy::entity::select::generator_exercise_day::state::sun`
- Källtext: Sunday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::sunday`.
- Granskad svenska, oförändrad: Söndag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77843 · `component::enphase_envoy::entity::select::generator_exercise_day::state::thu`
- Källtext: Thursday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::thursday`.
- Granskad svenska, oförändrad: Torsdag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77844 · `component::enphase_envoy::entity::select::generator_exercise_day::state::tue`
- Källtext: Tuesday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::tuesday`.
- Granskad svenska, oförändrad: Tisdag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77845 · `component::enphase_envoy::entity::select::generator_exercise_day::state::wed`
- Källtext: Wednesday
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; referens till `common::time::wednesday`.
- Granskad svenska, oförändrad: Onsdag
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77846 · `component::enphase_envoy::entity::switch::generator_charge_from_generator::name`
- Källtext: Charge from generator
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Ladda från generator
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77847 · `component::enphase_envoy::entity::time::generator_exercise_start_time::name`
- Källtext: Exercise start time
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Befintlig svenska: Träningens starttid
- Förslag och Lokalise-återläsning: Testkörningens starttid
- Motivering: Generatorns “exercise” är en schemalagd testkörning, inte träning.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77848 · `component::enphase_envoy::exceptions::invalid_step_size::message`
- Källtext: Value {value} for {number} is invalid, use multiples of {step_size}, starting from {minimum}.
- Källfil: `homeassistant/components/enphase_envoy/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Värdet {value} för {number} är ogiltigt. Använd multiplar av {step_size}, med början från {minimum}.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77849 · `component::palazzetti::entity::cover::door::name`
- Källtext: Door
- Källfil: `homeassistant/components/palazzetti/strings.json`; referens till `component::cover::entity_component::door::name`.
- Granskad svenska, oförändrad: Dörr
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77850 · `component::palazzetti::exceptions::door_control_not_available::message`
- Källtext: Door control is not available on this appliance.
- Källfil: `homeassistant/components/palazzetti/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Dörrstyrning finns inte på denna apparat.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77851 · `component::nina::exceptions::update_failed::message`
- Källtext: Error fetching data from the NINA API.
- Källfil: `homeassistant/components/nina/strings.json`; direkt källa.
- Status: tidigare fullständigt granskad; livekällan och livevärdet bekräftade. Redan fullständigt granskad i 2026-11-30-lokalise-index-refresh-and-source-sync.md; oförändrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77852 · `component::teslemetry::config_subentries::vehicle::error::vehicle_unreachable`
- Källtext: The vehicle could not be reached over Bluetooth. Either the vehicle already has its maximum number of Bluetooth connections, so disconnect other phones or apps from it, or the Bluetooth signal is too weak, so move the Bluetooth adapter closer or add a Bluetooth proxy near the vehicle. Then try again.
- Källfil: `homeassistant/components/teslemetry/strings.json`; direkt källa.
- Status: tidigare fullständigt granskad; livekällan och livevärdet bekräftade. Redan fullständigt granskad i 2026-11-30-lokalise-index-refresh-and-source-sync.md; oförändrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77853 · `component::mqtt::issues::unsupported_protocol_version::description`
- Källtext: MQTT broker {broker} does not support MQTT protocol version 5, so Home Assistant cannot connect to it. Home Assistant only supports MQTT protocol version 5.

Update your MQTT broker, or switch to a broker that supports MQTT protocol version 5, like the Mosquitto broker app. Then reload the MQTT integration or restart Home Assistant to fix this issue.
- Källfil: `homeassistant/components/mqtt/strings.json`; direkt källa.
- Status: tidigare fullständigt granskad; livekällan och livevärdet bekräftade. Redan fullständigt granskad i 2026-11-30-lokalise-index-refresh-and-source-sync.md; oförändrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77854 · `component::mqtt::issues::unsupported_protocol_version::title`
- Källtext: MQTT broker does not support MQTT protocol version 5
- Källfil: `homeassistant/components/mqtt/strings.json`; direkt källa.
- Status: tidigare fullständigt granskad; livekällan och livevärdet bekräftade. Redan fullständigt granskad i 2026-11-30-lokalise-index-refresh-and-source-sync.md; oförändrad.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77855 · `component::airzone::entity::sensor::outdoor_temperature::name`
- Källtext: Outdoor temperature
- Källfil: `homeassistant/components/airzone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Utomhustemperatur
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77856 · `component::airzone::entity::sensor::return_temperature::name`
- Källtext: Return temperature
- Källfil: `homeassistant/components/airzone/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Returtemperatur
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77857 · `component::alpha_bidet_infrared::config::abort::no_infrared_emitters`
- Källtext: No infrared emitter entities found. Please set up an infrared device first.
- Källfil: `homeassistant/components/alpha_bidet_infrared/strings.json`; referens till `component::infrared::common::no_infrared_emitters`.
- Granskad svenska, oförändrad: Inga entiteter för infraröda sändare hittades. Konfigurera först en infraröd enhet.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77858 · `component::imou::entity::switch::alarm_pir::name`
- Källtext: PIR detection
- Källfil: `homeassistant/components/imou/strings.json`; direkt källa.
- Befintlig svenska: PIR detektering
- Förslag och Lokalise-återläsning: PIR-detektering
- Motivering: Rättar särskrivningen i den etablerade PIR-termen.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77859 · `component::bluesound::config::abort::wrong_device`
- Källtext: The Bluesound player at this host does not match the configured player. Make sure you entered the correct host.
- Källfil: `homeassistant/components/bluesound/strings.json`; direkt källa.
- Befintlig svenska: Bluesound spelaren på denna värd stämmer inte överens med den konfigurerade spelaren. Kontrollera att du har angett rätt värd.
- Förslag och Lokalise-återläsning: Bluesound-spelaren på den här värden matchar inte den konfigurerade spelaren. Kontrollera att du har angett rätt värd.
- Motivering: Rättar sammansättningen och gör hänvisningen till värden idiomatisk.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77860 · `component::bluesound::config::step::reconfigure::data::host`
- Källtext: Host
- Källfil: `homeassistant/components/bluesound/strings.json`; referens till `common::config_flow::data::host`.
- Granskad svenska, oförändrad: Värd
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77861 · `component::bluesound::config::step::reconfigure::data_description::host`
- Källtext: Hostname or IP address of your Bluesound player
- Källfil: `homeassistant/components/bluesound/strings.json`; referens till `component::bluesound::config::step::user::data_description::host`.
- Granskad svenska, oförändrad: Värdnamn eller IP-adress för din Bluesound-spelare
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77862 · `component::sunricher_dali::exceptions::command_failed::message`
- Källtext: Failed to send command to the DALI gateway.
- Källfil: `homeassistant/components/sunricher_dali/strings.json`; direkt källa.
- Befintlig svenska: Det gick inte att skicka kommando till DALI gatewayen.
- Förslag och Lokalise-återläsning: Det gick inte att skicka kommandot till DALI-gatewayen.
- Motivering: Rättar sammansättningen av protokollnamn och gateway.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77863 · `component::hydroquebec_peak::config::abort::no_offers`
- Källtext: Hydro-Québec is not publishing any offers for this customer type right now.
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Hydro-Québec publicerar för närvarande inga erbjudanden för denna kundtyp.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77864 · `component::hydroquebec_peak::config::step::business::data::offer`
- Källtext: Offer
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`; referens till `component::hydroquebec_peak::config::step::residential::data::offer`.
- Granskad svenska, oförändrad: Erbjudande
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77865 · `component::hydroquebec_peak::config::step::business::data_description::offer`
- Källtext: The Hydro-Québec peak savings offer you are enrolled in. The list comes from Hydro-Québec's open data.
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`; referens till `component::hydroquebec_peak::config::step::residential::data_description::offer`.
- Befintlig svenska: Det erbjudande om besparingar vid toppbelastning från Hydro-Québec som du är ansluten till. Uppgifterna är hämtade från Hydro-Québecs öppna data.
- Förslag och Lokalise-återläsning: Det här är Hydro-Québecs erbjudande om att spara el vid effekttoppar som du deltar i. Listan hämtas från Hydro-Québecs öppna data.
- Motivering: Gör meningen idiomatisk, bevarar betydelsen i den aktuella källan och använder samma text som den refererade ägaren.
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

### 77866 · `component::hydroquebec_peak::config::step::residential::data::offer`
- Källtext: Offer
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`; direkt källa.
- Granskad svenska, oförändrad: Erbjudande
- QA: källa matchar=ja; platshållare=OK; plural=False; is_unverified efter sparning=False.

## Retroaktiva översättningsägare

- `component::nina::config::step::user::data_description::_a_to_d` — befintlig: Stad/län (A–D) för varningar. → granskad/återläst: Kommun/län (A–D) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::nina::config::step::user::data_description::_e_to_h` — befintlig: Stad/län (E–H) för varningar. → granskad/återläst: Kommun/län (E–H) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::nina::config::step::user::data_description::_i_to_l` — befintlig: Stad/län (I–L) för varningar. → granskad/återläst: Kommun/län (I–L) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::nina::config::step::user::data_description::_m_to_q` — befintlig: Stad/län (M–Q) för varningar. → granskad/återläst: Kommun/län (M–Q) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::nina::config::step::user::data_description::_r_to_u` — befintlig: Stad/län (R–U) för varningar. → granskad/återläst: Kommun/län (R–U) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::nina::config::step::user::data_description::_v_to_z` — befintlig: Stad/län (V–Z) för varningar. → granskad/återläst: Kommun/län (V–Z) som du vill få varningar för.. Kanonisk ägartext korrigeras i sitt sammanhang; referensanvändningar i samma granskning uppdateras till exakt samma mål.
- `component::recorder::issues::corrupt_database_files::title` — befintlig: Korrupta databasfiler behålls → granskad/återläst: Gamla skadade databasfiler tar upp diskutrymme. Återger att gamla skadade databasfiler fortfarande upptar diskutrymme; rubrik utan slutpunkt.
- `component::hydroquebec_peak::config::step::residential::data_description::offer` — befintlig: Det erbjudande om besparingar vid toppbelastning från Hydro-Québec som du är ansluten till. Uppgifterna är hämtade från Hydro-Québecs öppna data. → granskad/återläst: Det här är Hydro-Québecs erbjudande om att spara el vid effekttoppar som du deltar i. Listan hämtas från Hydro-Québecs öppna data.. Gör meningen idiomatisk, bevarar betydelsen i den aktuella källan och använder samma text som den refererade ägaren.

## Verktyg och terminologi

- **svlang:** skrivregler utan träffar. Anglicismkontrollen flaggade `{items}` i Z-Wave-felsökningens platshållare; platshållaren måste behållas exakt.
- **hunspell-sv:** hittade saknade Bluesound-sammansättningar, Environment Canada, Canada, Hydro-Québec med genitivformen och vädertermen `nowcast`. De lades till i ordböckerna och regressionstestet; 13 riktade testfall passerar. Endast kod-/UI-termer och platshållare flaggas.
- **swedish-foss-terminology:** termbanken och globala rättelser kontrollerades; ingen specifik HA-term för dessa nya formuleringar. Källkontexten avgjorde termerna.
- **swedish-tm, HA-minne:** kontrollerade tidigare poster och befintliga HA-termer; kompletterar nu kanoniskt TMX med samtliga ändrade par.

## Kvarstående arbete

De 103 indexraderna 77 867–77 969 granskas därefter; referensägaren `component::hydroquebec_peak::config::step::residential::data_description::offer` (position 77 867) är redan korrigerad och ska inte granskas om utan ny käll-/måländring. Se aktuell status.
