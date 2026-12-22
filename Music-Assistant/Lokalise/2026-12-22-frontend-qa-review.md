# Music Assistant Frontend Swedish QA review — 2026-12-22

## Source
Reviewed upstream `music-assistant/frontend` commit `1523fd9a57235dc83201520cf70d079005b4050b`, including the live English and Swedish translation catalogs and usage in the music quiz and smart playlist UI.

## QA results
- Lokalise returned 19 number/bracket QA records; no placeholder QA issues.
- Compared 204 spelling/grammar flagged translations. l10n-lint reported no errors or warnings; one informational source-equals-translation finding was the intentionally unchanged branded “Home Assistant Link”.
- svlang writing rules and anglicism scan: clean.
- hunspell-sv was reviewed across the flagged entries. Most flags were proper names, product/protocol names, identifiers and technical compounds. Corrected concrete issues found in that review.
- Swedish FOSS terminology exact match: “Track artist” → “Spårartist”. Other candidate strings had no exact MA canonical TM pair.

## Corrections saved to Lokalise
1. `onboarding::steps::core_settings::remote::builtin::hint`: fixed the broken URL to `app.music-assistant.io` and corrected “QR-koden”; preserved `{system}`, `{network}` and `{remote_access}`.
2. `settings::genre_statistics`: corrected the typo to “Administration av genrebiblioteket”.
3. `settings::storage::kind::builtin_media`: changed the label to “Mediemapp för Home Assistant”.
4. `providers::ai_radio::validation::optional_chance_numeric`: rephrased the message as “sannolikheten för OPTIONAL” while preserving the literal rule identifier and both placeholders.
5. `sort::track_artist_name` and `sort::track_artist_name_desc`: changed “Låtartist” to the termbank-supported “Spårartist”.

Direct Lokalise API readbacks matched all six submitted values. No source or release files were changed.