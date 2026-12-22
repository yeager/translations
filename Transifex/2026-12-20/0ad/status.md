# 0 A.D. Swedish review progress

- Official Release 28 “Boiorix” was released on 2026-02-18.
- Project API snapshot: 7,486 rows. Row-by-row review now covers 1,000/7,486; 6,486 remain. Batches 301–400, 401–500, 501–600, 601–700, 701–800, 801–900 and 901–1000 were manually reviewed. Batches 701–800 and 801–900 were checked against fresh 413-row API snapshots; 901–1000 was checked against fresh snapshots of the 413-row game-setup and 401-row in-game resources. No source mismatches were found.
- 15 corrections in batches 301–600 were individually GET-readback verified. Batch 601–700 contains 17 final corrections. All 17 match the current Transifex API; two repair strings with mismatched placeholders. The 701–800 batch had 29 API-verified changes, all read back with exact target text and `reviewed=true`. The 801–900 batch had 28 API-verified changes; all retained `reviewed=true`. The 901–1000 batch had 3 API-verified changes; all retained `reviewed=true`. The archive contains 103 unique corrected strings.
- QA: l10n-lint reported 0 errors; duplicate-string warnings are expected for repeated UI labels across contexts. svlang writing rules: 0 findings in all reviewed batches. Hunspell flags in batches 701–800, 801–900 and 901–1000 were proper names, historical citation codes, format placeholders and domain terms; manually checked.
- TMX was updated with all corrected pairs from reviewed batches and checked against the English sources.
- Project review remains active; 6,486 rows still need row-by-row review.
