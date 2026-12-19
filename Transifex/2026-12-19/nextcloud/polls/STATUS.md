# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; latest full API snapshot: 2026-12-19 13:02 UTC.
- Live resource: 791 strings; all have non-empty Swedish translations.
- Review coverage: rows 1–300 individually reviewed with recorded decisions and exact API readbacks; 491 remain.
- Corrections: 71 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2, 25 in batch 3, 2 in batch 4, 3 in batch 5, 12 in batch 6).
- Batch 6 covers 50 source rows and 53 plural forms. Twelve units were corrected; all target forms for all 50 rows were read back and matched.
- The Swedish team role is `translator`; reviewer/proofreader flags remain unchanged and false.
- TMX: all 300 reviewed source strings are present in the single Nextcloud TMX; 305 form-level units total. XML parsing, unique TUIDs, source hashes and target hashes were verified.
- QA, batch 6: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings; `svlang` writing rules, anglicism and consistency checks pass; naturalness average 10.00/10; hunspell-sv flags 0 words; placeholders and terminal punctuation have 0 mismatches.
- `swedish-foss-terminology` termbank and Nextcloud TMX were checked. Five exact-source TM matches were consistent; no Polls stable-ID match existed before this review. Ambiguous `orphaned votes` was resolved from source code as votes without a corresponding option.
- Source context was checked at Nextcloud Polls commit `9f89c3af204727d262862c0051dd4da9f7c9f365`.

Batch decisions and API receipts: `review-batch-0001.json` through `review-batch-0006.json`. Latest full live snapshot: `joined-live-after-0006.json`. The audit remains active.
