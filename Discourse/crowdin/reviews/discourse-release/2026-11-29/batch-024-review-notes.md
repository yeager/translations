# Discourse Swedish review — release branch 244 — batch 024

Reviewed 35 strings (36 forms), mainly screen-reader headings for site, category, and tag topic lists.

- Crowdin API submission and read-back: 36/36 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- Crowdin API QA returned no flags.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom placeholder/markup/triple-letter checks passed.
- Existing approved navigation terminology was checked against the current branch translation snapshot and reused: `Senaste`, `Topp`, `Nya`, `Olästa`, `Osedda`, `Hett`; popular topics use the approved `Populära ämnen` wording where relevant.
- Exact source matches were not found in the Swedish TMX.
