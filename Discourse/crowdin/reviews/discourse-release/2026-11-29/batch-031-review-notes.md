# Batch 031 review — Discourse release (branch 244)

- Refreshed 35 current Crowdin strings and Swedish translations before review; no previous translations existed.
- Reviewed and uploaded 35 suggestions through Crowdin API; verified all 35 by read-back. Approval sets stayed unchanged (3,592 approval rows).
- `swedish-tm` exact-source lookup found no hits.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/“plugin” checks passed. Lint reported only an informational length-ratio note for “Traditionell kinesiska”.
- Crowdin QA reports spelling flags for `Markdown-läge` and keyboard label `Esc`; retained after manual review as a product/technical compound and standard key abbreviation. `tagggrupper` was rejected because it contains three consecutive g characters; replaced with “grupper av taggar”.
- Approval states were not changed.

Artifacts: `batch-031-*` in this directory.
