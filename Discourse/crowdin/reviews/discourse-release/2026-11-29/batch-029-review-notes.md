# Batch 029 review — Discourse release (branch 244)

- Refreshed 35 selected Crowdin strings and Swedish forms immediately before review. Thirty-one had non-empty source text and no Swedish translation; four strings had empty source text and are documented in `batch-029-review-blockers.json` (IDs 149577, 196093, 196095, 196607).
- Reviewed and uploaded 31 translation suggestions. Crowdin read-back verified all 31; approval sets stayed unchanged (3,592 approval rows across affected files).
- `swedish-tm` exact-source lookup found no exact matches.
- Local checks: `msgfmt --check --check-format` passed; `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv` reported 0 errors and 0 warnings (one informational mixed-quotes note comes from the English HTML example); `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/plugin-word checks passed.
- Hunspell flagged only technical placeholders and identifiers; no unreviewed Swedish spelling was accepted. Crowdin QA preflight after revisions returned no issues. The first numeric preflight flags on the date filters were resolved by removing added digits and using “Senaste veckan/månaden/året”.
- Suggestions were posted by Crowdin API; approval status was not changed.

Artifacts: `batch-029-*` in this directory.
