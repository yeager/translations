# Discourse latest, batch 005

- 35 strings row-reviewed against freshly fetched Crowdin text and contexts.
- Local Swedish TMX checked for blog, article, topic, account review, custom domain, theme, and category style terms; no relevant matches were present.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags `UTC` (time standard) and `name`/`style` from unchanged placeholders; reviewed as intentional.
- Placeholder, URL, newline, trailing-space, forbidden `plugin` term, and triple-letter checks: passed.
- Crowdin flagged `Sidinställningar` in its spellcheck. It is a valid Swedish compound meaning settings for a page; both l10n-lint and sv_SE Hunspell accepted it.
- Crowdin submissions are suggestions and will not be approved.
