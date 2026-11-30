# Batch 052 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin immediately before work; all were untranslated.
- Reviewed and submitted 35 strings covering nested replies, activity logs, category types, tag sorting, and keyboard-shortcut search aliases.
- Exact-source lookup in the local `swedish-tm` TMX found no matches. Reused `trådad` for threaded replies. Hidden keyboard aliases include Swedish terms plus the English key names explicitly required for search matching.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/no-triple-letter/forbidden-plugin checks passed. Hunspell flags only usernames/placeholders and key-name aliases.
- Crowdin QA spellcheck flags the valid term `trådad` and English key-name aliases (`cmd`, `command`, `win`, `windows`, `control`, `return`, `esc`, `escape`). The `esc escape` source-equals-translation and `#` → `nr` boundary messages are informational and reflect the required search aliases and Swedish number convention. No approvals are changed.
