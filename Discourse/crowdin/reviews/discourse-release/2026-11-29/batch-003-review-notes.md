# Discourse release, batch 003

- 35 strings reviewed against freshly read Crowdin sources and contexts; 38 Swedish forms prepared.
- Swedish TMX was checked for bookmark reminders, custom flags, field requirements, password validation, community information and webhook terms; no relevant phrase matches were found.
- Discourse glossary terminology applied: “insticksmodul” for plugin; “ämne” for topic; “avisering” for notification; “webhook” retained as technical term.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed.
- Hunspell flags are placeholders, product terms or accepted technical terms; reviewed manually.
- Placeholder, plural, HTML, punctuation, forbidden `plugin` term, and triple-identical-letter checks: passed. No accelerator markers are present.
- Crowdin spellcheck flagged `Bannerbild`; it is an accepted Swedish compound, and both l10n-lint and Hunspell accepted it.
- Crowdin submissions are suggestions only; no approvals will change.
