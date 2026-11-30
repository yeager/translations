# Home Assistant Core – granskning av Lokalise-batch 0220

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`  
**Köpositioner:** råindexpositioner 26 918–27 037.

## Omfattning och kontroller

- 120 poster granskades: 51 direkta källsträngar, 42 referensalias och 27 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 32 av nycklarna hade äldre granskningsspår; historiska poster kontrollerades mot fullständiga nycklar.
- Alla 42 referenser jämfördes live med sina 24 unika ägare; EN och SV matchade.
- 23 rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler: rent. svengelska flaggade endast `task` i formatplatshållaren `{task}`.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::habitica::exceptions::not_enough_mana::message` | Kan inte tilldela färdighet, inte tillräckligt med mana. Din karaktär har {mana}, men färdigheten kostar {cost}. | Det gick inte att använda färdigheten: för lite mana. Din karaktär har {mana}, men färdigheten kostar {cost}. | ”Cast” betyder att använda/utföra färdigheten i spelet, inte att tilldela den. |
| `component::habitica::exceptions::skill_not_found::message` | Kan inte tilldela färdighet, din karaktär har inte färdigheten eller besvärjelsen {skill}. | Det gick inte att använda färdigheten: din karaktär saknar färdigheten eller besvärjelsen {skill}. | Rättar ”tilldela” till att använda en färdighet och gör felmeddelandet idiomatiskt. |
| `component::habitica::exceptions::task_not_found::message` | Kan inte slutföra åtgärden, kunde inte hitta uppgiften {task} | Det gick inte att slutföra åtgärden eftersom uppgiften {task} inte kunde hittas. | Gör felmeddelandet till en fullständig, naturlig mening. |
| `component::habitica::selector::skill_select::options::backstab` | Skurk: Rygghugg | Rövare: Rygghugg | Habitica-klassen Rogue återges som rövare i svensk fantasyterminologi; övriga klassnamn bevaras i samma format. |
| `component::habitica::selector::skill_select::options::fireball` | Magiker: Explosion av eld | Magiker: Eldexplosion | Kort och idiomatisk namnform för färdigheten Burst of flames. |
| `component::habitica::selector::skill_select::options::pickpocket` | Skurk: Ficktjuv | Rövare: Ficktjuv | Habitica-klassen Rogue återges konsekvent som rövare. |
| `component::habitica::selector::skill_select::options::smash` | Krigare: Brutalt slag | Krigare: Brutalt slag | Behåller begriplig klass- och färdighetsform. |
| `component::habitica::services::cast_skill::description` | Använder en färdighet eller besvärjelse från din Habitica-karaktär på en specifik uppgift för att påverka dess framsteg eller status. | Använder en färdighet eller besvärjelse för en viss uppgift i din Habitica-karaktärs namn, vilket påverkar uppgiftens förlopp eller status. | Tydliggör vem som använder färdigheten och undviker ”på en uppgift”, som låter som en fysisk placering. |
| `component::habitica::services::cast_skill::fields::config_entry::description` | Välj den Habitica-karaktär som ska tilldelas färdigheten. | Välj den Habitica-karaktär som ska använda färdigheten. | Källan avser karaktären vars färdighet ska användas; nuvarande ”tilldelas färdigheten” ändrar betydelsen. |
| `component::habitica::services::cast_skill::fields::task::description` | Namnet (eller uppgifts-ID) på den uppgift som du vill rikta färdigheten eller besvärjelsen mot. | Ange namnet (eller uppgifts-ID:t) för uppgiften som färdigheten eller besvärjelsen ska användas på. | Gör fältbeskrivningen tydligare och rättar bestämd form av ID. |
| `component::habitica::services::cast_skill::name` | Casta en färdighet | Använd en färdighet | Svenskt verb i stället för ”casta”; passar tjänstens handling. |
| `component::enphase_envoy::options::step::init::data::disable_keep_alive` | Använd alltid en ny anslutning när du begär data från Envoy. Kan lösa kommunikationsproblem med vissa Firmwares för Envoy. | Använd alltid en ny anslutning när du hämtar data från Envoy. Det kan lösa kommunikationsproblem med vissa versioner av Envoys fasta programvara. | ”Firmware” översätts; svensk term och naturligare meningsbyggnad. |
| `component::teslemetry::entity::sensor::island_status::name` | Ö-status | Ödriftsstatus | Sensorstatusen beskriver om Powerwall är frånkopplad från elnätet (islanding), inte en generell status för en ö. |
| `component::teslemetry::entity::sensor::island_status::state::off_grid` | Ödrift | Frånkopplad från elnätet | Off-grid återges konkret; ”ödrift” är oklart i denna statusetikett. |
| `component::teslemetry::entity::sensor::island_status::state::off_grid_intentional` | Ödrift avsiktligen | Avsiktligt frånkopplad från elnätet | Behåller distinktionen intentional och klargör vad som är frånkopplat. |
| `component::teslemetry::entity::sensor::island_status::state::off_grid_unintentional` | Ödrift oavsiktligen | Oavsiktligt frånkopplad från elnätet | Behåller distinktionen unintentional och klargör vad som är frånkopplat. |
| `component::teslemetry::entity::sensor::island_status::state::on_grid` | Nätansluten | Ansluten till elnätet | Gör den motsatta statusen parallell med de svenska frånkopplingsstatusarna. |
| `component::azure_event_hub::options::step::init::data::send_interval` | Intervall mellan att skicka batcher till hubben. | Intervall mellan sändning av batcher till hubben. | Korrigerar onaturlig konstruktion ”mellan att skicka”. |
| `component::tesla_fleet::config::abort::reauth_account_mismatch` | Kontot för omautentisering stämmer inte överens med det ursprungliga kontot | Kontot som används för autentisering på nytt är inte samma som det ursprungliga kontot. | Ersätter svengelska ”omautentisering” med tydlig svensk fras. |
| `component::home_connect::entity::binary_sensor::charging_connection::name` | Anslutning för laddare | Laddningsanslutning | Sensor avser anslutning för laddning, inte en separat laddare. |
| `component::home_connect::entity::binary_sensor::dust_box_inserted::name` | Dammbehållare | Dammbehållare insatt | Namnet beskriver binärsensorns tillstånd; kompletterar vad som är insatt. |
| `component::home_connect::entity::binary_sensor::dust_box_inserted::state::off` | Ej insatt | Inte insatt | Korrekt tillstånd för behållaren. |
| `component::home_connect::entity::binary_sensor::dust_box_inserted::state::on` | Insatt | Insatt | Korrekt tillstånd för behållaren. |

## Osäkert fall

- `component::home_connect::entity::binary_sensor::chiller_door::name` (”Chiller door” → ”Kylardörr”): möjlig precisering till ”Kylutrymmets dörr” avvaktas eftersom den exakta apparattypen/modellkontexten inte framgår tillräckligt av källan. Ingen ändring sparades.

## Historiska källfrånvarande nycklar

27 äldre nycklar saknar källväg i aktuell Core. De fullständiga nycklarna, engelska och svenska tidigare texter samt uppföljningsstatus finns i `review.json`; de hålls utanför verifierad TM tills källhistoriken kontrollerats.

## Home Assistant-minnet och underlag

TMX uppdaterades med 93 aktuella poster och validerar med 60 948 enheter. SHA-256: `69ad57d32ea62874809ce5213362227f6687f85994ea550db75444f1dca3999a`. Manifest och API-återläsning visar skillnaden mellan befintliga/live-verifierade par och de 23 lokalt granskade och sparade rättelserna.

Nästa råindexposition: **27 038**. Detta är en arbetsmarkör, inte ett antal ogranskade nycklar. Full kvar-räkning inväntar avstämning av alla fullständiga nycklar mot äldre rapporter.
