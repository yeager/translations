# Discourse latest, batch 007

- 35 strings row-reviewed against refreshed Crowdin text and context; one string has two Swedish plural forms (36 forms total).
- Color palette names are paired consistently across palette and theme-name IDs. Product names Dracula and Latte are retained.
- Local Swedish TMX checked for palette, color mode, OAuth, MCP permissions, app authorization, 2FA and moderation terms; no relevant matches were present.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are product/protocol terms, abbreviations, and tokens from unchanged setting/app placeholders; reviewed manually.
- Placeholder, HTML tag/attribute, plural, forbidden `plugin` term, and triple-identical-letter checks: passed.
- Crowdin QA spellcheck flags: `tvåfaktorsautentisering` (valid compound), `Discourse` (product name), `DiscourseConnect-leverantörer` (product feature name), and `Appinformation` (valid compound). A number-check flag on the setting containing 2FA was reviewed; the translation retains the `2FA` references.
- All 36 submitted forms were verified through Crowdin readback; approval count remains 0 and no approvals changed.
