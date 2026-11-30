# Home Assistant Core – granskning 0252-position-30758-30877

Datum: 2026-12-01. Lokalise-råindexpositionerna 30 758–30 877 (position är inte en kvar-räkning).

## Omfattning och kontroll

- 120 poster radgranskade mot HA Core-källkod `45570187c1096169efe67aad1dcf0890aef6f935`, historiska rapporter och Lokalise API.
- 86 direkta källmatchningar, 25 referensposter, 9 äldre nycklar vars källväg saknas i aktuell Core-version. Samtliga saknade vägar var tidigare dokumenterade.
- 39 ändringar sparade i Lokalise och verifierade genom API GET-readback. 0 tomma översättningar, 0 pluralposter och 0 platshållarmismatchar.
- 25 referenskanter kontrollerade mot 20 ägare; 0 mismatchar.
- Källverifiering omfattade källtext och integrationernas `strings.json`/Python där tillgängligt. Historik söktes; samma råindexspann hade inte granskats tidigare.
- `svlang natural` gav 10/10 för representativa texter. Hunspell expanded flaggade inga av Tesla-energitermerna. FOSS-terminologin saknar specifika Tesla Fleet-termer. Verktygsträffar användes som stöd, inte facit; inga ordlistor ändrades.
- TMX validerad som XML med unika translation-ID:n: 64256 enheter, SHA-256 `27e2f130667eefce299491cf4cb1afa235d5a2edb43c903602e71f13dfa94cff`. Manifest innehåller 111 aktuella, live-verifierade poster; de 9 historiska källvägarna ingår inte i verifierad TM.

## Sparade ändringar

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| `component::lifx::services::paint_theme::fields::transition::description` | Varaktighet i sekunder för att applicera temat. | Hur lång tid, i sekunder, det tar att använda temat. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::tesla_fleet::entity::sensor::battery_energy_exported::name` | Batteri exporterat | Exporterad energi från batteriet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. Osäkerhet dokumenterad nedan. |
| `component::tesla_fleet::entity::sensor::battery_energy_imported_from_generator::name` | Batteri importerat från generator | Energi till batteriet från generatorn | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::battery_energy_imported_from_grid::name` | Batteri importerat från elnät | Energi till batteriet från elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::battery_energy_imported_from_solar::name` | Batteri importerat från solenergi | Energi till batteriet från solenergi | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::consumer_energy_imported_from_battery::name` | Konsument importerad från batteri | Energi till förbrukning från batteriet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::consumer_energy_imported_from_generator::name` | Konsument importerad från generator | Energi till förbrukning från generatorn | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::consumer_energy_imported_from_grid::name` | Konsument importerad från elnät | Energi till förbrukning från elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::consumer_energy_imported_from_solar::name` | Konsument importerad från solenergi | Energi till förbrukning från solenergi | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::generator_energy_exported::name` | Generator exporterad | Exporterad energi från generatorn | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. Osäkerhet dokumenterad nedan. |
| `component::tesla_fleet::entity::sensor::grid_energy_exported_from_battery::name` | Elnät exporterat från batteri | Energi från batteriet till elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::grid_energy_exported_from_generator::name` | Elnät exporterat från generator | Energi från generatorn till elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::grid_energy_exported_from_solar::name` | Elnät exporterat från solenergi | Energi från solenergi till elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::grid_energy_imported::name` | Elnät importerat | Importerad energi från elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::grid_services_energy_exported::name` | Elnättjänster exporterat | Exporterad energi via nättjänster | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. Osäkerhet dokumenterad nedan. |
| `component::tesla_fleet::entity::sensor::grid_services_energy_imported::name` | Elnättjänster importerat | Importerad energi via nättjänster | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. Osäkerhet dokumenterad nedan. |
| `component::tesla_fleet::entity::sensor::solar_energy_exported::name` | Solenergi exporterad | Exporterad solenergi | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::total_battery_charge::name` | Laddat batteri | Total laddning av batteriet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::total_battery_discharge::name` | Urladdat batteri | Total urladdning från batteriet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::total_grid_energy_exported::name` | Exporterat till nätet | Total exporterad energi till elnätet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::total_home_usage::name` | Hemmets användning | Energiförbrukning i hemmet | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::tesla_fleet::entity::sensor::total_solar_generation::name` | Solenergi genererad | Total solenergiproduktion | Källkontexten visar ett energimätvärde; den befintliga översättningen beskriver felaktigt objektet som exporterat/importerat. |
| `component::smartthings::config::step::update_confirm::description` | Du har nästan framgångsrikt återauktoriserat Home Assistant med SmartThings. Tryck på knappen nedan för att färdigställa processen. | Du har nästan slutfört återauktoriseringen av Home Assistant med SmartThings. Tryck på knappen nedan för att slutföra processen. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::smartthings::config::step::update_confirm::title` | Slutför omautentiseringen | Slutför återautentiseringen | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::incomfort::config::step::reauth_confirm::data_description::password` | Korrigera gateway-lösenordet. | Ange rätt lösenord för gatewayen. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::incomfort::config::step::reauth_confirm::description` | Autentisera på nytt till gatewayen. | Autentisera gatewayen på nytt. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::trafikverket_train::config::step::initial::data_description::time` | Ställ in tid för att söka specifikt vid denna tid på dagen, måste vara exakt tid för planerad tågavgång | Ange en tid om du vill söka efter tåg vid en viss tid på dagen. Tiden måste exakt motsvara tågets planerade avgångstid. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::habitica::config::step::reconfigure::description` | ![Habiticans]({habiticans}) 
 
