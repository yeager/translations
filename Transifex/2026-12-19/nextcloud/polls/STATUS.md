# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; latest API snapshot: 2026-12-19 01:34:56 UTC.
- Live resource: 791 strings; all have non-empty Swedish translations.
- Review coverage: rows 1–150 individually reviewed with recorded decisions; 641 remain.
- Corrections: 54 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2, 25 in batch 3). Every reviewed row has an exact final readback.
- Submission details: batch 2 used 14 write requests because one wording refinement was resubmitted; batch 3 used 27 requests because two misassigned label/type targets were immediately corrected before archival. Unique final corrections are 25 in batch 3.
- The Swedish team role is `translator`; reviewer/proofreader flags were left unchanged.
- TMX: all 150 reviewed source strings are present in the single Nextcloud TMX; 151 form-level units total because one earlier source has two plural forms. XML, uniqueness, source hashes and target hashes were verified.
- QA, batch 3: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings with 2 informational placeholder-boundary notes where Swedish word order moves “igen” after the title; `svlang` writing rules/anglicism/consistency all pass; per-row naturalness average 10.0/10 with no findings; Hunspell flags only technical placeholders; placeholder and terminal-punctuation checks show 0 mismatches.
- `swedish-foss-terminology` and the Nextcloud TMX were checked for poll, settings, share type, registration, label and owner terminology. GitHub source context confirms the Polls event semantics.
- No resource-specific stable-ID evidence existed for rows 101–150 before review.

Batch decisions and API receipts: `review-batch-0001.json` through `review-batch-0003.json`. Latest full live snapshot: `joined-live-after-0003.json`. The audit remains active.
