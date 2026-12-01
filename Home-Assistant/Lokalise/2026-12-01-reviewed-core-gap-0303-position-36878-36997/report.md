# Home Assistant Core – batch 0303

Radgranskning av Lokalise-positionerna **36 878–36 997** mot tidigare rapporter och aktuell Core-källrevision `45570187c1096169efe67aad1dcf0890aef6f935`.

- 120/120 rader granskade, alla tidigare rapporterade.
- 62 direkta källträffar, 53 referensanvändningar kontrollerade mot 38 ägare, 4 äldre källvägar saknas och 1 källtext har ändrats.
- 3 översättningar ändrade, sparade och API-lästa tillbaka; 0 tomma mål, pluralnycklar eller platshållaravvikelser. Tre översättningar behåller `is_unverified=true`; statusflaggans ändring nekades tidigare av Lokalise API med HTTP 403.
- TMX i `swedish-tm`-rot validerar med 64 474 enheter. Ändringar begränsade till denna batch.
- Fortsättningsposition: **36 998**. Kvarstående källvägsfall framgår av [uppföljningarna](followups.md).

Se [radrapport](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [ändrings-readback](changes-readback.json) och [käll-/historikgranskning](source-and-history-audit.json).
