# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0299. Granskningen fortsätter; Core är inte färdiggranskat.

- Senaste batch: **0299**, positioner 36 398–36 517 (120/120 granskade). 83 direkta källmatchningar, 24 referenser, 11 äldre källalias och 2 Matter-nycklar utan motsvarighet i aktuell källcheckout.
- Lokalise: 22 korrigeringar sparade och API-lästa tillbaka; alla 120 har `is_unverified=false`; 0 tomma mål, pluralnycklar eller platshållaravvikelser. API:t nekade `is_reviewed=true` med 403 på grund av statusbehörighet.
- TMX: 64 432 TU, 23 TMX-filer direkt i `swedish-tm`-roten, inga i undermappar; 23 gamla mål synkade till live-Lokalise; SHA-256 `8bd3478c2cc0465dfd5494340ef388a7cc18f9827313a0fd66fc55e1dac5d4af`.
- Hunspell-SV: `säkerhetskopieringsfas` och fem böjningsformer tillagda; testsvit 21/21. Ingen verktygsrelease.
- Lokalise-index: 77 969 nycklar totalt, 77 949 aktiva.
- Nästa position: **36 518**. Core-granskningen fortsätter.

Senaste rapport: [`2026-12-01-reviewed-core-gap-0299-position-36398-36517/report.md`](2026-12-01-reviewed-core-gap-0299-position-36398-36517/report.md).
