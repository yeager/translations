# Tuner Swedish localization review (2026-12-10)

Reviewed all 704 Swedish rows in the four Weblate components line by line:

| Component | Rows reviewed | Translated | Fuzzy | Weblate failing checks |
|---|---:|---:|---:|---:|
| `tuner-ui` | 180 | 180 | 0 | 4 |
| `extra` | 35 | 35 | 0 | 0 |
| `countries-languages` | 437 | 437 | 0 | 2 |
| `glossary` | 52 | 52 | 0 | 0 |

The 437 country and language labels were checked against the Swedish Government's *Utrikes namnbok* (2024) and Swedish CLDR names. Corrected 254 entries, including mistranslations such as `China` → `Kina`, `Turkey` → `Turkiet`, `Chad` → `Tchad`, and multiple malformed language names. The glossary received 17 corrections, including untranslated and inconsistent entries. A final spellcheck pass also found two English remnants in previously reviewed rows: `Trending Stations...` and `community-driven`; both were corrected and saved.

All 704 rows were fetched again from the Weblate API after changes. There are no duplicate source/context pairs with conflicting Swedish targets. Weblate now reports 100% translated for each component, zero fuzzy rows, and the same 6 nonblocking failing-check flags: four in `tuner-ui` and two in `countries-languages`. These checks apply to known capitalization/plural/abbreviation cases and are recorded in `manifest-final.json` and the API readback snapshots.

One glossary entry, `MusicBrainz` (unit 221757003), has an empty target and is locked read-only by Weblate. The API rejected the write with `permission_denied: The string is read-only`; its correct local TM target is recorded as `MusicBrainz` and clearly marked as not saved upstream. This is the only row without a live Swedish target; no other update failed.

The consolidated context-preserving TMX contains all 704 reviewed rows (705 translation units, with the plural form stored separately) at the root of `yeager/swedish-tm` as `sv-weblate-tuner.tmx`. The review files and snapshots are saved in `yeager/translations`.

Validation: `msgfmt --check` passes; `svlang` reports no anglicisms or style-rule issues. `l10n-lint`'s capitalization heuristic warns on lower-case Swedish language names, which follow Swedish spelling; its two short-length warnings are the correct country labels `Laos` and `USA`. Hunspell flags technical names, geographic names and language names, recorded in `hunspell-unknown.txt`.

Country-name reference: [Utrikes namnbok, 12th revised edition (2024)](https://www.regeringen.se/informationsmaterial/2024/04/utrikes-namnbok/). Language labels use [Unicode CLDR](https://cldr.unicode.org/).
