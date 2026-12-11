# QA: Stellarium planetary-features batch 14

- 25 strings checked against the English source and `origin`/feature context.
- 9 targets corrected; 16 retained after review.
- Transifex individual preflight: all 25 were still unreviewed and unchanged.
- Transifex individual API readback: exact target text and `reviewed=true` for all 25.
- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv --terminology`: no issues.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler`: no writing-rule issues.
- `svlang consistency`: consistent.
- Hunspell: only proper names, transliterations and compounds missing from the dictionary; no clear Swedish misspellings.
- Exact source-target pairs verified in all three local Stellarium TMX files.
- Full current API readback: 48,390 translated strings; 17,980 rows marked reviewed and 30,410 unreviewed. Aggregate API stats differ by one reviewed row.
