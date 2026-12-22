# Kodi game.libretro.dosbox — Swedish review progress

Review date: 2026-12-22
Project activity: active. Kodi 21.3 Omega was released in December 2025; Kodi 22 Piers RC2 was published 2026-11-12.

## Component and language

- Weblate project/component: `kodi-add-ons-game/game-libretro-dosbox`
- Language: `sv_se` (Swedish)
- Source: `en_gb`, reconstructed from the complete Weblate source-unit API export because direct source-file download was denied.
- Before review: 10/951 translated (1%), 0 fuzzy, 1 failing check.
- After batch 03: 370/951 translated (38.9%), 0 fuzzy, 0 failing checks.
- This review added 360 translated units across batches 01–03 and corrected 24 existing/newly reviewed targets (15 QA corrections in batch 01, 6 scaler-label corrections, 1 DOS path correction, and 2 line-reviewed long descriptions in batch 03). The component is still in progress; 581 unique units remain unfinished.

## Batch 03

- New unit range: `#30270`–`#30389` (120 entries).
- Batch file: `batch-03-delta.po`.
- Additional corrections: scaler labels in `batch-03-qa-corrections.po`; DOS path punctuation in `batch-03-path-correction.po`; two clearer long descriptions in `batch-03-existing-corrections.po`.
- API upload accepted all 120 batch entries. Readback matched all targets; the nine correction targets were also checked against live units.
- Server status after upload: 370/951 translated, 0 fuzzy, 0 failing checks.
- Scaler option names were translated only where Weblate QA accepted the localized value; values with runtime-sensitive algorithm identifiers were retained as needed. The source add-on settings file was checked for the option definitions.

## Validation

- `msgfmt --check --check-format`: full reviewed PO and batch files passed.
- `l10n-lint` without `--gtk`: batch 03 has 0 errors and 0 warnings. Full file reports 581 missing-translation errors because the component is not complete; 0 warnings.
- `svlang check`: 10.0/10; the earlier long-sentence heuristics cleared after tightening two descriptions while preserving all source details.
- `svlang skrivregler`: no writing-rule errors.
- Hunspell Swedish: unknown-token list retained for review; entries are technical names, DOS option values, keyboard shortcuts, or established terms. See `hunspell-exceptions-batch-03.txt` and `hunspell-full-unknown.txt`.
- TBX: 105 bilingual terminology entries parsed from the Kodi glossary. Established terminology file used for l10n-lint.
- Custom checks: placeholders, literal percentages, `[CR]` markup, newlines, URLs, and Windows paths matched; 0 issues.

## Blockers and next work

No blocker for this component. Continue local review in batches of at most 120 entries, upload each validated delta through the Kodi Weblate API, and verify exact server readback and failing-check count after every upload.
