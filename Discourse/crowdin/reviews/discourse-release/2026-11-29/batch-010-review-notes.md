# Discourse release, batch 010

- 35 strings reviewed against current Crowdin source/context; 38 Swedish forms prepared.
- The confirmation phrase for bulk deletion uses the same exact text in the prompt and input string for each plural form. “Användarkonto/-konton” distinguishes the forms naturally. Existing approved checkbox labels for badge visibility were checked in the current Swedish branch and reused verbatim.
- Discourse terms follow the glossary: “utmärkelse” for badge, “ämne” for topic, “inlägg” for post, and “personligt meddelande” for personal message.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, and custom placeholder and repeated-letter checks passed. Local Crowdin TMX had no exact matches.
- Suggestions will not change approval status.
