# Home Assistant Core: granskningslucka 80

Datum: 2026-11-29
Lokalise-positioner: **10238–10357** (120 rader)
Core-källrevision: `7c74666feee00510df9b690fd6bcbdc5cc40e700`

## Omfattning

Alla 120 rader hämtades från Lokalise och granskades mot tidigare rapporter, den aktuella Core-källan och mätvärdenas källkod. Alla hade redan noterats i historiska sidorapporter. Dessa gav ingen anledning att hoppa över en rad: varje nyckel lästes live och kontrollerades mot källan igen.

85 rader har aktuell direkt källtext. Fem rader refererar till fem ägare; **5/5** engelska och svenska mål matchar efter livekontroll. Trettio äldre BMW Connected Drive-nycklar saknar aktiva entity-texter eftersom integrationen har tagits bort ur Core; de dokumenteras individuellt i `-source-absent.json` och lämnas kvar som historik.

## Sparade ändringar

25 värden sparades via Lokalise API och GET-lästes tillbaka.

| Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---|---|---|---|
| `component::easyenergy::entity::sensor::lowest_price_time::name` | `Tidpunkt för lägsta pris – i dag` | `Tidpunkt för dagens lägsta pris` | Klargör att tidpunkten gäller dagens lägsta pris. |
| `component::easyenergy::entity::sensor::max_price::name` | `Högsta pris – i dag` | `Dagens högsta pris` | Tydlig, idiomatisk etikett för dagens högsta pris. |
| `component::easyenergy::entity::sensor::min_price::name` | `Lägsta pris – i dag` | `Dagens lägsta pris` | Tydlig, idiomatisk etikett för dagens lägsta pris. |
| `component::easyenergy::entity::sensor::next_hour_price::name` | `Nästa timme` | `Pris nästa timme` | Sensorn visar priset för nästa timme. |
| `component::easyenergy::entity::sensor::percentage_of_max::name` | `Aktuell procentandel av högsta pris – i dag` | `Aktuellt pris i procent av dagens högsta pris` | Anger att det aktuella priset är en andel av dagens högsta pris. |
| `component::dormakaba_dkey::entity::binary_sensor::deadbolt::name` | `Dörrlås` | `Hakregel` | Dormakaba dKey-dokumentationen benämner deadbolt-mekanismen hakregel. |
| `component::environment_canada::entity::sensor::advisories::name` | `Rådgivning` | `Väderråd` | Gör vädervarningstypen begriplig; den är en särskild typ av väderråd. |
| `component::environment_canada::entity::sensor::condition::name` | `Nuvarande väderförhållande` | `Aktuellt väder` | Idiomatisk svensk väderetikett. |
| `component::environment_canada::entity::sensor::endings::name` | `Avslut` | `Avslutade vädervarningar` | Sensorn räknar avslutade vädervarningar. |
| `component::environment_canada::entity::sensor::high_temp::name` | `Hög temperatur` | `Högsta temperatur` | Namnger dagens högsta temperatur. |
| `component::environment_canada::entity::sensor::humidex::name` | `Luftfuktighetsindex` | `Upplevd temperatur (humidex)` | Humidex är en upplevd temperatur beräknad av temperatur och luftfuktighet, inte ett luftfuktighetsindex. |
| `component::environment_canada::entity::sensor::low_temp::name` | `Låg temperatur` | `Lägsta temperatur` | Namnger dagens lägsta temperatur. |
| `component::environment_canada::entity::sensor::normal_high::name` | `Normal hög temperatur` | `Normal högsta temperatur` | Förtydligar att det är den normala högsta temperaturen. |
| `component::environment_canada::entity::sensor::normal_low::name` | `Normal låg temperatur` | `Normal lägsta temperatur` | Förtydligar att det är den normala lägsta temperaturen. |
| `component::environment_canada::entity::sensor::statements::name` | `Meddelanden` | `Vädermeddelanden` | Svensk etikett för Environment Canadas särskilda vädermeddelanden. |
| `component::environment_canada::entity::sensor::warnings::name` | `Varningar` | `Vädervarningar` | Markerar att sensorn räknar vädervarningar. |
| `component::environment_canada::entity::sensor::watches::name` | `Bevakningar` | `Väderbevakningar` | Markerar att sensorn räknar väderbevakningar. |
| `component::edl21::entity::sensor::configuration_program_version_number::name` | `Konfigurationsprogrammets version` | `Konfigurationsprogrammets versionsnummer` | Återställer att källan avser ett versionsnummer. |
| `component::edl21::entity::sensor::electricity_id::name` | `Elektricitet-ID` | `El-ID` | Kompakt svensk term för elmätarens El-ID. |
| `component::edl21::entity::sensor::firmware_version_number::name` | `Firmware-version` | `Version av fast programvara` | Följer HA-termminnets `fast programvara`. |
| `component::edl21::entity::sensor::last_signed_positive_active_energy_total::name` | `Senaste signerade totalvärde för positiv aktiv energi` | `Senaste signerade värdet för total positiv aktiv energi` | Gör satsleden mer idiomatiska utan att tappa signerad totalmängd eller aktiv energi. |
| `component::dremel_3d_printer::entity::sensor::max_extruder_temperature::name` | `Max extrudertemperatur` | `Maximal extrudertemperatur` | Svensk superlativform för maxvärdet. |
| `component::dremel_3d_printer::entity::sensor::max_platform_temperature::name` | `Max plattformstemperatur` | `Maximal plattformstemperatur` | Svensk superlativform för maxvärdet. |
| `component::dremel_3d_printer::entity::sensor::target_extruder_temperature::name` | `Måltemperatur för extruder` | `Extruderns måltemperatur` | Naturligare possessiv sammansättning. |
| `component::dremel_3d_printer::entity::sensor::target_platform_temperature::name` | `Måltemperatur för plattform` | `Plattformens måltemperatur` | Naturligare possessiv sammansättning. |

