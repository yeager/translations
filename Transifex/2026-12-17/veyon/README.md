# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 2803 rows; 3529 remain. The Add-ons resources, admin manual and manual index are complete. In the 300-row user manual, the first 250 rows are now reviewed.

1252 corrected targets are confirmed by API readback. Batches 062–067 reviewed user-manual rows 131–250 (120/120 API readback; 53 target corrections). Each batch had zero terminal-punctuation mismatches and zero l10n-lint warnings. Batch 067 skipped the broader punctuation-mismatch check because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately. svlang found no writing-rule or anglicism findings.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
