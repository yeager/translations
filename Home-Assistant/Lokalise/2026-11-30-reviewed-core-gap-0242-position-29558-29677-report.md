# Home Assistant Core – granskning av Lokalise-batch 0242

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 558–29 677.

## Omfattning och kontroller

- 120 poster granskades: 56 direkta strängar, 45 referenser och 19 äldre nycklar vars källväg saknas i aktuell Core.
- 28 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 45 referenser verifierades live mot 21 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål, pluralformer eller placeholder-avvikelser i batchen.
- Källvägarna saknas för 19 äldre, tidigare dokumenterade poster; de behålls som uppföljning och ingår inte som ny verifierad sträng i TMX.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::russound_rio::config::step::reconfigure::data_description::host` | IP-adressen för Russound-kontrollern. | IP-adressen till Russound-styrenheten. | Synkroniserad med aktuell, live-verifierad Russound-referens. |
| `component::russound_rio::config::step::reconfigure::data_description::port` | Porten på Russound-kontrollern. | Porten på Russound-styrenheten. | Synkroniserad med aktuell, live-verifierad Russound-referens. |

## Uppföljning

19 historiska nycklar saknar källväg i aktuell Core; se `review.json` och `audit.txt`. Referensmål som används i den här batchen verifierades; olösta referensmål: 0.

Kanonisk HA-TMX validerad med 63 269 enheter. SHA-256: `3700626d05c5f7ba9b9ca8cbe86c3075d366535c3421679ed432109e08ac0f16`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 678**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
