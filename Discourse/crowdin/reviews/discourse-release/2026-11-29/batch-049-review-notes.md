# Batch 049 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations from Crowdin; all were untranslated.
- Reviewed and submitted 35 strings / 36 forms on category moderation, upcoming-change warnings, problem checks, theme repositories, and dependent site settings.
- Exact-source `swedish-tm` hits were found for `More options` → `Fler alternativ` and `I understand` → `Jag förstår`; both were checked against their admin menu/confirmation contexts and retained.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin spellcheck flags only the product name `Discourse`, technical compounds `Git-förrådet` and `SSH-nyckel`, and the established feature term `Trådade svar`. Each was checked and retained. Approval states remain unchanged.
