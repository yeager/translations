# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 3353 rows; 2979 remain. The Add-ons resources, admin manual, manual index and 300-row user manual are complete. In the 1,140-row Veyon 4.10 application resource, the first 500 rows are now reviewed.

1596 corrected targets are confirmed by API readback. Batches 062–070 reviewed user-manual rows 131–300 (170/170 API readback; 96 target corrections). Batches 071–095 reviewed the first 500 Veyon 4.10 application strings (500/500 API readback; 277 target corrections). All batches had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. The broad punctuation-mismatch check was skipped in batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
