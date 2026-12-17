# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 3913 rows; 2419 remain. The Add-ons resources, admin manual, manual index and 300-row user manual are complete. In the 1,140-row Veyon 4.10 application resource, the first 1,060 rows are now reviewed.

1871 corrected targets are confirmed by API readback. Batches 062–070 reviewed user-manual rows 131–300 (170/170 API readback; 96 target corrections). Batches 071–123 reviewed the first 1,060 Veyon 4.10 application strings (1,060/1,060 API readback). All batches had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. Hunspell flags branded product names and untranslated technical terms, which are kept verbatim. `fjärrvy` is a valid Swedish compound for the remote-view feature, although Hunspell does not yet include it. The broad punctuation-mismatch check was skipped in batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