## Kvarstående källspårning

Core-källan innehåller nu bara BMW Connected Drive-integreringens borttagningsproblem, inte dess gamla entiteter. Alla 30 äldre nycklar i intervallet kommer från denna borttagna integration. Jag ändrade dem inte; deras status är uttryckligen historisk, inte en aktiv Core-lucka.

## Kontroll och terminologi

- Platshållare: **120/120**. Tomma mål: 0. Pluralnycklar: 0.
- Alla fem översättningsreferenser matchar livehämtade ägare.
- `svlang skrivregler --enable-interpunktion`: inga fynd. `svlang svengelska`: inga fynd.
- Hunspell: 20 tester passerar; inga fel i de 120 granskade svenska översättningarna. Kvarvarande signaler i råtexten var förkortningar (`AQHI`, `T1`, `T2`) och källkodstypen, som nu stöds av termgrenen.
- Källor: Environment Canada beskriver Humidex som ett mått på hur varm och fuktig luft känns ([Canada.ca](https://www.canada.ca/en/services/environment/weather/severeweather/humidex.html)); myndigheten skiljer mellan warnings, advisories, watches och statements ([Weather Alerts](https://www.canada.ca/en/services/environment/weather/severeweather/weather-alerts.html)). dormakaba benämner deadbolt-mekanismen `hakregel` ([dormakaba](https://go.dormakaba.com/sv/dkey/technical-detail)).
- TMX uppdaterades med alla 120 aktuella Lokalise-värden. **{len(alltu)} unika enheter**, {added} nytillagda och {updated} uppdaterade/återverifierade; XML och svensk/engelsk segmentering verifierades. SHA-256: `{qa['canonical_sha256']}`.
- Hunspell-vokabulärgrenen `codex/ha-core-terms-20261129` uppdaterades, senast commit `efa52f2`; 20 tester passerar. Ingen verktygsrelease skapades.

Nästa Lokalise-position: **10358**. Core-granskningen fortsätter.
