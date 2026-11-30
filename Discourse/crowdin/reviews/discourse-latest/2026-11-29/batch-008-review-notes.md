# Discourse latest, batch 008

- 35 strings row-reviewed against freshly fetched Crowdin text and context.
- Local Swedish TMX checked for MCP permissions, tag groups, OAuth, administration, authentication, and Discourse terminology; no relevant matches were present.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are Discourse/MCP/OAuth product terms, technical terms and placeholder names; reviewed manually.
- Placeholder, HTML tag/attribute, newline, trailing-space, forbidden `plugin` term, and triple-identical-letter checks: passed.
- The potential three-g collision in `tagggrupper` was avoided with the natural phrase `grupper av taggar`.
- Suggestions will be submitted without approval.

Crowdin spellcheck flagged `MCP-appar`, `Discourse-källkoden`, `granskningskön`, `webhooks`, and `OAuth-klientregistrering`; each is intentional product terminology or a valid Swedish compound and was checked manually.
