# Home Assistant Core – granskning av Lokalise-batch 0241

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 438–29 557.

## Omfattning och kontroller

- 120 poster granskades: 70 direkta strängar, 20 referenser och 0 äldre nycklar vars källväg saknas i aktuell Core.
- 39 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 20 referenser verifierades live mot 17 unika ägare.
- 3 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::fibaro::config::step::user::data_description::url` | URL:en till Fibaro-hubben i formatet `http(s)://IP`. | URL:en till Fibaro-hubben, i formatet `http(s)://IP`. |
| `component::nordpool::services::get_prices_for_date::fields::areas::description` | Ett eller flera områden att hämta priser för. Om det lämnas tomt används de områden som redan är konfigurerade. | Ett eller flera områden att hämta priser för. Om fältet lämnas tomt används de redan konfigurerade områdena. |
| `component::nordpool::services::get_prices_for_date::fields::config_entry::description` | Nord Pool-konfigurationsposten för den här åtgärden. | Konfigurationsposten för Nord Pool som åtgärden ska använda. |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`.

Kanonisk HA-TMX validerad med 63,172 enheter. SHA-256: `d3cb625d646b916c9b64f072c7583f7333b2c790bbfcb9e5a4acaf369c819f38`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 558**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
