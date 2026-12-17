# 0 A.D. Swedish row review

The live Transifex API snapshot contains 7,486 rows across 18 resources. The project meets the 24-month release rule: the official site records Release 28 on 2026-02-18. All live rows were already marked reviewed in Transifex, but the prior local record documented only selected corrections, so this pass is tracking actual row-by-row coverage separately.

Rows 1–100 have now been reviewed line by line. Ten corrections were submitted and individually read back from the API. `review-progress.json` is the authoritative coverage count; 7,386 rows remain.

Both batches passed `l10n-lint` with zero errors and warnings. Swedish writing-rule and anglicism checks passed. Hunspell accepts the Swedish text; the only flag in batch 51–100 is the preserved `technicalDetails` placeholder. TM and terminology checks informed network-stream and certificate-authority terminology.
