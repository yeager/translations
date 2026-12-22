# Kodi game.libretro.dosbox — Swedish review progress

Review date: 2026-12-22
Project activity: active. The Kodi DOSBox add-on page lists version 0.74.0.34, released 2026-05-11; Kodi 22 Piers RC2 was published 2026-11-12. [Official add-on release page](https://kodi.tv/addons/omega/game.libretro.dosbox/).

## Component and language

- Weblate project/component: `kodi-add-ons-game/game-libretro-dosbox`
- Language: `sv_se` (Swedish)
- Source: `en_gb`, reconstructed from the complete Weblate source-unit API export because direct source-file download was denied.
- Before review: 10/951 translated (1%), 0 fuzzy, 1 failing check.
- Current server status after batch 08: 951/951 translated (100%), 0 fuzzy, 0 failing checks; no unfinished unique units remain.
- Batches 01–08 added 941 translations on top of the original 10. Every batch was uploaded through the API and read back exactly. QA and wording fixes were also uploaded and verified.
- This component is still in progress; no blocker currently prevents further review.

## Batch history

| Batch | Context range | Added | Verified | Server translated after batch | QA failures after fixes |
| --- | --- | ---: | ---: | ---: | ---: |
| 01 | `#30030`–`#30149` | 120 | 120/120 | 130/951 | 0 |
| 02 | `#30150`–`#30269` | 120 | 120/120 | 250/951 | 0 |
| 03 | `#30270`–`#30389` | 120 | 120/120 | 370/951 | 0 |
| 04 | `#30390`–`#30509` | 120 | 120/120 | 490/951 | 0 |
| 05 | `#30510`–`#30629` | 120 | 120/120 | 610/951 | 0 |
| 06 | `#30630`–`#30749` | 120 | 120/120 | 730/951 | 0 |
| 07 | `#30750`–`#30869` | 120 | 120/120 | 850/951 | 0 |
| 08 | `#30870`–`#30970` plus correction `#30124` | 101 new, 1 corrected | 102/102 | 951/951 | 0 |

Batch 03 also corrected six labels, a DOS path boundary, and two long descriptions. Batch 06 resolved all 17 server-flagged entries, then made five terminology/wording refinements. Batch 07 localized FluidSynth sampling/effect settings and MT-32 hardware descriptions. Batch 08 completed the remaining MT-32, Pinhack and logging strings, and corrected the old shared `auto` label to `Automatiskt`. Weblate flagged `Pinhack` as source-equal; the descriptive label `Pinhack för flipperspel` passed after the one-entry QA correction. Source values and technical identifiers remain unchanged.

## Validation

- `msgfmt --check --check-format`: full reviewed PO and batch files passed.
- `l10n-lint` without `--gtk`: all deltas have 0 errors. Batches 01–07 had no warnings; batch 08 and the final full file have no missing translations and 45 `number-range-dash` warnings for exact Pinhack runtime values such as `300-310`; these are documented in `qa-exceptions-batch-08.md` and preserved from `source-settings.xml`. It also reports an informational numeric mismatch for the localized sample-rate label `49.716kHz` → `49,716 kHz`.
- `svlang check`: 10.0/10 on the full file. Its rare-word list and Hunspell unknown tokens are technical names, settings identifiers, game titles or documented audio terms in the batch exception files.
- `svlang skrivregler`: no writing-rule errors.
- Hunspell Swedish: technical names, hardware models, option IDs, key names, file formats and established audio/emulation terms were retained or reviewed; unknown tokens are documented in `hunspell-exceptions-batch-07.txt` and `hunspell-exceptions-batch-08.txt`.
- TBX: 105 bilingual terminology entries parsed from the Kodi glossary. Established terminology file used for l10n-lint.
- Custom checks: placeholders, plural forms, literal percentages, markup, newlines, URLs, trailing spaces and source IDs matched; 0 issues across the full file.

## Next work

All 951 unique units are now translated. The final API readback matched batch 08 exactly and reports 0 fuzzy and 0 failing checks.
