# Home Assistant Core, batch 87: position 11078–11197

## Omfattning

120 Lokalise-nycklar hämtades på nytt och granskades rad för rad mot Home Assistant Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Alla 120 hade tidigare rapporter; samtliga texter kontrollerades ändå mot aktuell API-status. 99 texter matchar aktiva Core-källor direkt, 3 är referenser och 14 gamla eller saknade sökvägar mappades till verifierade aktuella ägare. Fyra poster saknar exakt motsvarande aktiv källsträng; de beskrivs i uppföljningen.

## Ändringar sparade i Lokalise

De 21 ändringarna i intervallet PUT-sparades och återlästes från Lokalise.

| Position | Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---:|---|---|---|---|
| 11090 | `component::ring::entity::sensor::last_ding::name` | Senaste ding | **Senaste dörrklockssignal** | The legacy timestamp sensor recorded the latest doorbell ring; “ding” is not a Swedish label. |
| 11097 | `component::roborock::entity::sensor::vacuum_error::name` | Fel på dammsugaren | **Fel på robotdammsugaren** | Förtydligar att felet gäller robotdammsugaren. |
| 11100 | `component::roborock::entity::sensor::vacuum_error::state::cannot_cross_carpet` | Kan inte passera matta | **Kan inte ta sig över mattan** | Idiomatisk svenska och bestämd form för den matta roboten inte kan ta sig över. |
| 11102 | `component::roborock::entity::sensor::vacuum_error::state::cliff_sensor_error` | Fel på trappsensor(er) | **Fel på trappsensorn** | Tar bort den oidiomatiska parentesformen; den engelska sammansättningen är singular. |
| 11108 | `component::roborock::entity::sensor::vacuum_error::state::lidar_blocked` | LiDAR är blockerad | **LiDAR-sensorn är blockerad** | Korrigerar genus och förtydligar vad som är blockerat; bevarar akronymens versaler. |
| 11111 | `component::roborock::entity::sensor::vacuum_error::state::no_dustbin` | Ingen dammbehållare | **Dammbehållare saknas** | Naturlig svensk statusetikett för att behållaren inte finns på plats. |
| 11112 | `component::roborock::entity::sensor::vacuum_error::state::nogo_zone_detected` | No-go zon upptäckt | **Spärrzon har upptäckts** | Ersätter den felaktigt särskrivna engelska termen med en tydlig svensk term. |
| 11116 | `component::roborock::entity::sensor::vacuum_error::state::robot_tilted` | Roboten har vält | **Roboten lutar** | Återger tilted utan att felaktigt påstå att roboten har vält. |
| 11117 | `component::roborock::entity::sensor::vacuum_error::state::robot_trapped` | Roboten är fångad | **Roboten har fastnat** | Idiomatisk svensk motsvarighet för en robot som sitter fast. |
| 11120 | `component::roborock::entity::sensor::vacuum_error::state::vertical_bumper_pressed` | Vertikal stötfångare är intryckt | **Den vertikala stötfångaren är intryckt** | Lägger till artikel och böjer adjektivet idiomatiskt. |
| 11122 | `component::roborock::entity::sensor::vacuum_error::state::wall_sensor_dirty` | Väggsensor är smutsig | **Väggsensorn är smutsig** | Lägger till bestämd form för den namngivna sensorn. |
| 11133 | `component::starlink::entity::binary_sensor::slow_ethernet::name` | Ethernet-hastigheter | **Ethernet-hastigheten är låg** | Källans binärsensor mäter uttryckligen långsamma Ethernet-hastigheter; nuvarande plural anger inte problemet. |
| 11134 | `component::starlink::entity::binary_sensor::thermal_throttle::name` | Överhättningsskydd | **Effektbegränsning vid hög temperatur** | Beskriver termisk strypning begripligt och tar bort stavfelet i nuvarande text. |
| 11139 | `component::starlink::entity::sensor::last_boot_time::name` | Senaste starttid | **Senaste omstart** | Den gamla Lokalise-nyckeln mappar till aktuell translation_key last_restart; uppdaterar till den aktiva källtexten. |
| 11141 | `component::starlink::entity::sensor::ping_drop_rate::name` | Pingförlustfrekvens | **Andel förlorade pingpaket** | Källkoden anger procent av misslyckade pingpaket; den nya texten återger måttet naturligt på svenska. |
| 11151 | `component::tailscale::entity::binary_sensor::client_supports_hair_pinning::name` | Stöder hairpinning | **Stöder NAT-loopback** | Tailscale API defines this as routing between LAN endpoints through their globally mapped address; NAT-loopback is a concise equivalent. This is a historical key absent from current Core. |
| 11183 | `component::light::selector::color_name::options::aliceblue` | Aliceblå | **Alice-blå** | CSS-namnet utgår från egennamnet Alice; bindestreck skiljer namnet från färgadjektivet i en svensk sammansättning. |
| 11185 | `component::light::selector::color_name::options::aqua` | Aquablå | **Turkos** | CSS aqua and cyan have the same value; the reviewed Swedish FOSS terminology corpus uses Turkos for Cyan. |
| 11189 | `component::light::selector::color_name::options::bisque` | Biskvi | **Ljus persika** | Bisque är namnet på en ljus persikofärgad CSS-nyans, inte den svenska bakelsen biskvi. |
| 11190 | `component::light::selector::color_name::options::blanchedalmond` | Blancherad mandel | **Ljus mandel** | Korrigerar den onaturliga kalkeringen ”blancherad mandel” till en begriplig färgbeskrivning. |
| 11194 | `component::light::selector::color_name::options::burlywood` | Sandträ | **Sandbrun** | Burlywood är en varm, ljusbrun nyans; Sandbrun är en etablerad och begriplig färgbeskrivning jämfört med ”sandträ”. |

