# Discourse Swedish review — release branch 244 — batch 021

Reviewed 35 strings (36 translation forms), including screen-reader headings, HTML accessibility labels, moderation warnings and browser support links.

- Crowdin API submission and read-back: 36/36 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom markup/placeholder/triple-letter checks passed.
- Crowdin API QA returned no flags.
- Singular and plural translations of “reply” are identical because Swedish “svar” has the same singular/plural form; this was reviewed and retained.
- The screen-reader keyboard hint preserves `<kbd>/</kbd>`, and the unsupported-browser message preserves both exact URLs and anchor tags.
- Exact source matches were not found in the Swedish TMX.
