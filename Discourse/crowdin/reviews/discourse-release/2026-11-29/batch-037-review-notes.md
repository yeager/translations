# Batch 037 review — Discourse release (branch 244)

- Refreshed 35 current source strings/translations.
- Uploaded 35 Swedish suggestions; Crowdin read-back verified all 35 and approval sets stayed unchanged (3,592 rows).
- Exact-source lookup in the reviewed `swedish-tm` Crowdin TMX found no hits.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA was clear after replacing the flagged `bannertexten` compound with “texten i bannern”. Hunspell output consists of a placeholder; the variable was preserved.
- Approval states were not changed.

Artifacts: `batch-037-*` in this directory.
