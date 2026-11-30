# Discourse Swedish review — release branch 244 — batch 023

Reviewed 35 strings (36 forms), covering logo/manifest/social-card images and font preferences.

- Crowdin API submission and read-back: 36/36 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom placeholder/markup/triple-letter checks passed.
- Crowdin spellcheck flags were manually reviewed: SVG, OpenGraph, the X card format name `summary large image`, and `.svg` file extension.
- Dimension strings preserve their numeric values and `x` separators; source setting keys `logo`, `large_icon`, and `OpenGraph_image` remain unchanged.
- Exact source matches were not found in the Swedish TMX.
