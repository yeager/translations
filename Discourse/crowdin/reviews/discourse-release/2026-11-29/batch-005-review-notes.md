# Discourse release, batch 005

- 35 strings reviewed against freshly fetched Crowdin sources and context; 40 Swedish forms prepared.
- Local Swedish Crowdin TMX was checked for the slow-mode, member-count, topic-map and FormKit phrases; no exact usable matches were found. One Crowdin pretranslation for the “too short” plural was reviewed as a suggestion, and both Swedish plural forms were supplied.
- Discourse glossary terminology applied; “ämne” used for topic. Protocol and product names remain unchanged. “Render” is translated as “rendera”.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, and `svlang skrivregler`: passed. Hunspell flags are placeholders or protocol/product terms, reviewed manually.
- Custom checks passed for plural forms, `%{count}` and `%{formatted_number}`, forbidden “plugin”, and the three-identical-letter rule. Crowdin QA numeric check for “8 hours” is preserved as “8:e timme”.
- All strings were prepared as suggestions; no approval status is changed.
- Crowdin rejected one proposed “other” form as an exact duplicate of its existing TM suggestion. The pre-existing form was retained; the resume script skipped exact existing forms and rechecked the full source and approval set. All 40 forms (including the retained TM form) were verified; no approvals changed. The initial API pass stopped on the duplicate before creating any approval.
