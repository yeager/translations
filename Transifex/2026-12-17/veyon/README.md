# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 2823 rows; 3509 remain. The Add-ons resources, admin manual and manual index are complete. In the 300-row user manual, the first 270 rows are now reviewed.

1269 corrected targets are confirmed by API readback. Batches 062–068 reviewed user-manual rows 131–270 (140/140 API readback; 70 target corrections). Every batch had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. The broader punctuation-mismatch rule was skipped on batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
