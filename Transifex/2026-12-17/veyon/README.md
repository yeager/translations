# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 3993 rows; 2339 remain. Add-ons, admin manual, manual index, user manual and the full 1,140-row Veyon 4.10 resource are reviewed. Veyon 4.11 (1,208 rows) and Veyon 5.0 (1,131 rows) remain to be reviewed.

1913 corrected targets are confirmed by API readback. Batches 062–070 reviewed user-manual rows 131–300 (170/170 API readback; 96 target corrections). Batches 071–127 reviewed all 1,140 Veyon 4.10 application strings (1,140/1,140 API readback). All batches had zero terminal-punctuation mismatches. l10n-lint and svlang checks are clean. Hunspell flags branded product names and untranslated technical terms, which are kept verbatim. `fjärrvy` is a valid Swedish compound for the remote-view feature, although Hunspell does not yet include it. The broad punctuation-mismatch check was skipped in batch 067 because it reports internal punctuation rewritten correctly in Swedish; the dedicated terminal rule was run separately.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
