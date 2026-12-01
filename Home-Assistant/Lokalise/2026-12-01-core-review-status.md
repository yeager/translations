# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-01. Den fullständiga granskningen fortsätter; Core är inte färdiggranskat.

## Senaste batcher

- **0284, Lokalise-position 34 598–34 717:** 120/120 rader granskade mot tidigare rapporter, live-Lokalise och aktuell Core-källa `45570187c1096169efe67aad1dcf0890aef6f935`.
- Alla 120 mål är återlästa och `is_unverified=false`; 0 tomma, 0 pluralposter, 0 platshållaravvikelser.
- Källutfall: 74 exakta sökvägar/mappningar, 37 referenser (37/37 liveägarmatchningar) och 9 historiska sökvägar som kräver uppföljning.
- Åtta mål i batchen ändrades och sparades i Lokalise. En delad Z-Wave-referensägare utanför intervallet uppdaterades också. Alla nio skrivningar lästes tillbaka.
- 0283 täckte position 34 478–34 597; 120/120 granskade, 6 Lokalise-måländringar och två dokumenterade Overkiz-kontextundantag.
- Kanonisk HA-TMX ligger direkt i roten av `yeager/swedish-tm`, tillsammans med den kanoniska MA-TMX-filen. HA-TMX validerar med 64 393 poster.
- Nästa råindexposition: **34 718**. Positionen är en arbetsmarkör, inte antal återstående strängar.

Se [batch 0284-rapporten](2026-12-01-reviewed-core-gap-0284-position-34598-34717/report.md), [radtabellen](2026-12-01-reviewed-core-gap-0284-position-34598-34717/rows.md) och [JSON-detaljerna](2026-12-01-reviewed-core-gap-0284-position-34598-34717/0284-details.json). Se även [batch 0283](2026-12-01-reviewed-core-gap-0283-position-34478-34597/report.md).
