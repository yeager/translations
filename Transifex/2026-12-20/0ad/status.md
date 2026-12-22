# 0 A.D. Swedish review progress

- Official Release 28 “Boiorix” was released on 2026-02-18.
- Project API snapshot: 7,486 rows. Row-by-row review now covers 600/7,486; 6,886 remain. Batches 301–400, 401–500 and 501–600 were freshly API-reconciled, with 0 mismatches before writes.
- 15 corrections in these three batches were submitted and individually GET-readback verified. All 26 corrections in the project archive were rechecked against current API and match.
- QA: l10n-lint reported 0 errors; duplicate-string warnings are expected for repeated UI labels across contexts. svlang writing rules: 0 findings in all three batches. Hunspell flags include historical proper names and the Swedish term “biom”; these were manually checked, and no unverified name was added to the dictionary.
- TMX was updated with all 15 corrected pairs and checked against the English sources.
- Project review remains active; 6,886 rows still need row-by-row review.
