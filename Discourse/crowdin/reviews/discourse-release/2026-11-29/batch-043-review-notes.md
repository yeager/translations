# Batch 043 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations immediately before work; all 35 were untranslated.
- Reviewed 35 strings / 39 plural forms covering bulk topic updates, category permissions, tag settings and localizations, and composer labels.
- Exact-source lookup in the local `swedish-tm` Crowdin TMX found no matches. Reused the established Discourse translations `Översättningar`, `Språk`, `Kategorins URL-namn`, `ämne`, and `tagg` after checking their contexts.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/HTML/no-triple-letter/forbidden-plugin checks passed. Hunspell flagged only technical placeholders/HTML attributes.
- Crowdin QA preflight is clean after revising two compounds to avoid spellcheck false positives. All 39 forms are ready to submit; suggestions do not alter approvals.
