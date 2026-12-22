# 0 A.D. Swedish review progress

- Official Release 28 “Boiorix” was released on 2026-02-18.
- Project API snapshot: 7,486 rows. Row-by-row review now covers 700/7,486; 6,786 remain. Batches 301–400, 401–500, 501–600 and 601–700 were manually reviewed. 601–700 had 100 rows rechecked; API had 0 unresolved mismatches after final reconciliation.
- 15 corrections in batches 301–600 were individually GET-readback verified. Batch 601–700 contains 17 final corrections. All 17 were read back from current Transifex API; 5 had been current, and 12 were submitted and verified in this pass. All 43 archived corrections are represented and verified.
- QA: l10n-lint reported 0 errors; duplicate-string warnings are expected for repeated UI labels across contexts. svlang writing rules: 0 findings in all reviewed batches. Hunspell flags include historical proper names and the Swedish term “biom”; these were manually checked, and no unverified name was added to the dictionary.
- TMX was updated with all corrected pairs from reviewed batches and checked against the English sources.
- Project review remains active; 6,786 rows still need row-by-row review.
