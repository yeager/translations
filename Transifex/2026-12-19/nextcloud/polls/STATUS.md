# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; latest API snapshot: 2026-12-19 01:34:56 UTC.
- Live resource: 791 strings; all have non-empty Swedish translations.
- Review coverage: rows 1–200 individually reviewed with recorded decisions; 591 remain.
- Corrections: 56 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2, 25 in batch 3, 2 in batch 4). Every reviewed row has an exact final readback.
- Submission details: batch 2 used 14 write requests because one wording refinement was resubmitted; batch 3 used 27 requests because two misassigned label/type targets were corrected before archival. Batch 4 used 2 writes.
- The Swedish team role is `translator`; reviewer/proofreader flags were left unchanged.
- TMX: all 200 reviewed source strings are present in the single Nextcloud TMX; 201 form-level units total because one earlier source has two plural forms. XML, uniqueness, source hashes and target hashes were verified.
- QA, batch 4: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings; `svlang` writing rules, anglicism and consistency checks pass; per-row naturalness average 10.0/10 with no findings; Hunspell flags only technical placeholders; placeholder and terminal-punctuation checks show 0 mismatches.
- `swedish-foss-terminology` and the Nextcloud TMX were checked for poll, vote, share, team and contact-group terminology. Source code confirms the activity-event context.
- No resource-specific stable-ID evidence existed for rows 151–200 before review.

Batch decisions and API receipts: `review-batch-0001.json` through `review-batch-0004.json`. Latest full live snapshot: `joined-live-after-0004.json`. The audit remains active.
