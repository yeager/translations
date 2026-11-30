# Batch 039 review — Discourse release (branch 244)

- Refreshed 35 current strings and Swedish translations before review.
- Reviewed and uploaded 38 forms including plural forms; Crowdin read-back verified all 38, and approval sets were unchanged (3,592 rows).
- No exact source hits in `swedish-tm`.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA flagged only proper name “Discourse” (Discourse ID product name), manually retained. Local linter noted identical singular/plural labels for “post(s)”; Swedish “inlägg” is invariant, so identical forms are correct. A length-ratio advisory on “Ta bort omslutningen” was retained because it clearly describes removing the container while preserving its contents.
- Approval states were not changed.

Artifacts: `batch-039-*` in this directory.
