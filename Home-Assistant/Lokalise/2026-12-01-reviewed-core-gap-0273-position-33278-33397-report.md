# Home Assistant Core – granskning 0273 (position 33 278–33 397)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster granskade mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), historik och svensk måltext. 81 direkta källmatchningar, 34 referenser och 5 äldre poster utan aktiv källväg.
- Tolv referenser matchar sina kanoniska ägare på engelska och svenska. 22 Reolink-tillstånd har egna, kontextspecifika svenska mål (`Ingen händelse` / `Händelse upptäckt`); de skiljer sig avsiktligt från den generella gasdetektorägaren och hålls utanför alias-TM.
- Alla poster fanns i tidigare rapporter. 51 mål skiljde sig från snapshots och granskades på nytt; textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 81 direkta aktiva mål markerades verifierade (`is_unverified=false`) med API GET-readback. 12 kanoniska alias verifierades via ägarreadback; 22 Reolink-alias dokumenterades som kontextundantag; fem poster utan aktiv källväg lämnades omarkerade.
- Hunspell flaggor: `device`, `email`, `entity`, `name`, `entry`, `error`, `content`, `zone`; mestadels API-/källnyckelord och modelltermer.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. `swedish-tm` tar endast TMX-data; rapport och evidens sparas i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes. 81 direkta aktiva mål verifierades med API-readback.

