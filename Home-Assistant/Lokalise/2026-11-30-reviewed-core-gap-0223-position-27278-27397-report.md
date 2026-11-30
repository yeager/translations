# Home Assistant Core – granskning av Lokalise-batch 0223

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 27 278–27 397.

## Omfattning och kontroller

- 120 poster granskades: 89 direkta källsträngar, 18 referensalias och 13 tidigare dokumenterade nycklar utan aktuell källväg.
- 13 nycklar hade tidigare spår; fullständiga nycklar användes för matchningen. Alla 18 alias verifierades live mot 11 ägare.
- Fyra rättelser sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- OSO Energys 24 timfält kontrollerades som en sammanhållen uppsättning.
- svlang skrivregler och svengelska: inga träffar; Hunspell flaggade endast produktnamnet `Onkyo-mottagare`.

## Rättelser sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::image::services::snapshot::description` | Tar en ögonblicksbild från en bild. | Tar en ögonblicksbild av en bild. | Återger att tjänsten skapar en ögonblicksbild av en bildentitet. |
| `component::image::services::snapshot::name` | Ta ögonblicksbild | Ta en ögonblicksbild av en bild | Kompletterar tjänstenamnet så att det tydligt anger vad som fotograferas. |
| `component::onkyo::config::step::configure_receiver::data::volume_resolution` | Volymupplösning | Antal volymsteg | Källbeskrivningen definierar värdet som antalet steg mellan lägsta och högsta volym; ”upplösning” är otydligt. |
| `component::onkyo::config::step::user::menu_options::eiscp_discovery` | Onkyo upptäckt | Sök efter Onkyo-mottagare | eISCP-flödet söker efter mottagare automatiskt; nuvarande ”Onkyo upptäckt” är grammatiskt fel och oklart. |

## TM och underlag

TMX uppdaterades med 107 aktuella poster och validerar med 61 246 enheter. SHA-256: `0e5024239e6eb4aeff25972fac2c2002b6adfe3409beb7531543c9c388c5d756`. Fullt radunderlag, API-läsningar, referenser och TM-manifest finns i filerna med motsvarande batchnamn.

Nästa råindexposition: **27 398**. Detta är inte ett antal återstående strängar. Total kvar-räkning inväntar full nyckelavstämning mot äldre rapporter.
