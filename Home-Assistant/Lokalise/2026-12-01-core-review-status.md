# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-01. Den fullständiga granskningen fortsätter; Core är inte färdiggranskat.

## Senaste batcher

- **0285, Lokalise-position 34 718–34 837:** 120/120 rader granskade mot historiska rapporter, live-Lokalise och Core-källan `45570187c1096169efe67aad1dcf0890aef6f935`. Alla 120 API-värden är återlästa och `is_unverified=false`; 0 tomma, 0 pluralposter och 0 platshållaravvikelser.
- Källutfall i 0285: 111 exakta källmatchningar, 4 referenser som matchar liveägare och 5 äldre källvägar för uppföljning. Åtta mål ändrades och sparades i Lokalise; alla åtta lästes tillbaka. Sju tidigare osäkra Miele-fraser har nu granskats och korrigerats.
- **0284, position 34 598–34 717:** 120/120 rader granskade, 8 ändringar inom intervallet och en delad Z-Wave-referensägare utanför intervallet sparad och återläst. 74 exakta sökvägar, 37 referenser och 9 äldre sökvägar för uppföljning.
- **0283, position 34 478–34 597:** 120/120 granskade; 6 Lokalise-måländringar och två dokumenterade Overkiz-kontextundantag.
- Kanonisk HA-TMX ligger direkt i roten av `yeager/swedish-tm`, bredvid den kanoniska MA-TMX-filen. Inga HA/MA-TMX-filer ligger i produktundermappar. HA-TMX validerar med 64 398 poster efter batch 0285.
- Nästa råindexposition: **34 838**. Positionen är en arbetsmarkör, inte antal återstående strängar. Core-granskningen är inte färdig.

Se [batch 0285-rapporten](2026-12-01-reviewed-core-gap-0285-position-34718-34837/report.md), [radtabellen](2026-12-01-reviewed-core-gap-0285-position-34718-34837/rows.md) och [JSON-detaljerna](2026-12-01-reviewed-core-gap-0285-position-34718-34837/0285-details.json). Se även [batch 0284](2026-12-01-reviewed-core-gap-0284-position-34598-34717/report.md) och [batch 0283](2026-12-01-reviewed-core-gap-0283-position-34478-34597/report.md).