## 34 referenser granskade

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::homee::entity::binary_sensor::load_alarm::state::off` | `common::state::normal` | Normal | Ägarmatch |
| `component::vesync::entity::select::night_light_level::state::on` | `common::state::on` | På | Ägarmatch |
| `component::reolink::entity::binary_sensor::crossline_dog_cat::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::crossline_dog_cat::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::crossline_person::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::crossline_person::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::crossline_vehicle::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::crossline_vehicle::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::forgotten_item::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::forgotten_item::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_dog_cat::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_dog_cat::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_person::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_person::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_vehicle::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::intrusion_vehicle::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_dog_cat::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_dog_cat::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_person::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_person::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_vehicle::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::linger_vehicle::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::taken_item::state::off` | `component::binary_sensor::entity_component::gas::state::off` | Ingen händelse | Kontextmål separat; ej alias-TM |
| `component::reolink::entity::binary_sensor::taken_item::state::on` | `component::binary_sensor::entity_component::gas::state::on` | Händelse upptäckt | Kontextmål separat; ej alias-TM |
| `component::ohme::config::step::reconfigure::data::password` | `common::config_flow::data::password` | Lösenord | Ägarmatch |
| `component::shelly::entity::sensor::gas_detected::state_attributes::options::state::heavy` | `component::shelly::entity::sensor::gas_detected::state::heavy` | Kraftig | Ägarmatch |
| `component::shelly::entity::sensor::gas_detected::state_attributes::options::state::mild` | `component::shelly::entity::sensor::gas_detected::state::mild` | Mild | Ägarmatch |
| `component::shelly::entity::sensor::gas_detected::state_attributes::options::state::none` | `component::shelly::entity::sensor::gas_detected::state::none` | Ingen | Ägarmatch |
| `component::shelly::entity::sensor::gas_detected::state_attributes::options::state::test` | `component::shelly::entity::sensor::gas_detected::state::test` | Test | Ägarmatch |
| `component::shelly::entity::sensor::self_test::state_attributes::options::state::completed` | `component::shelly::entity::sensor::self_test::state::completed` | Slutförd | Ägarmatch |
| `component::shelly::entity::sensor::self_test::state_attributes::options::state::not_completed` | `component::shelly::entity::sensor::self_test::state::not_completed` | Ej slutförd | Ägarmatch |
| `component::shelly::entity::sensor::self_test::state_attributes::options::state::pending` | `component::shelly::entity::sensor::self_test::state::pending` | Väntar | Ägarmatch |
| `component::shelly::entity::sensor::self_test::state_attributes::options::state::running` | `component::shelly::entity::sensor::self_test::state::running` | Körs | Ägarmatch |
| `component::vodafone_station::config::step::reauth_confirm::data_description::password` | `component::vodafone_station::config::step::user::data_description::password` | Lösenordet till din Vodafone Station. | Ägarmatch |

## 51 historiskt ändrade måltexter

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::ohme::services::set_price_cap::fields::config_entry::description` | Ohme-konfigurationsposten som laddningsintervallen ska hämtas från. / Ohme-konfigurationsposten som laddningsplatser ska returneras för. | Ohme-konfigurationsposten som laddningsintervallen ska hämtas från. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::config::step::user::data_description::baichuan_port` | Grundläggande serviceport som används för att ansluta till Reolink-enheten via TCP. Standardvärdet är 9000, om det inte har ändrats manuellt i Reolinks skrivbordsklient. / Porten för 'grundläggande service' för att ansluta till Reolink-enheten via TCP. Normalt '9000' om det inte ändrats manuellt i Reolinks skrivbordsklient. | Grundläggande serviceport som används för att ansluta till Reolink-enheten via TCP. Standardvärdet är 9000, om det inte har ändrats manuellt i Reolinks skrivbordsklient. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::homee::entity::binary_sensor::leak_alarm::name` | Läcka / Läckage | Läckage | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::homee::entity::binary_sensor::load_alarm::name` | Belastning / Last | Belastning | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::homee::entity::binary_sensor::malfunction::name` | Fel / Funktionsfel | Funktionsfel | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::homee::entity::binary_sensor::overload::name` | Överbelastning / Överlast | Överbelastning | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::snoo::entity::switch::hold::name` | Nivå-lås / Nivålås | Nivålås | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_dog_cat::name` | Djur som korsar linjen {zone_name} / Gränslinje {zone_name} djur | Djur som korsar linjen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_dog_cat::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_dog_cat::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_person::name` | Gränslinje {zone_name} person / Person som korsar linjen {zone_name} | Person som korsar linjen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_person::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_person::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_vehicle::name` | Fordon som korsar linjen {zone_name} / Gränslinje {zone_name} fordon | Fordon som korsar linjen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_vehicle::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::crossline_vehicle::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::forgotten_item::name` | Kvarlämnat föremål i zonen {zone_name} / Objekt glömt {zone_name} | Kvarlämnat föremål i zonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::forgotten_item::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::forgotten_item::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_dog_cat::name` | Djur i intrångszonen {zone_name} / Intrång {zone_name} djur | Djur i intrångszonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_dog_cat::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_dog_cat::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_person::name` | Intrång {zone_name} person / Person i intrångszonen {zone_name} | Person i intrångszonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_person::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_person::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_vehicle::name` | Fordon i intrångszonen {zone_name} / Intrång {zone_name} fordon | Fordon i intrångszonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_vehicle::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::intrusion_vehicle::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_dog_cat::name` | Djur som dröjer sig kvar i zonen {zone_name} / Kvardröjning {zone_name} djur | Djur som dröjer sig kvar i zonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_dog_cat::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_dog_cat::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_person::name` | Kvardröjning {zone_name} person / Person som dröjer sig kvar i zonen {zone_name} | Person som dröjer sig kvar i zonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_person::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_person::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_vehicle::name` | Fordon som dröjer sig kvar i zonen {zone_name} / Kvardröjning {zone_name} fordon | Fordon som dröjer sig kvar i zonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_vehicle::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::linger_vehicle::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::taken_item::name` | Föremål borttaget från zonen {zone_name} / Objekt taget {zone_name} | Föremål borttaget från zonen {zone_name} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::taken_item::state::off` | Ingen händelse / Klar | Ingen händelse | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::reolink::entity::binary_sensor::taken_item::state::on` | Detekterad / Händelse upptäckt | Händelse upptäckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::heos::exceptions::unsupported_media_content_id::message` | Media_content_id stöds inte: {media_content_id} / media_content_id stöds inte: {media_content_id} | media_content_id stöds inte: {media_content_id} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::snoo::entity::event::event::state_attributes::event_type::state::activity` | Aktivitetsknapp nedtryckt / Aktivitetstryck | Aktivitetsknapp nedtryckt | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::snoo::entity::event::event::state_attributes::event_type::state::long_activity_press` | Långt aktivitetstryck / Långt tryck på aktivitetsknappen | Långt tryck på aktivitetsknappen | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::shelly::entity::sensor::self_test::state::pending` | Väntande / Väntar | Väntar | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::shelly::entity::sensor::self_test::state_attributes::options::state::pending` | Väntande / Väntar | Väntar | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::accuweather::exceptions::current_conditions_update_error::message` | Det gick inte att hämta aktuellt väder från AccuWeather-API:et: {error} / Ett fel inträffade vid hämtning av väderdata från AccuWeather API: {error} | Det gick inte att hämta aktuellt väder från AccuWeather-API:et: {error} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::accuweather::exceptions::forecast_update_error::message` | Det gick inte att hämta väderprognosen från AccuWeather-API:et: {error} / Ett fel inträffade vid hämtning av väderprognosdata från AccuWeather API: {error} | Det gick inte att hämta väderprognosen från AccuWeather-API:et: {error} | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::airly::exceptions::no_station::message` | Ett fel uppstod när data hämtades från Airly-API:et för {entry}: det finns inga mätstationer i området. / Ett fel uppstod vid hämtning av data från Airly-API:et för {entry}: inga mätstationer i detta område | Ett fel uppstod när data hämtades från Airly-API:et för {entry}: det finns inga mätstationer i området. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::cast::config::step::config::data_description::known_hosts` | Ange värdnamn eller IP-adresser för enheter med Google Cast om de inte hittas via mDNS. / Värdnamn eller IP-adresser för cast-enheter, använd om mDNS-upptäckt inte fungerar | Ange värdnamn eller IP-adresser för enheter med Google Cast om de inte hittas via mDNS. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::cast::options::step::basic_options::data_description::known_hosts` | Värdnamn eller IP-adresser för cast-enheter, använd om mDNS-upptäckt inte fungerar | Ange värdnamn eller IP-adresser för enheter med Google Cast om de inte hittas via mDNS. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |
| `component::vodafone_station::config::step::reauth_confirm::data_description::password` | Lösenordet för din Vodafone-station. / Lösenordet till din Vodafone Station. | Lösenordet till din Vodafone Station. | Historiskt mål jämfört och kontrollerat mot aktuell källa och UI-kontext; behålls. |

## 5 äldre poster utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::smartthings::issues::deprecated_binary_valve::description` | The valve binary sensor {entity_name} (`{entity_id}`) is deprecated and will be removed in the future. A valve entity with controls is available and should be used going forward. Please update your dashboards, templates accordingly and disable the entity to fix this issue. | Den binära ventilsensorn {entity_name} (`{entity_id}`) är utfasad och kommer att tas bort i framtiden. En ventilentitet med kontroller finns tillgänglig och bör användas framöver. Uppdatera dina kontrollpaneler och mallar i enlighet med detta och inaktivera denna entitet för att åtgärda problemet. | Äldre post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::issues::deprecated_binary_valve::title` | Valve binary sensor deprecated | Binär ventilsensor är utfasad | Äldre post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::ohme::config::abort::reconfigure_successful` | Reconfiguration was successful | Omkonfigureringen lyckades | Äldre post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::cast::options::step::basic_options::data_description::known_hosts` | Hostnames or IP addresses of cast devices, use if mDNS discovery is not working | Ange värdnamn eller IP-adresser för enheter med Google Cast om de inte hittas via mDNS. | Äldre post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |
| `component::lamarzocco::entity::select::prebrew_infusion_select::state::prebrew_enabled` | Prebrew | Förbryggning | Äldre post utan aktiv källväg; lämnas omarkerad och utanför verifierad TM. |

## Fortsättning

Nästa råposition: **33 398**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
