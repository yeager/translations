# Batch 047 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed 35 strings / 37 forms, including permanent deletion, bulk topic actions, links, and threaded reply navigation.
- Local `swedish-tm` lookup found one exact source match: `Copy link` → `Kopiera länk`. It matches the onebox icon-button tooltip and was retained.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/HTML/code/no-triple-letter/forbidden-plugin checks passed. Hunspell flags only placeholders, HTML attributes, and the retained abbreviation `OP`.
- Crowdin's only QA spellcheck flag is `trådad`, used consistently for the threaded reply view. This is an appropriate Swedish interface term in the specific context and is recorded as a spelling exception. No other QA warnings; suggestions do not change approvals.
