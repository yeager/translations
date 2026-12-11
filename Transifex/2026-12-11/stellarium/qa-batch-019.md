# QA: Stellarium planetary-features batch 19

- 25 unreviewed origin strings checked against source text and context.
- 15 targets improved; all other translations retained after line review.
- Transifex individual preflight: all 25 rows were still unreviewed and unchanged.
- Transifex API PATCH and independent GET: exact targets and `reviewed=true` verified for all 25. One post-upload wording refinement was also independently read back.
- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv --terminology`: no issues.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler`: no writing-rule issues.
- `svlang consistency`: consistent.
- Hunspell: only proper names, transliterations and valid technical/compound words absent from the dictionary; no clear spelling errors.
- Exact source-target pairs verified in all three local Stellarium TMX files. The TMX files also contain four concurrent browser-review batches; all 61 unique rows were checked for exact source-target matches.
- Full current API readback: 48,390 translated strings; 18,050 rows marked reviewed and 30,340 unreviewed. Aggregate stats report 18,054, four more than row-level records. Planetary Features has 1,002 reviewed and 22,225 unreviewed; aggregate stats report 1,006.
