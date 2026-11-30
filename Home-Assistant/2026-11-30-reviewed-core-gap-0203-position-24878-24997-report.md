# Home Assistant Core – granskning batch 203

**Lokalise-positioner:** 24 878–24 997 (120 nycklar)  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`  
**Ändringar i blocket:** 33 översättningar sparade och återlästa via API; 32 direkta källposter och en referenssträng.  
**Äldre poster:** 8 översättningar uppdaterade på historiska nyckelvägar; en aktuell referensägare uppdaterad retroaktivt.  
**Omfattning:** 89 direkta källmatchningar, 14 referensnycklar (14/14 live-matchade mot 12 ägare) och 17 historiska nyckelvägar utan egen aktuell källpost. Efter korrigeringar hade 10 historiska poster 14 identiska aktuella ägarpar; sju saknar en exakt nuvarande källmotsvarighet.  
**Kontroller:** tomma mål 0, pluralposter 0, platshållaravvikelser 0; svlang passerade, Hunspell flaggade inga vanliga svenska ord.  
**TM:** 63 667 poster; SHA-256 `b7e450b42942560d45393311d74c3da8276d4095967b1e3462e375ccf331ccd9`.  
**Behörighet:** Review-flaggor lämnades orörda eftersom Lokalise-kontot saknar review-behörighet.

## Korrigeringar i blocket

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 24878 | `component::tesla_fleet::config::step::reauth_confirm::description` | {name} -integrationen måste genomföra en ny autentisering av ditt konto. Denna nya autentisering uppdaterar de Tesla API-behörigheter som beviljats Home Assistant, inklusive eventuella nya tillämpningsområden som aktiverats. | **Integrationen {name} behöver autentisera ditt konto på nytt. Då uppdateras de Tesla API-behörigheter som Home Assistant har fått, även nya behörighetsomfång som har aktiverats.** | Rättade felaktig term för OAuth scopes, ordföljd och mellanslag före bindestreck. |
| 24882 | `component::tesla_fleet::entity::sensor::charge_state_battery_range::name` | Batteriräckvidd | **Batteriets räckvidd** | Naturligare genitivform för bilens körsträcka med aktuell batterinivå. |
| 24883 | `component::tesla_fleet::entity::sensor::charge_state_charge_energy_added::name` | Tillförd laddningsenergi | **Energi tillförd vid laddning** | Tydligare och naturligare sensorbenämning. |
| 24884 | `component::tesla_fleet::entity::sensor::charge_state_charge_rate::name` | Laddningshastighet | **Räckviddsökning per timme** | Sensorn mäts i miles per hour; värdet anger tillkommen räckvidd per timme, inte laddningens allmänna hastighet. |
| 24885 | `component::tesla_fleet::entity::sensor::charge_state_charger_actual_current::name` | Laddarens ström | **Laddström** | Kort och korrekt elektrisk term för strömmen i ampere. |
| 24886 | `component::tesla_fleet::entity::sensor::charge_state_charger_power::name` | Laddarens effekt | **Laddeffekt** | Kort och idiomatisk enhetsbenämning. |
| 24887 | `component::tesla_fleet::entity::sensor::charge_state_charger_voltage::name` | Laddarens spänning | **Laddspänning** | Kort och idiomatisk enhetsbenämning. |
| 24890 | `component::tesla_fleet::entity::sensor::charge_state_charging_state::state::complete` | Färdig | **Klar** | Naturlig statusetikett för slutförd laddning. |
| 24896 | `component::tesla_fleet::entity::sensor::charge_state_est_battery_range::name` | Uppskatta batteriets räckvidd | **Uppskattad batteriräckvidd** | Rättade imperativformen i en sensoretikett. |
| 24906 | `component::tesla_fleet::entity::sensor::drive_state_active_route_energy_at_arrival::name` | Laddningsstatus vid ankomst | **Laddningsnivå vid ankomst** | Sensorn är laddningsnivå i procent vid destinationen. |
| 24907 | `component::tesla_fleet::entity::sensor::drive_state_active_route_miles_to_arrival::name` | Distans till ankomst | **Avstånd till destinationen** | Naturligare term och tydligare referenspunkt. |
| 24909 | `component::tesla_fleet::entity::sensor::drive_state_active_route_traffic_minutes_delay::name` | Förseningar i trafiken | **Trafikförsening** | Sensorn visar en tidsfördröjning, inte flera förseningar. |
| 24912 | `component::tesla_fleet::entity::sensor::drive_state_shift_state::state::d` | Drive | **Körläge** | Översätter växelläget; de andra värdena använder motsvarande svenska lägesnamn. |
| 24913 | `component::tesla_fleet::entity::sensor::drive_state_shift_state::state::n` | Neutral | **Friläge** | Etablerad svensk term för växelns neutralläge. |
| 24915 | `component::tesla_fleet::entity::sensor::drive_state_shift_state::state::r` | Back | **Backläge** | Tydlig och konsekvent svensk etikett för backväxeln. |
| 24920 | `component::tesla_fleet::entity::sensor::grid_services_power::name` | Elnätstjänster effekt | **Effekt för stödtjänster** | Korrigerade ordföljden och använde svensk term för elnätets stödtjänster. |
| 24919 | `component::tesla_fleet::entity::sensor::grid_power::name` | Elnätets effekt | **Effekt från/till elnätet** | Sensorn omfattar både import och export av effekt. |
| 24921 | `component::tesla_fleet::entity::sensor::load_power::name` | Last effekt | **Effektförbrukning i hemmet** | Sensorn avser husets effektförbrukning; den befintliga sammansättningen är felaktig. |
| 24922 | `component::tesla_fleet::entity::sensor::percentage_charged::name` | Procent laddat | **Laddningsnivå** | Naturligare svensk etikett för laddad batteriandel. |
| 24923 | `component::tesla_fleet::entity::sensor::solar_power::name` | Solenergi | **Solcellseffekt** | Källan är effekt (W), inte energi. |
| 24924 | `component::tesla_fleet::entity::sensor::total_pack_energy::name` | Total energi i batteri | **Batteriets totala energiinnehåll** | Rättade ordföljd och gjorde sensorns betydelse tydlig. |
| 24918 | `component::tesla_fleet::entity::sensor::generator_power::name` | Generatorkraft | **Generatoreffekt** | Källvärdet är elektrisk effekt, inte generell kraft. |
| 24932 | `component::tesla_fleet::entity::sensor::vpp_backup_reserve_percent::name` | VPP backup reserv | **Reservnivå för VPP** | Rättade engelskpåverkad ordföljd; VPP är Teslas etablerade förkortning. |
| 24954 | `component::weatherflow_cloud::entity::sensor::barometric_pressure::name` | Lufttryck | **Barometertryck** | Skiljer barometertrycket från den separata sensorn för lufttryck vid havsytan. |
| 24956 | `component::weatherflow_cloud::entity::sensor::feels_like::name` | Känns som | **Upplevd temperatur** | Gör det klart att sensorvärdet är en temperatur. |
| 24962 | `component::weatherflow_cloud::entity::sensor::lightning_strike_last_epoch::name` | Senaste blixtnedslag | **Tidpunkt för senaste blixtnedslag** | Källan är en tidsstämpel, inte själva blixtnedslaget. |
| 24964 | `component::weatherflow_cloud::entity::sensor::wet_bulb_globe_temperature::name` | Våtkulb-globtemperatur | **Värmeindex (WBGT)** | Svensk Arbetsmiljöverksterminologi använder ”värmeindex WBGT”; ersätter en felaktig direktöversättning. |
| 24965 | `component::weatherflow_cloud::entity::sensor::wet_bulb_temperature::name` | Våtkulbstemperatur | **Våttemperatur** | Etablerad svensk meteorologisk term. |
| 24970 | `component::weatherflow_cloud::entity::sensor::wind_lull::name` | Vindstilla | **Lägsta vindhastighet** | WeatherFlow definierar wind lull som periodens lägsta korta vindmätning, inte vindstilla. |
| 24937 | `component::totalconnect::entity::binary_sensor::police::name` | Nödsituation polis | **Polislarm** | Alarmtillstånd för utlöst polisnödlarm; nuvarande text är oidiomatisk. |
| 24938 | `component::totalconnect::entity::binary_sensor::police::state::off` | Ingen nödsituation | **Inget nödlarm** | Status för att polisens nödlarm inte är utlöst. |
| 24939 | `component::totalconnect::entity::binary_sensor::police::state::on` | Nödsituation polis | **Polislarm** | Status för utlöst polisnödlarm; samordnas med sensorns namn. |
| 24983 | `component::template::options::step::switch::data_description::value_template` | Definierar en mall för att ställa in brytarens tillstånd. Om den inte definieras kommer brytaren optimistiskt anta att alla kommandon lyckas. | **Anger en mall som sätter brytarens tillstånd. Om ingen mall anges utgår brytaren från att alla kommandon lyckas.** | Rättade oidiomatisk och svårbegriplig konstruktion. |

## Korrigeringar på historiska nyckelvägar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 24949 | `component::mqtt::issues::payload_template_deprecation::description` | Utfasat alternativ `payload_template` som används i MQTT-åtgärdspubliceringsanrop till ämne `{topic}` från nyttolastmall `{payload_template}`. Använd alternativet `payload` istället. I automatiseringar stöds mallar inbyggt. Uppdatera automatiseringen eller skriptet för att använda alternativet `payload` istället och starta om Home Assistant för att åtgärda problemet. | **Det utfasade alternativet `payload_template` används i en MQTT-publiceringsåtgärd för ämnet `{topic}` med nyttolastmallen `{payload_template}`. Använd i stället alternativet `payload`. Automatiseringar stöder mallar direkt. Uppdatera automatiseringen eller skriptet så att det använder alternativet `payload` i stället och starta om Home Assistant för att åtgärda problemet.** | Rättar den oidiomatiska konstruktionen ”åtgärdspubliceringsanrop” och förbättrar meningsbyggnaden. |
| 24950 | `component::mqtt::issues::payload_template_deprecation::title` | Utfasat alternativ som används i mqtt-åtgärdspubliceringsanrop | **Utfasat alternativ i MQTT-publiceringsåtgärd** | Korrigerar MQTT-versalisering och den felaktiga sammansättningen. |
| 24951 | `component::mqtt::issues::topic_template_deprecation::description` | Det utfasade alternativet `topic_template` används i ett MQTT-publiceringsanrop till ämnet `{topic}` från ämnesmallen `{topic_template}`. Använd alternativet `topic` i stället. I automatiseringar stöds mallar inbyggt. Uppdatera automatiseringen eller skriptet så att alternativet `topic` används i stället och starta om Home Assistant för att åtgärda problemet. | **Det utfasade alternativet `topic_template` används i en MQTT-publiceringsåtgärd för ämnet `{topic}` med ämnesmallen `{topic_template}`. Använd i stället alternativet `topic`. Automatiseringar stöder mallar direkt. Uppdatera automatiseringen eller skriptet så att det använder alternativet `topic` i stället och starta om Home Assistant för att åtgärda problemet.** | Rättar oidiomatisk formulering och gör instruktionen tydligare. |
| 24952 | `component::mqtt::issues::topic_template_deprecation::title` | Utfasat alternativ används i MQTT-åtgärdspubliceringsanrop | **Utfasat alternativ i MQTT-publiceringsåtgärd** | Korrigerar den felaktiga sammansättningen. |
| 24984 | `component::workday::config::step::options::data::category` | Ytterligare kategori som helgdag | **Ytterligare helgdagskategori** | Den gamla svenska texten avviker från den aktuella gemensamma ägarnyckeln och är mindre idiomatisk. |
| 24985 | `component::workday::config::step::options::data_description::category` | Välj ytterligare kategorier att inkludera som helgdagar | **Välj ytterligare kategorier som ska räknas som helgdagar.** | Återställ den live-verifierade aktuella svenska ägartexten. |
| 24986 | `component::workday::options::step::init::data::category` | Ytterligare kategori som helgdag | **Ytterligare helgdagskategori** | Den gamla svenska texten avviker från den aktuella gemensamma ägarnyckeln och är mindre idiomatisk. |
| 24987 | `component::workday::options::step::init::data_description::category` | Välj ytterligare kategorier att inkludera som helgdagar | **Välj ytterligare kategorier som ska räknas som helgdagar.** | Återställ den live-verifierade aktuella svenska ägartexten. |

## Retroaktiv korrigering av referensägare

Ägarsträngen `component::template::config::step::switch::data_description::value_template` ändrades från Definierar en mall för att ställa in brytarens tillstånd. Om den inte definieras kommer brytaren optimistiskt anta att alla kommandon lyckas. till **Anger en mall som sätter brytarens tillstånd. Om ingen mall anges utgår brytaren från att alla kommandon lyckas.**. Options-strängens referens och ägartext kontrollerades därefter på nytt och matchar live.

## Historiska uppföljningar

De 17 nyckelvägarna saknas i dagens Core-källa och hade tidigare granskats. Fyra MQTT-strängar rättades, fyra Workday-strängar synkades med sina aktuella gemensamma ägare och nio andra rader lämnades kvar. Tio poster har nu verifierad exakt ägarmotsvarighet (14 ägarpar eftersom några generiska texter har flera identiska ägare). Sju saknar exakt aktuell motsvarighet: fyra äldre MQTT-varningar, två poster från den borttagna Simulated-integrationen och WeatherFlows kardinalriktning. Samtliga värden och källsökningar finns i `historic-equivalents.json` och `source-absent.json`.

## Källkontext

WBGT benämns som värmeindex i [Arbetsmiljöverkets AFS 2023:12](https://www.av.se/globalassets/filer/publikationer/foreskrifter/utformning-av-arbetsplatser-afs2023-12.pdf). WeatherFlow definierar wind lull som den lägsta korta vindmätningen i observationsintervallet i sin [API-referens](https://weatherflow.github.io/Tempest/api/ws.html); därför ändrades ”Vindstilla” till ”Lägsta vindhastighet”. Tesla beskriver grid-services-effekt som real effekt för ett nätstödsprogram i sin [Powerhub-signaldokumentation](https://energylibrary.tesla.com/docs/Public/More/Powerhub/Residential/UserManual/en-us/GUID-9B10A167-8CCA-44FC-9993-572D89191989.html).

## Oförändrade rader och uppföljning

57 direkta källmatchningar granskades utan textändring. Alla 14 aktiva referenser verifierades mot ägarna efter ändringar. Fullständig rad- och nyckeldokumentation finns i `review.json`, `manifest.json`, `reviewed-no-change.json`, `resolved-refs.json` och `qa.json`.

Nästa position: 24 998 av 77 854; 52 857 nycklar återstår.
