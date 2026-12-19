# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`
- Live resource modification: 2026-12-19 01:34:56 UTC
- Current resource: 791 strings; all have non-empty Swedish translations.
- This batch: rows 1–50, 50/50 row decisions recorded, 16 translations corrected and submitted, all 50 read back through the API.
- Remaining: 741 rows; continue with row 51 in this same resource.
- The Swedish team role is `translator`; the API account cannot set the `reviewed`/`proofread` flags. Those flags were left unchanged.
- Previous-coverage check: no resource-specific stable-ID decisions existed in the existing archive or `sv-nextcloud.tmx`. 44 exact text pairs were found in the project TMX without resource provenance; these were not treated as previous reviews.
- QA: `msgfmt --check` passes; l10n-lint has 0 errors and 1 documented false positive (`röst` interpreted as music terminology in a voting context), plus 1 informational quote-boundary note; svlang spelling/style/consistency checks pass; naturalness 9.8/10; placeholder check 0 errors. Hunspell flags are names/format variables.

The full row decisions and API receipts are in `review-batch-0001.json`. The task remains active.
