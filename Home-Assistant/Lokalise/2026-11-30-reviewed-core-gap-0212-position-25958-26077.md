> Efterföljande avstämning den 2026-11-30 fann två olika kanoniska TMX-kopior. Den första batch 212-versionen på 60 539 enheter ersattes av den fullständigt avstämda kanoniska filen på 64 516 enheter. Se `2026-11-30-canonical-core-tmx-cross-repository-reconciliation.md`.

# Home Assistant Core, batch 212

Granskad omfattning: Lokalise-position 25 958–26 077 (120 nycklar), av totalt 77 854. Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Alla 120 nycklar fick granskningsbeslut. 29 översättningar sparades i Lokalise och API-lästes tillbaka. Granskningsflaggorna ändrades inte.

## Kontrollomfattning

- 100 poster matchar aktuell källtext; 83 var tidigare orapporterade.
- Alla 14 referenskanter matchar live på engelska och svenska, över 13 ägare.
- 6 historiska källvägar saknas i aktuell Core. Två har exakta aktuella källvägar och motsvarigheterna verifierades live; fyra emonCMS-poster kräver uppföljning.
- Platshållarmismatchar: 0; tomma mål: 0; pluralnycklar: 0.
- `svlang` hittade inga skrivregelavvikelser eller anglicismer. Hunspell-fynden `rumsbörvärde` och `röstkön` är giltiga sammansättningar; de lades till i Hunspell-SV med regressionstester. Kvarvarande `message` är en platshållare. Hunspell-testsviten: 22/22 godkända.
- Home Assistant-TMX uppdaterad med 29 API-återlästa värden och formatvaliderad: 60 539 enheter.

## Ändringar sparade i Lokalise

