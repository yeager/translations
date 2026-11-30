# Discourse release, batch 009

- 35 strings reviewed against fresh Crowdin sources and context; 35 Swedish forms prepared.
- Local Crowdin TMX exact matches for “More options” and “Move down” were checked and adopted. Other queried strings had no exact matches.
- Terminology follows the project glossary; `permalink` uses “permanentlänk”, and “emoji” uses the Swedish plural “emojier”. The latter is confirmed by [ISOF’s Frågelådan](https://frageladan.isof.se/faqs/30678), which reports the SAOL forms “en emoji, flera emojier”.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell sv_SE, placeholder and three-identical-letter checks passed.
- Crowdin spellcheck flags “emojier”; it is the correct Swedish plural form, manually verified. Suggestions will not change approval status.
