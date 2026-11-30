# Discourse Swedish review — release branch 244 — batch 022

Reviewed 35 strings (39 forms), including locale selection, validation plurals, and parallel site-logo size/appearance labels.

- Crowdin API submission and read-back: 39/39 forms verified. The existing exact TM plural for string 194739 (`other`) was retained; its matching `one` form was submitted.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- Crowdin API QA returned no flags for the final wording.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom markup/placeholder/triple-letter checks passed.
- Local punctuation notes: the dark-mode logo labels use Swedish wording without parentheses; dimensions preserve source values and `x` separators.
- Exact TM evidence is in `batch-022-existing-form-verification.json` (one exact form retained). No other exact source matches were found in the TMX.
