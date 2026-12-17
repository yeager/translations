# Veyon Swedish review (2026-12-16 onward)

Fresh Transifex API inventory contains 6,332 Swedish rows across nine resources. Row-by-row review has covered 6158 rows; 174 remain. Add-ons, admin manual, manual index, user manual, Veyon 4.10 (1,140 rows) and Veyon 4.11 (1,208 rows) are reviewed. Veyon 5.0 has 957 of 1,131 rows reviewed: 922 exact reviewed-memory matches were reused and read back; 35 unique rows were translated and read back. Another 174 unique rows remain.

2465 corrected targets are confirmed by API readback. The 5.0 reused-memory pass had zero terminal-punctuation mismatches and zero l10n-lint warnings. Unique rows 1–35 had zero terminal-punctuation mismatches, zero l10n-lint warnings, and no svlang writing-rule or anglicism findings.

Review rows and coverage are recorded in `reviewed-rows-all.json` and `review-progress.json`. Tool reports and API readbacks for each batch are retained here. The canonical translation memory is `sv-transifex-veyon.tmx` in the root of `yeager/swedish-tm`.
