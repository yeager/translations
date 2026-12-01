# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0301. Granskningen fortsätter; Core är inte färdiggranskat.

- Senaste batch: **0301**, positioner 36 638–36 757 (120/120 radgranskade): 119 direkta källmatchningar, 1 referensnyckel; alla 120 hade tidigare rapportspår.
- Lokalise: 14 språk-/termrättelser sparade och API-lästa tillbaka. Alla 120 har is_unverified=false; 0 tomma mål, pluralnycklar eller platshållaravvikelser. is_reviewed-status ändrades inte; senaste tidigare försök gav HTTP 403.
- TMX: 64 457 unika TU; batchen täcktes redan helt utan skillnader. 23 TMX-filer direkt i swedish-tm-roten, inga i undermappar. SHA-256: 1eeedddcc760b56ff0c18f2316d0454caeae4252319618526d726b99633c1452.
- Verktyg: Hunspell-SV har fått spritskaka och böjningar, 22 tester passerar; FOSS-ordlistan har kontexttermerna svängning, Spritskakor och Petit-chouer. Ingen release.
- Nästa position: **36 758**. Granskningen fortsätter.

Senaste rapport: [2026-12-01-reviewed-core-gap-0301-position-36638-36757/report.md](2026-12-01-reviewed-core-gap-0301-position-36638-36757/report.md).
