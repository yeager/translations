# Home Assistant Core – batch 0302

Radgranskning av positionerna **36 758–36 877** i Lokalise. Alla 120 poster jämfördes med tillgänglig historik och aktuell Home Assistant Core-källa `45570187c1096169efe67aad1dcf0890aef6f935`.

- 120/120 poster granskade; alla hade tidigare rapportspår.
- 97 direkta källträffar, 16 referenser med matchande live-ägare, 7 äldre nycklar utan motsvarighet i aktuell utcheckad Core-källa.
- 6 översättningar ändrade, sparade och API-lästa tillbaka; alla 120 hade ifyllda mål, ingen plural och `is_unverified=false`.
- TMX har uppdaterats i `swedish-tm`-roten; inga nya TU behövdes eftersom alla translation IDs redan fanns. Korrigerad validator godkänner totalt 64 464 enheter.
- Ingen sträng hoppas över; källvägsfallen är listade i [uppföljningarna](followups.md). Nästa position är **36 878**.

Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json) och [käll-/historikgranskning](source-and-history-audit.json).
