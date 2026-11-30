# Batch 045 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed 35 strings / 44 plural forms, including topic visibility and bulk actions, category metadata, and automatic feature-change notices.
- Fetched the existing Swedish topic notification-level translations from Crowdin API and used the exact forms `Bevakar`, `Följer`, `Normal`, and `Tystat`.
- Exact-source lookup in the local `swedish-tm` TMX found no matches. User-visible language was translated while variable names and product names remain unchanged.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/code/no-triple-letter/forbidden-plugin checks passed. A punctuation warning on the notification-level description was fixed before upload; Crowdin QA is clean.
- Suggestions do not alter approval states.
