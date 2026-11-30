# Discourse release, batch 007

- 35 strings reviewed against fresh Crowdin sources and context; 36 Swedish forms prepared.
- Local Crowdin TMX exact matches for “Copy link” and “Share link” were checked and adopted. The Crowdin exact pretranslation “Minst %{count} tecken” for the password instruction’s other form was retained; the one form adds “krävs” to avoid a duplicate suggestion while preserving the Swedish meaning. No other exact matches found.
- Terminology follows the Discourse glossary, including “utmärkelse” for badge and “ämne” for topic. “X” remains the product name. The date format token is changed from `h:mm` to `H:mm` for Swedish 24-hour time.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, and custom ICU, variable, placeholder, and repeated-letter checks passed. Hunspell flags are identifiers/placeholders and technical names, reviewed manually.
- All strings will be submitted as suggestions without changing approval status; the exact pre-existing plural form is retained.
