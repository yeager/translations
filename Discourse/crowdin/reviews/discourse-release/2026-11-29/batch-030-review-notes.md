# Batch 030 review — Discourse release (branch 244)

- Refreshed 35 current Crowdin source strings and Swedish translations before review; no prior translations existed.
- Reviewed and uploaded 35 Swedish suggestions via Crowdin API; verified all 35 by read-back. Approval sets stayed unchanged (3,592 rows).
- Exact source lookup in `swedish-tm` Crowdin TMX found no matches.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder, HTML-tag, no-triple-letter, and forbidden “plugin” checks passed. Local lint reported only informational boundary notes for language names.
- Crowdin QA preflight flagged only “Telugu” as a spelling issue; retained after manual review as the proper language name. Hunspell likewise flagged only technical/product names Markdown and Telugu.
- Portuguese variants use “Portugisiska från Portugal/Brasilien” to distinguish `pt` and `pt_BR` as specified by the two source contexts.
- Approval states were not changed.

Artifacts: `batch-030-*` in this directory.
