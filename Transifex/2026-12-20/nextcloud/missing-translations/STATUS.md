# Nextcloud missing Swedish translations

- A paginated API inventory checked all 261 Nextcloud project resources on 2026-12-20.
- It found 118 missing translations in 9 resources: bbb (2), deck (1), forum (31), libresign (42), ownpad (4), passman-webextension (9), spreed (6), text (1), whiteboard (22).
- All 118 were translated, submitted via API, and verified by GET readback.
- The matching source/target pairs were added to `sv-nextcloud.tmx`; exact source and target validation passed for all 118.
- The two previously archived resources, Polls and the other Nextcloud resources, remain separate review scopes. This archive records missing-row completion only, not a full row-by-row review of every resource.
- QA: Swedish writing rules passed. Placeholder checks passed. L10n lint reports one colon punctuation warning in the long extension rules help text; its colon is present in the translation, and the warning is a checker false positive.
