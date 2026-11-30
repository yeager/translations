# Batch 035 review — Discourse release (branch 244)

- Refreshed 35 latest source strings and translations; no previous Swedish translations existed.
- Reviewed 36 translation forms, including both OTP plural forms. Uploaded all 36 via Crowdin API and verified each by read-back; approval sets stayed unchanged (3,592 rows).
- No exact matches in the reviewed `swedish-tm` Crowdin TMX.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA returned no flags. Hunspell listed only placeholders and literal HTML attribute names, retained unchanged per source context.
- Approval states were not changed.

Artifacts: `batch-035-*` in this directory.