| Position | Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---:|---|---|---|---|
| 25960 | `component::opentherm_gw::entity::sensor::opentherm_version::name` | OpenTherm protokollversion | OpenTherm-protokollversion | Sätter ut bindestreck i sammansättningen med ett varumärkesnamn. |
| 25970 | `component::opentherm_gw::entity::sensor::room_setpoint_override_mode::name` | Åsidosättningsläge för rumsbörvärde | Läge för åsidosättning av rumsbörvärde | Rättar ordföljden och behåller den etablerade termen börvärde. |
| 25975 | `component::opentherm_gw::entity::sensor::solar_storage_temperature::name` | Solenergilagring temperatur | Temperatur i solvärmelagret | Den befintliga sammansättningen har fel ordföljd; sensorn mäter temperaturen i solvärmelagret. |
| 25976 | `component::opentherm_gw::entity::sensor::thermostat_detection_mode::name` | Termostat detekteringsläge | Termostatens detekteringsläge | Gör sammansättningen grammatisk och tydlig. |
| 25978 | `component::opentherm_gw::entity::sensor::total_burner_starts::name` | Brännare antal starter | Antal starter för brännaren | Rättar den onaturliga ordföljden. |
| 25986 | `component::google_cloud::config::error::invalid_file` | Ogiltig JSON-fil för servicekonto | Ogiltig JSON-fil för tjänstekonto | Använder den svenska termen tjänstekonto i stället för det engelska lånet servicekonto. |
| 25987 | `component::google_cloud::config::step::user::data::uploaded_key_file` | Ladda upp JSON-fil för servicekonto | Ladda upp JSON-fil för tjänstekonto | Använder den svenska termen tjänstekonto. |
| 25988 | `component::google_cloud::config::step::user::description` | Ladda upp JSON-filen för ditt Google Cloud-servicekonto som du kan skapa på {url}. | Ladda upp JSON-filen för ditt Google Cloud-tjänstekonto. Skapa filen på {url}. | Förtydligar att länken leder till skapandet av JSON-nyckelfilen och använder tjänstekonto. |
| 25989 | `component::google_cloud::options::step::init::data::encoding` | Standard ljudkodare | Förvald ljudkodare | Rättar sammansättningen och återger default som förvald. |
| 25990 | `component::google_cloud::options::step::init::data::gain` | Standard volymförstärkning (i dB) för rösten | Förvald volymförstärkning (dB) för rösten | Förenklar en onaturlig ordagrann konstruktion och bevarar enheten. |
| 25991 | `component::google_cloud::options::step::init::data::gender` | Kön på rösten | Förvalt röstkön | Gör fältetiketten idiomatisk och tar med att värdet är standardvalet. |
| 25992 | `component::google_cloud::options::step::init::data::language` | Språk för rösten | Förvalt språk för rösten | Tar med betydelsen av default language. |
| 25993 | `component::google_cloud::options::step::init::data::pitch` | Tonhöjd för rösten | Förvald tonhöjd för rösten | Tar med betydelsen av default pitch. |
| 25994 | `component::google_cloud::options::step::init::data::profiles` | Standard ljudprofiler | Förvalda ljudprofiler | Rättar sammansättningen och återger default. |
| 25995 | `component::google_cloud::options::step::init::data::speed` | Standardhastighet för rösten | Förvald hastighet för rösten | Tar med betydelsen av default. |
| 25997 | `component::google_cloud::options::step::init::data::voice` | Standardnamn för röst (åsidosätter språk och kön) | Förvalt röstnamn (åsidosätter språk och kön) | Rättar uttrycket standardnamn för röst. |
| 25998 | `component::airzone_cloud::entity::sensor::indoor_exchanger_temp::name` | Inomhusvärmeväxlarens temperatur | Temperatur i inomhusenhetens värmeväxlare | Gör det tydligt att det är värmeväxlaren i inomhusenheten som avses. |
| 25999 | `component::airzone_cloud::entity::sensor::indoor_return_temp::name` | Inomhusreturtemperatur | Returtemperatur i inomhusenheten | Rättar den svårtolkade sammansättningen. |
| 26000 | `component::airzone_cloud::entity::sensor::indoor_work_temp::name` | Inomhusdriftstemperatur | Drifttemperatur i inomhusenheten | Återger work temperature som driftstemperatur och anger enheten. |
| 26001 | `component::airzone_cloud::entity::sensor::outdoor_condenser_press::name` | Utomhuskondensortryck | Tryck i utomhusenhetens kondensor | Gör mätstället begripligt; outdoor syftar här på utomhusenheten. |
| 26002 | `component::airzone_cloud::entity::sensor::outdoor_discharge_temp::name` | Utomhusutloppstemperatur | Utloppstemperatur i utomhusenheten | Gör mätstället begripligt; outdoor syftar här på utomhusenheten. |
| 26003 | `component::airzone_cloud::entity::sensor::outdoor_electric_current::name` | Utomhusström | Ström i utomhusenheten | Rättar den missvisande sammansättningen Utomhusström. |
| 26004 | `component::airzone_cloud::entity::sensor::outdoor_evaporator_press::name` | Utomhusförångartryck | Tryck i utomhusenhetens förångare | Gör mätstället begripligt; outdoor syftar här på utomhusenheten. |
| 26005 | `component::airzone_cloud::entity::sensor::outdoor_exchanger_temp::name` | Utomhusvärmeväxlarens temperatur | Temperatur i utomhusenhetens värmeväxlare | Gör mätstället begripligt; outdoor syftar här på utomhusenheten. |
| 26007 | `component::lg_thinq::entity::binary_sensor::eco_friendly_mode::name` | Eco-läge | Ekoläge | Använder en naturlig svensk term för energisparläget. |
| 26010 | `component::lg_thinq::entity::binary_sensor::rinse_refill::name` | Påfyllning av sköljmedel behövs | Sköljmedel behöver fyllas på | Gör sensorstatusen till en naturlig svensk mening. |
| 26012 | `component::google_photos::exceptions::api_error::message` | Google Fotos API svarade med fel: {message} | Google Foto-API:t svarade med ett fel: {message} | Rättar produktnamnet och lägger till den saknade artikeln. |
| 26013 | `component::google_photos::exceptions::upload_error::message` | Det gick inte att ladda upp innehåll: {message} | Det gick inte att ladda upp innehållet: {message} | Rättar den saknade bestämda formen. |
| 26018 | `component::tesla_fleet::entity::climate::driver_temp::state_attributes::preset_mode::state::keep` | Behåll läge | Behåll klimatanläggningen på | Återger Teslas Keep-läge enligt den svenska formuleringen i instruktionsboken. |

## Uppföljning

- Position 26025, `component::tesla_fleet::exceptions::invalid_hvac_mode::message`: aktiv motsvarighet verifierad live via `component::velbus::exceptions::invalid_hvac_mode::message`; historiska källvägen finns inte längre i aktuell Core.
- Position 26043, `component::emoncms::issues::missing_include_only_feed_id::description`: historisk emonCMS-källväg, ingen aktiv exakt motsvarighet identifierad. Följ upp manuellt; texten ändrades inte.
- Position 26044, `component::emoncms::issues::missing_include_only_feed_id::title`: historisk emonCMS-källväg, ingen aktiv exakt motsvarighet identifierad. Följ upp manuellt; texten ändrades inte.
- Position 26045, `component::emoncms::issues::remove_value_template::description`: historisk emonCMS-källväg, ingen aktiv exakt motsvarighet identifierad. Följ upp manuellt; texten ändrades inte.
- Position 26046, `component::emoncms::issues::remove_value_template::title`: historisk emonCMS-källväg, ingen aktiv exakt motsvarighet identifierad. Följ upp manuellt; texten ändrades inte.
- Position 26049, `component::nextdns::config::abort::reauth_successful`: aktiv motsvarighet verifierad live via `common::config_flow::abort::reauth_successful`; historiska källvägen finns inte längre i aktuell Core.

## Referenser

Alla referenser upplöstes mot live-ägarnas engelska och svenska texter; 14/14 kanter matchar. Fullständig kantlista finns i `2026-11-30-reviewed-core-gap-0212-position-25958-26077-references.json`.
