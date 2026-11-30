# Batch 044 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed and submitted 35 suggestions; verified every translation by read-back. Approval sets remained unchanged at 3,592 rows.
- Exact-source lookup in the local `swedish-tm` TMX found no matches. Applied established terminology for reports, topics, API keys, calendar feeds, and category/tag localization.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/code/no-triple-letter/forbidden-plugin checks passed. A Crowdin parentheses warning on the calendar description was fixed by restoring the parenthesized examples.
- Remaining Crowdin spellcheck notices are limited to product names `Discourse` and `Outlook`, plus the technical term `API-nyckeln`; these were reviewed and retained. No structural QA flags remain.
