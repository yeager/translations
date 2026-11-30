# Home Assistant Core – granskning av Lokalise-batch 0217

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`  
**Köpositioner:** råindexpositioner 26 558–26 677.

## Omfattning och kontroller

- 120 nycklar granskades mot aktuell Core-källa: 73 direkta källsträngar, 32 referenser och 15 historiska nycklar utan aktuell källväg. De historiska nycklarna fanns redan i rapporterna; de behölls dokumenterade utanför aktuell TM.
- 19 nycklar hade tidigare granskningsspår: fyra aktiva nycklar återkontrollerades mot aktuell källa och livevärde, och 15 saknade aktuell källväg.
- Samtliga 32 referenser verifierades via Lokalise API mot 23 unika ägare; engelsk källa och svensk text matchade. Referensalias följde ägarvärdena efter ändring.
- Tomma mål, pluralrader och platshållarmissar: 0. `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga träffar.
- Hunspell-markeringarna var egennamn/kod/platshållare (bland annat `Zigbee`, `{model}` och `{assist_satellite_domain}`); svensk löptextens saknade form `avlarmning` lades till batch 0216 och verifierades separat.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Skäl |
|---|---|---|---|
| `component::tesla_fleet::entity::number::backup_reserve_percent::name` | Reserv för reservkraft | Reservnivå för reservkraft | Det är procentandelen som reserveras för reservkraft; nuvarande formulering upprepar reserv och blir otydlig. |
| `component::tesla_fleet::entity::number::off_grid_vehicle_charging_reserve_percent::name` | Ödriftsreserv | Reserv vid ödrift | Använder etablerad svensk energiterm för off-grid-drift och tar bort den svårtydda sammansättningen ödriftsreserv. |
| `component::smlight::entity::update::zigbee_update::name` | Zigbee-firmware | Fast programvara för Zigbee | Ersätter onödig engelska i användarsynlig firmware-etikett med svensk term. |
| `component::homeassistant_yellow::options::abort::unsupported_firmware` | Radions firmware på din {model} kunde inte fastställas. Se till att ingen annan integration eller app för närvarande försöker kommunicera med enheten. | Det gick inte att fastställa vilken fast programvara radion på {model} använder. Kontrollera att ingen annan integration eller app kommunicerar med enheten. | Använder svensk term för firmware och naturligare meningsbyggnad; saknar här avsiktligt Docker/VM-delen som inte finns i denna kortare källsträng. |
| `component::humidifier::exceptions::humidity_out_of_range::message` | Angiven fuktighet {humidity} är inte giltig. Accepterat intervall är {min_humidity} till {max_humidity}. | Angiven luftfuktighet {humidity} är inte giltig. Godkänt intervall är {min_humidity} till {max_humidity}. | Luftfuktighet är den precisa svenska termen i luftfuktarkontext; alla platshållare bevaras. |
| `component::iskra::entity::sensor::non_resettable_counter_1::name` | Ej återställbar räknare 1 | Icke nollställbar räknare 1 | Non-resettable avser att mätarens räknare inte kan nollställas; återställbar betyder i första hand restore/återställa. |
| `component::iskra::entity::sensor::non_resettable_counter_2::name` | Ej återställbar räknare 2 | Icke nollställbar räknare 2 | Non-resettable avser att mätarens räknare inte kan nollställas; återställbar betyder i första hand restore/återställa. |
| `component::iskra::entity::sensor::non_resettable_counter_3::name` | Ej återställbar räknare 3 | Icke nollställbar räknare 3 | Non-resettable avser att mätarens räknare inte kan nollställas; återställbar betyder i första hand restore/återställa. |
| `component::iskra::entity::sensor::non_resettable_counter_4::name` | Ej återställbar räknare 4 | Icke nollställbar räknare 4 | Non-resettable avser att mätarens räknare inte kan nollställas; återställbar betyder i första hand restore/återställa. |
| `component::iskra::entity::sensor::resettable_counter_1::name` | Återställbar räknare 1 | Nollställbar räknare 1 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_2::name` | Återställbar räknare 2 | Nollställbar räknare 2 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_3::name` | Återställbar räknare 3 | Nollställbar räknare 3 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_4::name` | Återställbar räknare 4 | Nollställbar räknare 4 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_5::name` | Återställbar räknare 5 | Nollställbar räknare 5 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_6::name` | Återställbar räknare 6 | Nollställbar räknare 6 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_7::name` | Återställbar räknare 7 | Nollställbar räknare 7 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::iskra::entity::sensor::resettable_counter_8::name` | Återställbar räknare 8 | Nollställbar räknare 8 | Resettable avser att mätarens räknare kan nollställas; nollställa är tydligare än den bredare termen återställa. |
| `component::solarlog::config::step::password::data_description::password` | Lösenordet för den allmänna användaren av din Solar-Log-enhet. | Lösenordet för standardanvändaren på din Solar-Log-enhet. | General user avser standardanvändaren, inte en ”allmän” användare; formuleringen blir naturlig svenska. |
| `component::assist_pipeline::issues::assist_in_progress_deprecated::fix_flow::step::confirm_disable_entity::description` | Den pågående binära sensorn {integration_name} `{entity_id}` är utfasad. 

Migrera din konfiguration för att använda motsvarande entitet `{assist_satellite_domain}` och tryck sedan på Bekräfta för att inaktivera den pågående binära sensorn och åtgärda det här problemet. | Binärsensorn för pågående assistans i {integration_name} (`{entity_id}`) är utfasad.

Migrera konfigurationen så att den använder motsvarande entitet för `{assist_satellite_domain}`. Välj sedan **Skicka** för att inaktivera binärsensorn och åtgärda problemet. | Klargör vad sensorn mäter, behåller alla platshållare och återger Submit som den konkreta UI-åtgärden Skicka i stället för Bekräfta. |
| `component::assist_pipeline::issues::assist_in_progress_deprecated::title` | {integration_name} pågående binära sensorer är utfasade | {integration_name}: binärsensorer för pågående assistans är utfasade | Gör den engelska modifieringen tydlig på svenska: sensorerna visar pågående assistans och är utfasade. |

## Referenser och TMX

Alla 32 referensmål matchade live-ägarnas svenska och engelska; se `2026-11-30-reviewed-core-gap-0217-position-26558-26677-references.json`.
Kanonisk HA-TMX uppdaterad med 105 aktuella EN/SV-par och validerad: 60 745 enheter. SHA-256 `16c42305e7fdd9dacbd4d1593de9338fc611c2c75613f50b59c9155c45fb1332`.

Fullständiga beslut och 120 rader: `2026-11-30-reviewed-core-gap-0217-position-26558-26677-review.json`; API-återläsning, referenser, QA och TMX-manifest finns i motsvarande filer.

## Räkning framåt

Kvar-räkningen är fortsatt indragen tills hela aktuella nyckelistan kan matchas mot fullständiga nycklar i samtliga tidigare rapportformat. Nästa råindexposition är 26 678; detta säger inte hur många ogranskade nycklar som återstår.
