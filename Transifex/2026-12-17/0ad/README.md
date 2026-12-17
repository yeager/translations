# 0 A.D. Swedish row review

The live Transifex API snapshot contains 7,486 rows across 18 resources. The project meets the 24-month release rule: the official site records Release 28 on 2026-02-18. All live rows were already marked reviewed in Transifex, but the prior local record documented only selected corrections, so this pass tracks actual row-by-row coverage separately.

Rows 1–250 have now been reviewed line by line. Twenty-three unique corrections were submitted and individually read back from the API. `review-progress.json` is the authoritative coverage count; 7,236 rows remain.

All five batches passed `l10n-lint` with zero errors and warnings. Swedish writing-rule and anglicism checks passed. Hunspell and `svlang` only flagged technical placeholders, acronyms, or proper names. Source-code context informed the corrections to the mod label and the message shown when no mods are enabled.
