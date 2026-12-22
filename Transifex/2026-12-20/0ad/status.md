# 0 A.D. Swedish review progress

- Official Release 28 “Boiorix” was released on 2026-02-18.
- Project API snapshot: 7,486 rows. Row-by-row review now covers 800/7,486; 6,686 remain. Batches 301–400, 401–500, 501–600, 601–700 and 701–800 were manually reviewed. The 701–800 batch was checked against a fresh 413-row API snapshot with no source mismatches.
- 15 corrections in batches 301–600 were individually GET-readback verified. Batch 601–700 contains 17 final corrections. All 17 match the current Transifex API; two repair strings with mismatched placeholders. Batch 701–800 had 29 corrections. All 29 were submitted through the API, read back with exact target text, and retained `reviewed=true`. The archive contains 72 unique corrected strings.
- QA: l10n-lint reported 0 errors; duplicate-string warnings are expected for repeated UI labels across contexts. svlang writing rules: 0 findings in all reviewed batches. Hunspell flags in batch 701–800 were proper names, historical citation codes and domain terms; manually checked. Hunspell flags include historical proper names and the Swedish term “biom”; these were manually checked, and no unverified name was added to the dictionary.
- TMX was updated with all corrected pairs from reviewed batches and checked against the English sources.
- Project review remains active; 6,686 rows still need row-by-row review.
