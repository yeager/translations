# Discourse latest, batch 003

- 35 strings row-reviewed against refreshed Crowdin source text and context.
- Swedish TMX checked for AI description, embedding, topic, concept, theme component, artifact, Admin Assistant, and review queue; no matching English entries were present in the local TMX.
- `msgfmt --check --check-format`: passed (catalog metadata warnings only).
- `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`: passed.
- `svlang svengelska` and `svlang skrivregler`: passed.
- Hunspell flags: `Adminassistent` (chosen translated display name), `Discourse` (product name), and tokens from placeholders (`count`, `name`, `preview`, `shown`, `theme`); all are intentional.
- Placeholder, Markdown link target, line-break, trailing-space, forbidden `plugin` term, and triple-letter checks: passed.
- Crowdin suggestions will be uploaded without approval.
