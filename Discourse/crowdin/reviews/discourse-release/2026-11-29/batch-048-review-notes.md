# Batch 048 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed and submitted 35 strings covering nested replies, topic pinning, post deletion, and category moderation. Read-back verification will be recorded by the upload script.
- Exact-source lookup in the local `swedish-tm` TMX found no matches. Reused `trådad` consistently for the threaded reply feature and `ta bort permanent` consistently for irreversible deletion.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed. Hunspell found no spelling flags.
- Crowdin QA only flags `trådade` in the two nested-reply action labels. The term is intentional and consistent with the feature's threaded display; it is documented as a spellcheck exception. No approval states are changed.
