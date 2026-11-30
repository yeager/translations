# Home Assistant Core – granskning av Lokalise-batch 0229

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 998–28 117.

## Omfattning och kontroller

- 120 poster granskades: 81 direkta strängar, 37 referenser och 2 äldre nycklar vars källväg saknas i aktuell Core.
- Nio nycklar hade tidigare granskningsspår. Alla 37 referenser verifierades live mot 31 ägare.
- Sju rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska gav inga träffar.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::lg_thinq::entity::sensor::rinse_level::name` | Nivå i sköljmedelsbehållare | Spolglansnivå i behållaren | Rinse aid i diskmaskin är spolglans; det ska inte blandas ihop med sköljmedel för tvätt. |
| `component::lg_thinq::entity::sensor::softening_level::name` | Sköljmedelsnivå | Vattenavhärdningsnivå | Softening level i diskmaskin gäller vattenavhärdning med salt, inte textilsköljmedel. |
| `component::lg_thinq::entity::sensor::used_time::name` | Vattenfilter användning | Vattenfiltrets användningstid | Källan avser hur länge vattenfiltret har använts; nuvarande ”användning” är en felaktig nominalkonstruktion. |
| `component::lg_thinq::entity::sensor::yeast_info::state::weizen` | Vete | Veteöl | Weizen är ett vetebjöl; ”vete” ensam anger råvaran och tappar ölstilen. |
| `component::lg_thinq::entity::sensor::total::name` | Total tid | Sammanlagd tid | Naturligare svensk etikett än ordagrann ”total tid”. |
| `component::lg_thinq::entity::sensor::total_for_location::name` | {location} total tid | {location}: sammanlagd tid | Gör den platsbaserade etiketten grammatisk och bevarar variabeln. |
| `component::lg_thinq::entity::sensor::total_pollution_level::name` | Generell luftkvalitet | Samlad luftkvalitet | Overall air quality återges som samlad luftkvalitet i sensoröversikten. |

## Uppföljning

Två tidigare dokumenterade nycklar saknar källväg i aktuell Core och hålls utanför verifierad TM. Se fullständiga nycklar och historisk text i `review.json`.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 118 aktuella par och validerad med 61 942 enheter. SHA-256: `3730f43aef6beef08f2cab24ab49a7dde31ed5e8c35cc54d3ba5550a06e068c8`. Endast TMX-filen sparas i `yeager/swedish-tm`; granskningsrapport och API-/QA-underlag sparas i `yeager/translations`.

Nästa råindexposition: **28 118**. Detta är inte ett antal ogranskade nycklar; total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