Utöver intervallet uppdaterades den aktiva källägaren `component::ring::entity::event::ding::name` från **Ding** till **Pling** och återlästes. Den gamla Ring-nyckeln `component::ring::entity::binary_sensor::ding::name` var redan **Pling**; de två källvägarna är nu konsekventa.

## Källvägar och uppföljningar

- SQL-selector-värdena återanvänder de generiska Core-översättningarna för sensorernas enhetsklass och tillståndsklass; samtliga Lokalise-ägare hämtades live och värdena matchar.
- Ring har bytt den gamla `binary_sensor::ding`-sökvägen mot en aktiv `event::ding`-händelse. Wifi-signalens integrationstext saknas eftersom sensorn faller tillbaka på den gemensamma signalstyrkeetiketten; den äldre översättningen behåller Wi-Fi-specificiteten. Sirenfunktionen är nu en sirenenhet i stället för en switch.
- Ring-nycklarna `last_ding` och `last_motion` saknar aktiva sensormotsvarigheter; den nuvarande `last_activity`-sensorn är generell och tillhandahåller händelsekategori som attribut. Den gamla Ring-volymsensorn har ersatts av ett volymreglage. De här tre historiska raderna är dokumenterade utan att påstå att de fortfarande är aktiva Core-strängar.
- Starlinks gamla Lokalise-nyckel `last_boot_time` använder nu källans översättningsnyckel `last_restart`; texten ändrades till **Senaste omstart**.
- Trafikverkets vindriktningssensor återanvänder den generiska Core-etiketten **Vindriktning**.
- Tailscale-nyckeln `client_supports_hair_pinning` finns inte i aktuell Core-text och binärsensor. Lokalise-arkivtexten uppdaterades till **Stöder NAT-loopback** efter kontroll av [Tailscales API-beskrivning](https://github.com/lws-us/tailscale/blob/main/api.md), där hairpinning förklaras som att routern skickar trafik från en lokal klient tillbaka till det lokala nätet via globalt mappade adresser. Detta är en översättning av en historisk nyckel, inte en aktiv aktuell Core-sträng.
- Referenser i intervallet verifierades mot tre liveägare: `light::title`, `siren::title` och `common::config_flow::data::elevation`.

## Validering och minne

- Svenska mål: 120/120 ifyllda; tomma 0; pluralposter 0; platshållare 120/120.
- `svlang skrivregler` och `svlang svengelska`: inga fynd i de svenska värdena.
- Hunspell-SV: inga okända ord i färdiga värden. 20 testfall passerar efter tillägg av **LiDAR**, **LiDAR-sensor**, **VibraRise**, **NAT-loopback** och **Alice-blå**.
- Home Assistant-kanonisk TMX uppdaterades med samtliga 120 granskade nycklar plus Ring-källägaren; XML, unika TUID, engelska/svenska segment och livevärden validerades. **{len(alltu)}** poster, {added} nya, {updated} uppdaterade/återverifierade. SHA-256 `{sha}`.
- Hunspell-arbetet är pushat till `codex/ha-core-terms-20261129` (`d94ae5a`). Ingen paketrelease skapades.
- Lokalise-värden är sparade och återlästa. `is_reviewed` kunde inte ändras via token (tidigare HTTP 403).

Nästa position: **11198**. Uppföljningsraderna kvarstår som historiska källvägar och ska inte räknas som verifierade aktiva strängar.
