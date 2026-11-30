# Batch 036 review — Discourse release (branch 244)

- Refreshed 35 current source strings and Swedish translations before review.
- Reviewed 36 forms including singular/plural confirmed-flag labels, uploaded all 36 suggestions through Crowdin API and verified all by read-back. Approval sets remained unchanged (3,592 rows).
- Exact source lookup in `swedish-tm` found no matches.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA was clean after replacing flagged “Standardvy” with “Förvald ämneslista”. Hunspell flagged only variables; these were preserved.
- Approval states were not changed.

Artifacts: `batch-036-*` in this directory.
