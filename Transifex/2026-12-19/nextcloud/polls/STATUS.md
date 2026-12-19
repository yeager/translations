# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; latest API snapshot: 2026-12-19 01:34:56 UTC.
- Live resource: 791 strings; all have non-empty Swedish translations.
- Review coverage: rows 1–250 individually reviewed with recorded decisions; 541 remain.
- Corrections: 59 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2, 25 in batch 3, 2 in batch 4, 3 in batch 5). Every reviewed row has an exact final readback.
- Batch 5 covers 50 source rows and 51 forms (one plural); all forms were included in QA and TMX.
- The Swedish team role is `translator`; reviewer/proofreader flags were left unchanged.
- TMX: all 250 reviewed source strings are present in the single Nextcloud TMX; 252 form-level units total because one earlier source and one current plural source each have two forms. XML, uniqueness, source hashes and target hashes were verified.
- QA, batch 5: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings; `svlang` writing rules, anglicism and consistency checks pass; naturalness average 9.84/10, with two correct passive creation-success messages retained; Hunspell flags technical placeholders, product names and the valid compound `omröstningsapp`; placeholder and terminal-punctuation checks show 0 mismatches.
- `swedish-foss-terminology` and the Nextcloud TMX were checked for poll, vote, share, team, email and contact-group terminology. Source occurrences were reviewed.
- No resource-specific stable-ID evidence existed for rows 201–250 before review.

Batch decisions and API receipts: `review-batch-0001.json` through `review-batch-0005.json`. Latest full live snapshot: `joined-live-after-0005.json`. The audit remains active.