Ange din nya API-token nedan. Du hittar den i Habitica under [**Inställningar -> Webbplatsdata**]({site_data}) | ![Habiticans]({habiticans})

Ange din nya API-token nedan. Du hittar den i Habitica under [**Inställningar → Webbplatsdata**]({site_data}) | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::habitica::config::step::reconfigure::sections::danger_zone::description` | Dessa inställningar påverkar core-funktionaliteten. Ändringar är onödiga om du är ansluten till den officiella Habitica-instansen och kan störa integrationen. Använd med försiktighet. | Dessa inställningar påverkar grundläggande funktioner. Om du är ansluten till den officiella Habitica-instansen behövs inga ändringar, och ändringar kan störa integrationen. Var försiktig. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::overseerr::entity::event::last_media_event::state_attributes::event_type::state::auto_approved` | Auto-godkänd | Automatiskt godkänd | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::overseerr::entity::event::last_media_event::state_attributes::event_type::state::failed` | Misslyckades | Misslyckad | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::reauth_confirm::data_description::password` | Lämnas tomt eller Enphase Cloud-lösenord | Lämna tomt eller ange lösenordet för Enphase Cloud. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::reauth_confirm::data_description::username` | Användarnamn för installatör eller Enphase Cloud | Användarnamn för installatörskontot eller Enphase Cloud-kontot. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::reconfigure::data_description::password` | Lämnas tomt eller Enphase Cloud-lösenord | Lämna tomt eller ange lösenordet för Enphase Cloud. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::reconfigure::data_description::username` | Användarnamn för installatör eller Enphase Cloud | Användarnamn för installatörskontot eller Enphase Cloud-kontot. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::user::data_description::password` | Lämnas tomt eller Enphase Cloud-lösenord | Lämna tomt eller ange lösenordet för Enphase Cloud. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::config::step::user::data_description::username` | Användarnamn för installatör eller Enphase Cloud | Användarnamn för installatörskontot eller Enphase Cloud-kontot. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::enphase_envoy::options::step::init::data_description::disable_keep_alive` | Kan lösa kommunikationsproblem med vissa Envoy-firmwares. | Kan lösa kommunikationsproblem med vissa versioner av Envoys fasta programvara. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |
| `component::backup::services::create_automatic::description` | Skapar en ny säkerhetskopia med inställningar för automatisk säkerhetskopiering. | Skapar en säkerhetskopia utifrån inställningarna för automatiska säkerhetskopior. | Språklig/terminologisk rättelse efter kontroll mot aktuell källtext och användningssammanhang. |

## Osäkra fall och uppföljning

- `component::tesla_fleet::entity::sensor::battery_energy_exported::name`: Source identifies an energy-history measure but does not state its exact destination; translated neutrally as exported energy from the battery. Related Teslemetry labels cannot resolve whether Tesla Fleet uses the same API semantics.
- `component::tesla_fleet::entity::sensor::generator_energy_exported::name`: The source says generator energy was exported but does not specify destination; translation retains that ambiguity.
- `component::tesla_fleet::entity::sensor::grid_services_energy_exported::name`: “Grid services” translated as “nättjänster”; exact Swedish domain terminology should be confirmed with Tesla documentation.
- `component::tesla_fleet::entity::sensor::grid_services_energy_imported::name`: “Grid services” translated as “nättjänster”; exact Swedish domain terminology should be confirmed with Tesla documentation.
- `component::tesla_fleet::entity::sensor::storm_mode_active::name`: “Storm Watch” retained as product/feature name; verify whether Tesla localizes this label in Swedish.
- `component::teslemetry::entity::sensor::battery_energy_exported::name`: Related integration uses a more specific “Urladdad energi från batteriet”; confirms possible semantic ambiguity, but is not assumed to be Tesla Fleet’s exact meaning.
- `component::enphase_envoy::options::step::init::data_description::diagnostics_include_fixtures`: “Fixtures” rendered as “fixturer”; exact meaning in Enphase diagnostic output is unclear and needs domain confirmation.

## Äldre Lokalise-nycklar utan aktuell källnod

- `component::letpot::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::smartthings::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::smartthings::config::step::update_confirm::description` — `You have almost successfully reauthorized Home Assistant with SmartThings. Please press the button down below to finish the process.` → `Du har nästan framgångsrikt återauktoriserat Home Assistant med SmartThings. Tryck på knappen nedan för att färdigställa processen.`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::smartthings::config::step::update_confirm::title` — `Finish reauthentication` → `Slutför omautentiseringen`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::incomfort::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::incomfort::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::rfxtrx::options::step::set_device_options::data::data_bits` — `Number of data bits` → `Antal databitar`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::trafikverket_train::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.
- `component::habitica::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; tidigare dokumenterad. Källvägen saknas i aktuell revision och posten utelämnades från verifierad TM.

## Referenser, platshållare och verktyg

Alla 25 referensalias matchade liveägare både på engelska och svenska. Korrigeringarna bevarade platshållare. Fullständiga ögonblicksbilder, förslag, readback och referensspår ligger i samma rapportkatalog.
