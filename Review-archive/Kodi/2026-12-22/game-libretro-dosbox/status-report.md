# Kodi game.libretro.dosbox — Swedish review progress

Review date: 2026-12-22
Project activity: active. Kodi 21.3 Omega was released in December 2025; Kodi 22 Piers RC2 was published 2026-11-12.

## Component and language

- Weblate project/component: `kodi-add-ons-game/game-libretro-dosbox`
- Language: `sv_se` (Swedish)
- Source: `en_gb`, reconstructed from the complete Weblate source-unit API export because direct source-file download was denied.
- Before review: 10/951 translated (1%), 0 fuzzy, 1 failing check.
- Current server status after batch 07: 850/951 translated (89.4%), 0 fuzzy, 0 failing checks; 101 unique units remain unfinished.
- Batches 01–07 added 840 translated units. Every batch was uploaded through the API and read back exactly. QA and wording fixes were also uploaded and verified.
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

Batch 03 also corrected six labels, a DOS path boundary, and two long descriptions. Batch 06 resolved all 17 server-flagged entries, then made five terminology/wording refinements. Batch 07 localized FluidSynth sampling and effect settings plus MT-32 hardware descriptions; runtime numbers and model identifiers were preserved where they act as technical values.

## Validation

- `msgfmt --check --check-format`: full reviewed PO and batch files passed.
- `l10n-lint` without `--gtk`: each delta has 0 errors and 0 warnings. The full file reports 101 missing-translation errors because 101 unique units remain unfinished; it has 0 warnings.
- `svlang check`: 10.0/10; the remaining flagged items are technical or uncommon terms listed in the Hunspell review artifact.
- `svlang skrivregler`: no writing-rule errors.
- Hunspell Swedish: technical names, hardware models, option IDs, key names, file formats and established audio/emulation terms were retained or reviewed; unknown tokens are saved in `hunspell-full-unknown.txt`; batch 07 exceptions are listed in `hunspell-exceptions-batch-07.txt`.
- TBX: 105 bilingual terminology entries parsed from the Kodi glossary. Established terminology file used for l10n-lint.
- Custom checks: placeholders, literal percentages, `[CR]` markup, newlines, URLs and Windows paths matched; 0 issues.

## Next work

Continue with the next 101 unfinished units. Keep local source/working files and upload only validated deltas. Verify exact API readback and zero failing checks after each upload.
