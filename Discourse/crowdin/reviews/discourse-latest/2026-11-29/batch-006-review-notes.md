# Discourse latest, batch 006

- 35 strings row-reviewed against refreshed Crowdin text and context.
- Local Swedish TMX checked for palette, category/topic, two-factor authentication, passkeys, OAuth client, review queue and moderation terms; no relevant matches were present.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are unchanged placeholder names, OAuth/URI terminology, product platform names, and a word inside a URL. Reviewed as intentional.
- Placeholder, HTML tag/attribute, newline, trailing-space, forbidden `plugin` term, and triple-identical-letter checks: passed.
- Crowdin spellcheck flagged `omdirigerings-URI:erna`; this is the established technical URI term with Swedish definite plural suffix, so it was retained and checked manually.
- Crowdin suggestions will be uploaded without approval.
