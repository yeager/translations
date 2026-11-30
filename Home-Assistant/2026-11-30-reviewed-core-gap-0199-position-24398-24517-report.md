# Home Assistant Core review batch 0199

- Date: 2026-11-30
- Lokalise positions: 24,398–24,517 (120 strings)
- Source revision: `45570187c1096169efe67aad1dcf0890aef6f935`
- Coverage: 22 direct source matches, 8 live reference edges (all 8 matched their current owners), and 90 keys whose old source paths are absent. The 90 historic entries had prior report traces and were checked against those records. Of these, 84 have current shared sensor-class equivalents with live-matching English and Swedish values after correction; six have no direct current equivalent and remain explicitly documented as historical follow-ups.
- Outcome: Three active-string corrections and one retroactive correction to the old VOC selector were saved and API-read back. The VOC entry now matches the current shared sensor class “VOC-halt”. Other changes corrected Tessie's backup-power capability, Growatt PV2 power terminology (W, POWER device class), and a Roborock drying-error label. Eight references matched live owners.
- QA: 0 empty targets, 0 plural rows, 0 placeholder mismatches. `svlang` writing rules and anglicism checks passed. Hunspell accepted all Swedish words in both updated dictionaries; `PV2` is a technical identifier. hunspell-sv regression suite: 22 tests passed.
- Tool update: Added `VOC-halt` to the Hunspell dictionaries and spelling regression list; the complete test suite passed. No package release was created (release cadence is limited to once daily).
- Lokalise review flags were left unchanged because the account lacks review permission, as reported by the user.
- TMX: 63,207 translation units; SHA-256 `c264aa0a3cae1b9851a91e09dcf80195ffc8f7432ef700270d533ea6a1841f6f`.
- Next position: 24,518. Remaining: 53,337 of 77,854 indexed keys.
