# Discourse release, batch 012

- 35 strings reviewed against fresh Crowdin source and context; 36 Swedish forms prepared.
- Existing Swedish branch terminology for “Onebox” and “Watched words” was checked and retained (“Onebox”, “bevakade ord”). The term “scope” is rendered as “behörighetsomfattning” in the API-key context.
- For the tag group concept, “tagg-grupp” is used with a hyphen to comply with the rule against three identical letters in a row; related error messages distinguish tag groups from user groups.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell sv_SE, placeholder and repeated-letter checks passed.
- Local Crowdin TMX had no exact phrase matches. Suggestions will not change approval status.
- Crowdin QA flagged “Onebox”, “API-nyckel/API-nycklar” and “Discourse”; these are the feature/product name and correct Swedish technical compound.
