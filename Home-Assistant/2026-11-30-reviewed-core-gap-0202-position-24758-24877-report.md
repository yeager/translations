# Home Assistant Core – granskning batch 202

**Lokalise-positioner:** 24 758–24 877 (120 nycklar)  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`  
**Ändringar i blocket:** 16 korrigeringar sparade och lästa tillbaka via API.  
**Retroaktiva ändringar:** 2 andra strängar uppdaterade och verifierade via API.  
**Omfattning:** 51 direkta källmatchningar, 58 referensnycklar (58/58 länkar stämmer live mot 37 ägare) och 11 äldre källvägar. Samtliga 11 äldre vägar har en exakt aktuell engelsk/svensk motsvarighet; de verifierades live.  
**Kontroller:** tomma mål 0, pluralposter 0, platshållaravvikelser 0; svlang skrivregler passerade och Hunspell flaggade inga vanliga svenska ord.  
**TM:** 63 555 poster; SHA-256 `f37f26020aa7e8b30de67115f90c38e4a15dadfdc77ae7f302c038051833542d`.  
**Behörighet:** Granskningsflaggorna lämnades orörda eftersom Lokalise-kontot saknar review-behörighet.

## Ändrade strängar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 24758 | `component::tessie::entity::select::climate_state_seat_fan_front_right::name` | Säteskylare höger | **Kylning av höger säte** | Källan avser en funktion för säteskylning, inte en fristående kylare. Samordnas med motsvarande vänsteretikett. |
| 24766 | `component::mealie::config::step::reauth_confirm::description` | Autentisera dig igen med Mealie. | **Autentisera dig på nytt med Mealie.** | Idiomatisk svensk instruktion. |
| 24771 | `component::israel_rail::config::step::user::description` | Ange start- och slutstation för din anslutning från den angivna listan | **Välj start- och slutstation för resan i listan.** | ”Anslutning från listan” är felaktig betydelse; användaren väljer resans stationer. |
| 24811 | `component::doorbird::config::step::reauth_confirm::description` | Autentisera DoorBird-enheten {name} igen på {host} | **Autentisera DoorBird-enheten {name} på {host} igen.** | Rättade ordföljd och lade till avslutande punkt. |
| 24829 | `component::lifx::services::effect_sky::description` | Startar en firmware-baserad effekt på LIFX taklampor som animerar en himmelsscen över enheten. | **Startar en effekt i den inbyggda programvaran på taklampor från LIFX som animerar ett himmelsmotiv över hela lampan.** | ”Firmware-baserad” och ”över enheten” är onaturliga; LIFX Ceiling är en taklampsmodell. |
| 24830 | `component::lifx::services::effect_sky::fields::cloud_saturation_max::description` | Den maximala molnmättnaden för himmelstypen Moln. | **Molnens högsta färgmättnad för himmelstypen Clouds.** | Saturation avser färgmättnad. Clouds är det bokstavliga värdet i sky_type-väljaren. |
| 24831 | `component::lifx::services::effect_sky::fields::cloud_saturation_max::name` | Maximal molnmättnad | **Högsta färgmättnad för moln** | Tydliggör att inställningen avser färg. |
| 24832 | `component::lifx::services::effect_sky::fields::cloud_saturation_min::description` | Den minsta molnmättnaden för himmelstypen Moln. | **Molnens lägsta färgmättnad för himmelstypen Clouds.** | Saturation avser färgmättnad. Clouds är det bokstavliga värdet i sky_type-väljaren. |
| 24833 | `component::lifx::services::effect_sky::fields::cloud_saturation_min::name` | Minsta molnmättnad | **Lägsta färgmättnad för moln** | Tydliggör att inställningen avser färg. |
| 24834 | `component::lifx::services::effect_sky::fields::palette::description` | Lista med 1 till 6 färger som värden för nyans (0-360), mättnad (0-100), ljusstyrka (0-100) och Kelvin (1500-9000) som ska användas för denna effekt. | **En lista med 1–6 färger, där varje färg anges med nyans (0–360), mättnad (0–100), ljusstyrka (0–100) och färgtemperatur i kelvin (1 500–9 000). Används för den här effekten.** | Rättade meningsbyggnad, svensk intervalltypografi och förklarade färgvärdenas uppbyggnad. |
| 24837 | `component::lifx::services::effect_sky::fields::power_on::name` | Ström på | **Slå på lampor** | Fältet anger om avstängda lampor ska slås på innan effekten startar. |
| 24840 | `component::lifx::services::effect_sky::fields::speed::description` | Anger hur lång tid himmelstyperna Sunrise och Sunset tar att slutföra. För himmelstypen Clouds anger den i stället molnens hastighet över enheten. 0 spelar upp effekten en gång under den angivna tiden. | **Anger hur lång tid himmelstyperna Sunrise och Sunset tar att spelas upp. För skytypen Clouds anger det i stället hur snabbt molnen rör sig över lampan. Värdet 0 spelar upp effekten en gång under den angivna varaktigheten, som då måste anges.** | Rättade referensen till hastighetsfältet och tog med kravet på att ange varaktighet när värdet är 0. Enumvärdena Sunrise, Sunset och Clouds bevaras. |
| 24842 | `component::lifx::services::effect_sky::name` | Sky-effekt | **Himmelseffekt** | Naturlig svensk sammansättning. |
| 24853 | `component::script::issues::validation_failed_blueprint::description` | Det gick inte att konfigurera blueprint-skriptet ”{name}” ({entity_id}).<br><br>Fel: ”{error}”.<br><br>För att åtgärda det här felet, [ändra skriptet]({edit}) för att korrigera det, spara och ladda sedan om skriptkonfigurationen. | **Det gick inte att konfigurera blueprint-skriptet ”{name}” (`{entity_id}`).<br><br>Fel: `{error}`.<br><br>Åtgärda felet genom att [redigera skriptet]({edit}) och rätta konfigurationen. Spara sedan och ladda om skriptkonfigurationen.** | Bevarade kodformateringen kring entitets-ID och felvärde och gjorde instruktionen mer idiomatisk. |
| 24855 | `component::script::issues::validation_failed_schema::description` | Skriptet ”{name}” (`{entity_id}`) är inte aktivt eftersom konfigurationen har fel.<br><br>Fel: ”{error}”.<br><br>För att åtgärda detta fel, [redigera skriptet]({edit}) för att korrigera det, spara sedan och ladda om skriptkonfigurationen. | **Skriptet ”{name}” (`{entity_id}`) är inte aktivt eftersom konfigurationen innehåller fel.<br><br>Fel: `{error}`.<br><br>Åtgärda felet genom att [redigera skriptet]({edit}) och rätta konfigurationen. Spara sedan och ladda om skriptkonfigurationen.** | Bevarade kodformateringen och rättade idiomatik och instruktion. |
| 24857 | `component::script::issues::validation_failed_sequence::description` | Skriptet ”{name}” (`{entity_id}`) är inte aktivt eftersom dess sekvens inte kunde ställas in.<br><br>Fel: ”{error}”.<br><br>För att åtgärda detta fel, [redigera skriptet]({edit}) för att korrigera det, spara sedan och ladda om skriptkonfigurationen. | **Skriptet ”{name}” (`{entity_id}`) är inte aktivt eftersom sekvensen inte kunde konfigureras.<br><br>Fel: `{error}`.<br><br>Åtgärda felet genom att [redigera skriptet]({edit}) och rätta konfigurationen. Spara sedan och ladda om skriptkonfigurationen.** | Bevarade kodformateringen och rättade ”ställa in” i konfigurationssammanhang. |

## Retroaktiva korrigeringar

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::tessie::entity::select::climate_state_seat_fan_front_left::name` | Vänster sätesfläkt | **Kylning av vänster säte** | Synkar vänsteretiketten retroaktivt med den granskade högeretiketten; källan avser funktionen för säteskylning, inte en fristående kylare. |
| `component::lifx::services::paint_theme::fields::power_on::name` | Ström på | **Slå på lampor** | Rättar den felaktiga översättningen ”Ström på”; samma LIFX-tjänstfält betyder att lampor ska slås på. |

## Äldre källvägar och referenser

De 11 äldre nyckelvägarna saknas som egna poster i dagens Core-källa men har alla en aktuell ägarnyckel med exakt samma engelska och svenska text. De hålls dokumenterade med status `source-path-follow-up` så att den historiska nyckeln går att spåra. Alla 58 aktiva referenslänkar kontrollerades live; varje länk hade samma engelska och svenska värde som sin ägare.

## Oförändrade strängar och uppföljning

35 direkta källmatchningar granskades utan textändring. Rader och källträffar finns i `review.json`, `reviewed-no-change.json`, `historic-equivalents.json` och `resolved-refs.json`; samlad validering finns i `qa.json`.

Nästa position: 24 878 av 77 854; 52 977 nycklar återstår.
