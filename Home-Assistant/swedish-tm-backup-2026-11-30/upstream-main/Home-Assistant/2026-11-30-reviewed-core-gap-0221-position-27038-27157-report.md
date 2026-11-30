# Home Assistant Core – granskning av Lokalise-batch 0221

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 038–27 157.

## Omfattning och kontroller

- 120 poster granskades: 72 direkta källsträngar, 40 referensalias och 8 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 11 nycklar hade aiemmin dokumenterade spår; samtliga jämfördes på fullständig nyckel.
- 40 referenser verifierades live mot 20 unika ägare; EN och SV matchade.
- Fem rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- svlang skrivregler och svengelska: inga träffar på föreslagna texter.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::home_connect::entity::binary_sensor::local_control::name` | Lokal kontroll | Lokal styrning | Återger att roboten styrs lokalt som status, snarare än att etiketten låter som en abstrakt kontroll. |
| `component::home_connect::entity::binary_sensor::lost::name` | Förlorad | Borttappad | Sensorstatusen beskriver robotdammsugaren som borttappad; adjektivet är mer naturligt för ett tillstånd. |
| `component::home_connect::entity::sensor::camera_state::state::streamingcloud` | Streamar molnet | Sänder video till molnet | Kamerans status anger att videoströmmen skickas till molnet; undviker ”streamar molnet”. |
| `component::home_connect::entity::sensor::camera_state::state::streaminglocal` | Streamar lokalt | Sänder video lokalt | Kamerans status anger lokal videoströmning. |
| `component::home_connect::entity::sensor::camera_state::state::streaminglocal_and_cloud` | Streamar lokalt och molnet | Sänder video lokalt och till molnet | Klargör att videoströmmen sänds både lokalt och till molnet. |

## TM och underlag

TMX uppdaterades med 112 aktuella EN/SV-poster och validerar med 61 052 enheter. SHA-256: `1c7c5c2c5e63fc3cd4a041b52ff8bcf7ef464494c5d24d877be4aea5d72c4734`. Se `review.json`, `readback.json`, `references.json` och `tmx-manifest.json` för nyckelbaserat underlag och skillnaden mellan redan verifierade par och nya rättelser.

## Fortsättning

Nästa råindexposition: **27 158**. Detta är en arbetsmarkör, inte ett antal ogranskade nycklar. Full kvar-räkning inväntar avstämning av samtliga fullständiga nycklar mot äldre rapporter.
