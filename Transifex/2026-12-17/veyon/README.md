# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 2843 rows; 3489 remain. The Add-ons resources, admin manual and manual index are complete. In the 300-row user manual, the first 290 rows are now reviewed.

1288 corrected targets are confirmed by API readback. Batches 062–069 reviewed user-manual rows 131–290 (160/160 API readback; 89 target corrections). Every batch had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. The broad punctuation-mismatch check was skipped in batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
