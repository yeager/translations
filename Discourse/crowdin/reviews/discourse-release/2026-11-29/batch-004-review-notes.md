# Discourse release, batch 004

- 35 strings reviewed against freshly fetched Crowdin sources and context; 36 Swedish forms prepared.
- Local Swedish TMX was checked for password policy, user fields, flag types, webhook events and topic-list terms; no exact usable matches found. Discourse glossary terminology applied.
- `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed. Hunspell flags are ICU identifiers, placeholders, or technical terms; reviewed manually.
- Custom checks passed: plural shapes and `%{count}`, ICU variables (`count`, `ratio`), all ICU branch names, braces and line breaks, and the ban on “plugin” and three identical letters.
- Crowdin spellcheck flagged “granskningskön” and “webhook-händelse/-händelser”; both are intentional Swedish technical compounds.
- Submitted 36 forms as suggestions through Crowdin API. Readback verified 36/36; approval set remained unchanged at 3,592.
