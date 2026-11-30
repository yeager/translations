# Discourse latest, batch 004

- 35 strings row-reviewed against refreshed Crowdin text and contexts.
- Local Swedish TMX queried for discovered concepts, AI embeddings, theme component, topic, decision model, and AI conversation terms; no relevant matches were present.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are product/model names or tokens inside technical setting placeholders; reviewed manually.
- Placeholder, link target, newline, trailing-space, forbidden `plugin` term, and triple-letter checks: passed.
- Crowdin suggestions will be submitted without approval.
