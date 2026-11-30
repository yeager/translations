# Discourse Swedish review — release branch 244 — batch 015

Reviewed 35 strings for Swedish meaning, terminology, placeholders, HTML markup, hidden search terms and the repeated-letter constraint.

- Crowdin API submission and read-back: 35/35 forms verified.
- Crowdin approval IDs: unchanged; Swedish approved phrases remain 6,339.
- Local QA: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler` passed.
- “plugin” is translated as “insticksmodul”; API identifier placeholders stay intact.
- Crowdin spellcheck flags technical or established forms (`px`, `emojier`, `Discourse`, `unicode`, `ltr`) were reviewed manually. The `emojier` form follows SAOL usage. The number QA warning on the image size was avoided by preserving the source measurement exactly as `1100x300px`.
- Hunspell flags are recorded in `batch-015-hunspell-flags.txt`; these are units, markup attributes, placeholders, product names, or established technical terms.
- Exact source matches were not found in the Swedish TMX.
