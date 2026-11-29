# Home Assistant Core: granskningslucka 79

Datum: 2026-11-29  
Lokalise-positioner: **10118–10237** (120 rader)  
Core-källrevision: `7c74666feee00510df9b690fd6bcbdc5cc40e700`

## Omfattning

Alla 120 rader lästes från Lokalise och granskades mot aktuell Core-källtext, tidigare sidrapporter, fackkontext och verktygsunderlag. Samtliga 120 fanns i historiska granskningsrapporter; dessa användes för att undvika dubbelarbete, men gamla bedömningar kontrollerades mot nuvarande källkod. 104 poster har direkt källtext, nio källor använder översättningsreferenser och sju gamla nycklar saknar aktuell lokal källväg. De sju lämnas som uttryckliga uppföljningar. Nio referensmål hämtades live ur Lokalise; samtliga 9/9 matchar källans referens, engelska texten och den svenska ägaröversättningen. Tomma svenska mål: 0. Pluralrader: 0. Platshållaravvikelser: 0.

## Sparade rättningar

Alla 22 ändringar nedan sparades via Lokalise API och varje värde lästes tillbaka från dess translation ID.

| Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---|---|---|---|
| `component::airq::entity::sensor::hydrogen_phosphide::name` | `Vätefosfid` | `Fosfin` | Etablerad svensk kemisk term för phosphine. |
| `component::airq::entity::sensor::silicon_hydride::name` | `Kiselhydrid` | `Silan` | Etablerad svensk kemisk term för silane. |
| `component::adguard::entity::sensor::average_processing_speed::name` | `Genomsnittlig bearbetningshastighet` | `Genomsnittlig bearbetningstid` | Sensorvärdet är genomsnittlig bearbetningstid i millisekunder, inte hastighet. |
| `component::airthings_ble::entity::sensor::radon_1day_avg::name` | `Radon 1-dagars genomsnitt` | `Radon, dygnsmedelvärde` | Radonmätvärdet är ett dygnsmedelvärde. |
| `component::airthings_ble::entity::sensor::radon_1day_level::name` | `Radon 1-dagars nivå` | `Radonstatus senaste dygnet` | Värdet är kvalitetsnivån (good/fair/poor), inte en numerisk nivå. |
| `component::airthings_ble::entity::sensor::radon_longterm_avg::name` | `Radon långtidsgenomsnitt` | `Radon, långtidsmedelvärde` | Etablerad och idiomatisk term för långtidsmedelvärde. |
| `component::airthings_ble::entity::sensor::radon_longterm_level::name` | `Radon långtidsnivå` | `Radonstatus på lång sikt` | Enumvärdet anger radonstatus på lång sikt. |
| `component::baf::entity::number::light_auto_motion_timeout::name` | `Tidsgräns för ljus- och rörelsesensor` | `Tidsgräns för rörelsedetektering vid ljus` | Tidsgränsen gäller rörelsedetektering som styr ljuset, inte en sensor. |
| `component::baf::entity::number::motion_sense_timeout::name` | `Tidsgräns för rörelsesensor` | `Tidsgräns för rörelsedetektering` | Tidsgränsen gäller rörelsedetektering. |
| `component::baf::entity::switch::motion_sense_enable::name` | `Rörelsesensor` | `Rörelsedetektering` | Switch aktiverar rörelsedetektering; det är inte själva sensorn. |
| `component::esphome::issues::service_calls_not_allowed::description` | `ESPHome-enheten försöker utföra en åtgärd i Home Assistant, men denna funktionalitet är inte aktiverad.

Om du litar på enheten och vill tillåta den att utföra åtgärder i Home Assistant så kan du aktivera denna funktionalitet i alternativflödet.` | `ESPHome-enheten försökte utföra en åtgärd i Home Assistant, men den här funktionen är inte aktiverad. /  / Om du litar på enheten och vill tillåta den att utföra åtgärder i Home Assistant kan du aktivera funktionen i alternativflödet.` | Rättar dåtid, onödig nominalisering och bevarar hela instruktionen. |
| `component::esphome::issues::service_calls_not_allowed::title` | `{name} är inte tillåten att utföra åtgärder i Home Assistant` | `{name} får inte utföra åtgärder i Home Assistant` | Könsneutral och idiomatisk formulering av tillåtelse. |
| `component::esphome::options::step::init::data::allow_service_calls` | `Tillåt att enheten får utföra åtgärder i Home Assistant.` | `Tillåt enheten att utföra åtgärder i Home Assistant.` | Tar bort redundant konstruktion `tillåt att ... får`. |
| `component::easyenergy::entity::sensor::average_price::name` | `Genomsnitt – i dag` | `Genomsnittspris i dag` | Gör tydligt att värdet är dagens genomsnittspris. |
| `component::easyenergy::entity::sensor::current_hour_price::name` | `Aktuell timme` | `Pris för aktuell timme` | Anger att sensorn visar priset för den aktuella timmen. |
| `component::easyenergy::entity::sensor::highest_price_time::name` | `Tidpunkt för högsta pris – i dag` | `Tidpunkt för dagens högsta pris` | Tydligare svensk sammansättning. |
| `component::easyenergy::entity::sensor::hours_priced_equal_or_higher::name` | `Perioder med ett pris som är lika högt eller högre än det aktuella – i dag` | `Dagens perioder med minst lika högt pris som nu` | Kompakt svensk formulering för perioder med pris minst lika högt som nu. |
| `component::easyenergy::entity::sensor::hours_priced_equal_or_lower::name` | `Perioder med ett pris som är lika lågt eller lägre än det aktuella – i dag` | `Dagens perioder med högst lika lågt pris som nu` | Kompakt svensk formulering för perioder med pris högst lika lågt som nu. |

