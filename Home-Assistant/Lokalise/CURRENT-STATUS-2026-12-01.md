# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0300. Granskningen fortsätter; Core är inte färdiggranskat.

- Senaste batch: **0300**, positioner 36 518–36 637 (120/120 radgranskade): 79 direkta källmatchningar, 18 referensposter, 18 äldre källalias, 5 äldre källvägar utan exakt aktuell motsvarighet.
- Lokalise: 35 språk-/termrättelser och 3 referensägarsynkningar sparade och API-lästa tillbaka. Alla 120 har is_unverified=false; 0 tomma mål, pluralnycklar eller platshållaravvikelser. is_reviewed-status ändrades inte; senaste tidigare försök gav HTTP 403.
- TMX: 64 457 unika TU; 23 TMX-filer direkt i swedish-tm-roten, inga i undermappar. Föregående TMX täckte 95/120; fyra mål avvek och 25 poster saknades. SHA-256: 0095ef9957c17c9a23abbdcba1a82c9212478bd1b2d76ad7f11274404bb6c71c.
- Verktyg: Home Assistant-ordlistan i swedish-foss-terminology fick tillägget Oscillation → svängning; CSV/TBX validerade. Ingen release.
- Lokalise-index: 77 969 nycklar totalt, 77 949 aktiva.
- Nästa position: **36 638**. Granskningen fortsätter.

Senaste rapport: [2026-12-01-reviewed-core-gap-0300-position-36518-36637/report.md](2026-12-01-reviewed-core-gap-0300-position-36518-36637/report.md).
