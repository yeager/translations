# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 36 878–36 997 (batch 0303).
- Nästa position: **36 998**.
- Batch 0303: 120/120 poster radgranskade; alla hade tidigare rapportspår. 62 direkta källträffar, 53 referensnycklar, 4 äldre källvägar saknas och 1 källtext har ändrats.
- 3 rättelser sparade och API-lästa tillbaka; alla 120 mål ifyllda, inga pluralnycklar eller platshållaravvikelser.
- 3 poster har `is_unverified=true`; granskning dokumenterad men API-statusflaggan gick inte att ändra (tidigare HTTP 403).
- 53 referensanvändningar verifierade mot 38 live-ägare, inga konflikter.
- Kanonisk TMX finns i `swedish-tm`-rot och validerar med 64 474 enheter; alla 23 TMX-filer ligger direkt i roten, inga i undermappar.
- Arbetet fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0303-position-36878-36997/`.
