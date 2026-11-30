# Batch 038 review — Discourse release (branch 244)

- Refreshed 35 latest source strings and Swedish translations before review.
- Reviewed and uploaded 37 forms including plural forms. Crowdin read-back verified all 37; approval sets stayed unchanged (3,592 rows).
- No exact source matches in the reviewed `swedish-tm` Crowdin TMX.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA was clean after changing the generic selector to “Valda grupper (en eller flera)” (preserving parentheses) and using “Tystad” for the moderation-history label. Hunspell flags were placeholders only.
- Approval states were not changed.

Artifacts: `batch-038-*` in this directory.
