# Batch 053 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin before review; all were untranslated. Covered application, composer, bookmark, and post keyboard shortcuts.
- Reviewed every suggestion in context. `Toggle selection (in bulk select mode)` was revised from `massmarkeringsläge` to `läget för massmarkering` after Crowdin spellcheck flagged the compound.
- Exact-source `swedish-tm` lookup found no matches. Local checks passed: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/plugin checks. Hunspell reported no spelling candidates.
- Crowdin QA preflight returned no findings after the revision. Uploaded 35 suggestions; readback verified 35/35. Approval set remained unchanged (3,592 rows across the affected files).