## Kvarstående källkontroller

Sju nycklar har ingen motsvarande aktuell lokal källtext: AirQ:s generiska refrigerant, fyra äldre Huisbaasje peak/off-peak-värden, Airthings-radonbladet och en äldre scrape-selector-option. Nuvarande AirQ har separata köldmedier, Huisbaasje exponerar generisk aktuell effekt, Airthings-kod har radonShortTermAvg utan samma namnblad, och scrape har en generisk VOC-sensorägare. De historiska översättningarna behålls tills mappning/avveckling verifierats. Se `-source-absent.json` för radvis underlag.

## Validering och TM

- Platshållarjämförelse: **120/120**.
- Samtliga 18 ändringar verifierade med API-GET efter sparning.
- Nio referensägare livehämtade och verifierade: **9/9**; detaljerna finns i `-references.json`.
- Home Assistant TMX uppdaterad från aktuell canonical, inklusive tidigare felaktiga översättningar; XML går att parsa och varje enhet har svenska och engelska segment.
- TMX: `{len(tu)}` enheter; SHA-256 `{qa['canonical_sha256']}`. {added} nya nycklar och {updated} tidigare enheter uppdaterade/återverifierade.
- Källkod: `sources/home-assistant-core-current`, commit `{revision}`.

Nästa Lokalise-position: **10238**. Core-granskningen fortsätter.

### Ytterligare rättningar efter Hunspell-kontroll

| Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---|---|---|---|
| `component::airq::entity::sensor::methanethiol::name` | `Metanetiol` | `Metantiol` | Tullverkets svenska nomenklatur använder `metantiol`; den tidigare formen var missvisande. |
| `component::baf::entity::number::comfort_heat_assist_speed::name` | `Hastighet för Autokomfort-värmeassistans` | `Hastighet för värmeassistans i autokomfortläget` | Gör funktionen begriplig utan den svårtolkade sammansättningen `Autokomfort-värmeassistans`. |
| `component::baf::entity::switch::comfort_heat_assist_enable::name` | `Autokomfort värmeassistans` | `Värmeassistans i autokomfortläget` | Samma funktionsnamn uttryckt idiomatiskt och konsekvent med BAF-inställningen. |
| `component::baf::entity::switch::light_dim_to_warm_enable::name` | `Dim-to-warm` | `Varmare ljus vid dimring` | Översätter funktionsnamnet Dim to Warm till dess innebörd: ljuset blir varmare när det dimras. |

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` passerar utan anmärkningar. Hunspell efter ordlisteuppdateringen flaggar endast `{name}`, som är en oförändrad källkodplatshållare. `fosfin`, `silan`, `metantiol`, `molntäckning`, `autokomfort`, `dimring`, TLD, SSID och BAF-produktläget Whoosh godkänns nu.
