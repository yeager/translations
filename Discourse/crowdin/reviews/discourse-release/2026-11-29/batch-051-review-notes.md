# Batch 051 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin immediately before work; all were untranslated.
- Reviewed 35 strings / 40 forms covering invitation help, reply targets, notifications, bulk actions, and tag replacement.
- Exact-source lookup in the local `swedish-tm` TMX found no matches. Used the established `ämne`, `inlägg`, `tagg`, and `trådade svar` terminology; kept the literal `#` and `@` sigils in the selected-post label as required by its context.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed. Hunspell flags only technical placeholders.
- Crowdin QA flags `trådade` in four forms; it is the consistent Swedish term for nested/threaded replies and is documented as a spelling exception. No approval states are changed.
