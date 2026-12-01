# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-01. Granskningen fortsätter; Core är inte färdiggranskat.

## Senaste batcher

- **0283, Lokalise-position 34 478–34 597:** 120/120 rader granskade mot tidigare rapportspår, Lokalise-snapshot och Core-källa `45570187c1096169efe67aad1dcf0890aef6f935`.
- Alla 120 har icke-tom svensk text, är återlästa från API och markerade verifierade. Inga pluralposter eller platshållaravvikelser.
- Källutfall: 86 direkta/exakta matchningar, 23 referenser och 11 historiska Z-Wave-nycklar utan direkt aktuell sökväg. 21 referenser matchar liveägaren; två Overkiz-lägen är dokumenterade kontextuella undantag.
- Sex strängar ändrades och sparades i Lokalise: två La Marzocco-förbryggningstider, sensorvärdet Area, Homee-vindtröskeln och två ntfy-meddelanden. Alla ändringar lästes tillbaka från API.
- HA-TMX har 64 371 poster och validerar. Canonical HA- och MA-TMX ligger direkt i roten av `yeager/swedish-tm`.
- Nästa råindexposition: **34 598**. Positionen är en arbetsmarkör, inte ett mått på återstående antal.

Se [batch 0283-rapporten](2026-12-01-reviewed-core-gap-0283-position-34478-34597/report.md), [radtabellen](2026-12-01-reviewed-core-gap-0283-position-34478-34597/rows.md) och [JSON-detaljerna](2026-12-01-reviewed-core-gap-0283-position-34478-34597/0283-details.json).
