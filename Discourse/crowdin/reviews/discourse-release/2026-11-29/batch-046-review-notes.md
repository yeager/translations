# Batch 046 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed and submitted 35 strings / 36 forms, then verified every suggestion by read-back. Approval sets remained unchanged.
- Local `swedish-tm` lookup found one exact match: `Favorites` → `Favoriter`. It was checked against the icon picker's accessible group label and retained.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/code/no-triple-letter/forbidden-plugin checks passed. Hunspell flags only placeholders, HTML tokens, and file extensions.
- Crowdin QA reports spelling warnings for literal archive extensions `.tar.gz` / `.zip` and the valid UI compound `tagginställningar`. Both terms are required by the string context and were retained. The `#` prefix in post-number labels was adapted to Swedish `nr` following the source context; this causes only an informational boundary note, not an error.
