# Music Assistant Server format QA and corrections — 2026-12-22

## Source
Reviewed upstream `music-assistant/server` commit `56ebb6c8d970810d0e2c15260f2a58929fce3d01`. English strings are defined in `music_assistant/strings.json` and compiled into `music_assistant/translations/en.json`.

## Live QA findings
Lokalise returned 84 Swedish translations for number/bracket QA flags. Its separate placeholder filter returned zero MA Server entries. A direct placeholder comparison found no placeholder differences in the 84 flagged records. Number flags were largely valid Swedish forms (spelled-out numbers, grouped sample rates, or century names); bracket flags included optional plurals and parenthetical wording that had been translated naturally.

## Corrections saved to Lokalise
- `common.config_entries.auto_play.description`: now uses the actual localized UI label and option: “Strömstyrning” and “Inget”. Confirmed from the current Lokalise label/option keys.
- `provider.filesystem_local.config_entries.content_type.description`: replaced the awkward “mappen/-mapparna” with “mediemappen”.
- `provider.filesystem_local.config_entries.library_sync_audiobooks.description`: changed “Music Assistant biblioteket” to “biblioteket i Music Assistant” and “ljudböcker (filer)” to “ljudboksfiler”.

Direct API readbacks matched all three submitted values.

## QA tools
- l10n-lint: no errors or warnings; one informational boundary note remains because the English source uses “folder(s)” while Swedish uses the natural singular “mediemappen”.
- svlang writing rules and anglicism scan: clean.
- hunspell-sv: no spelling flags in the final strings; “Music” is an expected product-name flag.
- Swedish FOSS terminology: checked “filsystem” and “bibliotek”.
- Swedish TM: no exact entry for these complete source/target pairs.

No source or release files were changed.