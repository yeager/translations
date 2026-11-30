# Discourse release, batch 008

- 35 strings reviewed against fresh Crowdin sources and contexts; 36 Swedish forms prepared.
- Local Crowdin TMX exact matches for “Copy link” and “More options” were checked and adopted. No other queried phrases had exact matches. Crowdin’s exact TM suggestion for the password instruction’s other plural form was retained; a distinct but equivalent Swedish wording is used for the one form.
- Terminology follows the Discourse glossary, including “insticksmodul” for plugin, “ämne” for topic, and “flaggtyp” for custom report types. `H:mm` is retained for Swedish 24-hour time. The “link clicked” screen-reader text is reviewed as a fragment appended to the link label.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell sv_SE, placeholder/markup checks and the three-identical-letter check passed. Hunspell flags are technical identifiers/placeholders, reviewed manually.
- Strings will be submitted as suggestions only; the existing exact plural form will be retained without changing approval status.
- Crowdin QA flagged the comma in `%{username}, visa profil` as a possible spelling issue; it is required by the source syntax and makes the screen-reader phrase clear.
