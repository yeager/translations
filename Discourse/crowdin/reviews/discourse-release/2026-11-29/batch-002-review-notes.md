# Discourse release, batch 002

- 35 strings reviewed against refreshed Crowdin sources and contexts; 37 Swedish forms submitted.
- The single existing pre-translation suggestion (`144906`) was reviewed as a candidate, not accepted automatically; the chosen wording is a reviewed human suggestion.
- Swedish TMX was checked for badge, notification, unlisted-topic, watched-word, and bookmark terms; only the existing `notification` → `avisering` terminology match is relevant.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are product names, identifiers, placeholders, and the established `LinkedIn` brand; reviewed manually.
- Placeholder, plural, HTML, punctuation, forbidden `plugin` term, and triple-identical-letter checks: passed.
- Crowdin QA flagged `CSV-fil`; this is a correct Swedish compound and was accepted after manual review.
- No accelerator markers occur in these strings. Suggestions will be uploaded without approval.
