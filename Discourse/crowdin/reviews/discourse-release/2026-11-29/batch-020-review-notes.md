# Discourse Swedish review — release branch 244 — batch 020

Reviewed 35 strings (36 forms), including the one/other list-expansion plural, mail log statuses, and content settings.

- Crowdin API submission and read-back: 36/36 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom placeholder/markup/triple-letter checks passed.
- API QA flags were reviewed: SMTP/email provider brand names are retained; comma warnings are punctuation in list placeholders rather than misspellings.
- Hidden email search terms trigger length-ratio warnings in l10n-lint; these are useful localized search keywords, not visible prose.
- Exact source matches were not found in the Swedish TMX.
