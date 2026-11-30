# Home Assistant Core – granskning av Lokalise-batch 0216

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`  
**Köpositioner:** Lokalise-indexets råpositioner 26 438–26 557; detta är inte räknat som antal kvarvarande aktiva poster.

## Omfattning och kontroll

- 120 nycklar hämtades från Lokalise och jämfördes med aktuell Core-källa. 55 hade direkt källtext, 63 var referenser och två saknade aktuell källväg (historiska poster, tidigare dokumenterade).
- Alla 63 referenslänkar mot 32 unika ägarnycklar kontrollerades via Lokalise API: engelsk källa och svensk text matchade. Ändringen av avlarmningstexten uppdaterades automatiskt i dess alias och verifierades också.
- 7 nycklar hade tidigare rapportdokumentation; de kontrollerades mot nuvarande källa/livevärde. De övriga direktnycklarna granskades i denna batch.
- 0 tomma mål, 0 pluralposter och 0 platshållarmissar. De två historiska posterna behålls utanför verifierade aktuella TM-poster.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga träffar. Hunspell flaggade `avlarmning` trots belagd svensk användning; ordet lades till i båda ordböckerna och regressionstesterna. Kvarvarande träffar `humidity`/`device` är platshållarnamn, inte svensk löptext. Sv-SE-testsviten passerar (22 tester).

## Ändringar sparade i Lokalise

| Fullständig nyckel | Före | Efter | Skäl |
|---|---|---|---|
| `component::template::config::step::alarm_control_panel::data::disarm` | Åtgärd vid avlarmning | Åtgärder vid avlarmning | Källan anger flera åtgärder; rättar singularformen till plural. |
| `component::template::options::step::alarm_control_panel::data::disarm` | Åtgärd vid avlarmning | Åtgärder vid avlarmning | Referensaliaset ska följa den pluralform som används i den gemensamma källtexten. |
| `component::weheat::entity::sensor::ch_inlet_temperature::name` | Centralvärme tilloppstemperatur | Tilloppstemperatur för centralvärmen | Gör den tekniska sammansättningen idiomatisk svenska utan att ändra mätstorheten. |
| `component::weheat::entity::sensor::dhw_bottom_temperature::name` | VVB bottentemperatur | Varmvattentemperatur i botten | Tydliggör att det gäller temperaturen i den nedre delen av varmvattenberedaren; undviker den svårtolkade telegramstilen ”VVB bottentemperatur”. |
| `component::weheat::entity::sensor::dhw_top_temperature::name` | VVB topptemperatur | Varmvattentemperatur i toppen | Parallell och naturlig formulering för varmvattenberedarens övre temperaturmätning. |
| `component::weheat::entity::sensor::electricity_used::name` | Förbrukad el | Elförbrukning | Etablerat och kort svenskt namn för mätvärdet Electricity used. |
| `component::weheat::entity::sensor::heat_pump_state::state::dhw` | Uppvärmning VVB | Värmer varmvatten | Gör driftstatusen idiomatisk och behåller den engelska betydelsen Heating DHW. |
| `component::climate::exceptions::humidity_out_of_range::message` | Angiven fuktighet {humidity} är inte giltig. Accepterat intervall är {min_humidity} till {max_humidity}. | Angiven luftfuktighet {humidity} är inte giltig. Godkänt intervall är {min_humidity} till {max_humidity}. | Luftfuktighet är den precisa svenska termen för humidity i klimatinställningar; samtliga platshållare bevaras. |
| `component::reolink::entity::select::package_tone::name` | Hub-ringsignal för paket | Paketringsignal på hubben | Gör etiketten naturligare på svenska; kontexten anger ringsignalen som hubben spelar vid paketnotiser. |
| `component::totalconnect::exceptions::disarm_failed::message` | Det gick inte att avaktivera {device} | Det gick inte att avaktivera larmsystemet {device} | Gör objektet för avaktiveringen tydligt och bevarar enhetsplatshållaren. |
| `component::totalconnect::exceptions::disarm_invalid_code::message` | Användarkoden är ogiltig, avaktiverades inte | Användarkoden är ogiltig. Larmet avaktiverades inte. | Gör felmeddelandets två led idiomatiska och fullständiga på svenska. |
| `component::tesla_fleet::entity::select::default_real_mode::state::backup` | Säkerhetskopia | Reservkraft | I Teslas driftlägesväljare betyder Backup reservkraftsfunktionen, inte en säkerhetskopia av data. |

## Referenser

63 referensmål verifierades live; se `2026-11-30-reviewed-core-gap-0216-position-26438-26557-references.json` för ägare, mål, ID:n och bekräftade värden.

## TMX och artefakter

Kanonisk Home Assistant TMX uppdaterades med 118 aktuella, API-lästa EN/SV-par; samtliga korrekta nycklar ersätter äldre mål vid behov. Validering: 60 651 unika poster, giltig TMX 1.4/proveniens och inga valideringsfel. SHA-256: `51ad4dfa6dc1b0370723bbcf5734873f93a3c7d3f4f9105d2a3e0130dbc31cee`.

Fullständiga granskade rader finns i `2026-11-30-reviewed-core-gap-0216-position-26438-26557-review.json`; API-sparningar i `...-readback.json`; TMX-inmatning i `...-tmx-manifest.json`.

## Räkning framåt

Råindexet innehåller både arkiverade/dolda nycklar och aktiva nycklar; äldre rapporter använder dessutom inte alltid samma positioneringsmetod. Därför räknas inte denna batch som ett löpnummer för återstående arbete. Räkning av helt ogranskade nycklar ska bygga på fullständiga nycklar i samtliga tidigare rapportformat och färsk aktiv Lokalise-lista; en verifierad total finns ännu inte. Granskningen fortsätter.
