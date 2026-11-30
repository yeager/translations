# Discourse Swedish review — release branch 244 — batch 018

Reviewed 35 strings for meaning, terminology, consistency across duplicate strings, punctuation, search terms, placeholders, markup and repeated letters.

- Crowdin API submission and read-back: 35/35 verified.
- Approval IDs unchanged; Swedish approved phrases remain 6,339.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` and custom placeholder/markup/triple-letter checks passed.
- Crowdin spellcheck flags manually reviewed: `smtp`, `mailgun`, `sendgrid` and the product name `Discourse`.
- Two repeated source strings were given identical Swedish translations; the local PO contains one copy of each duplicate for valid gettext compilation, while both Crowdin string IDs were submitted and verified separately.
- `l10n-lint` reports a max-length warning for the hidden pipe-separated email admin search terms and one informational ratio for the hidden changelog terms. The localized synonyms are retained for search usefulness.
- Exact source matches were not found in the Swedish TMX.
