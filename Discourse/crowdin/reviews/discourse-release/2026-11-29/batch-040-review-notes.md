# Batch 040 review — Discourse release (branch 244)

- Refreshed 35 current source strings and translations immediately before work.
- Reviewed 36 forms, uploaded via Crowdin API, and verified all by read-back. Approval sets stayed unchanged (3,592 rows).
- No exact source matches in reviewed `swedish-tm` Crowdin TMX.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder/markup/no-triple-letter/forbidden-plugin checks passed.
- Crowdin QA was clear after removing the ending period absent from the source and expanding `SMTP-inställningar` to “inställningar för SMTP”. Hunspell flagged only placeholders / protocol identifiers; retained unchanged.
- The password-policy text for ordinary users was kept identical across its two source keys; the admin-specific variant remains distinct.
- Approval states were not changed.

Artifacts: `batch-040-*` in this directory.
