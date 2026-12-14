# VBA-M Swedish localization review — 2026-12-14

Project: VisualBoyAdvance-M, Transifex resource `o:bgk:p:vba-m:r:wxvbam`.
Release eligibility: official v2.2.3, dated 2025-10-25; see `release-evidence.json`.

## Progress

- Resource size: 1,253 source strings and 1,253 Swedish translation rows.
- Manually reviewed in source order: rows 1–300 (300 rows).
- 12 previously empty translations completed.
- 29 existing translations corrected; 5 emulator save-state translations were subsequently revised to follow the Swedish translation memory.
- All 41 changed entries were read back from Transifex and matched the submitted text.
- Remaining manual review: rows 301–1,253 (953 rows).
- Transifex currently reports zero untranslated strings. No entries are marked reviewed/proofread; this audit does not claim reviewer status.

`row-review-001-300.tsv` records each reviewed row with its prior and current translation. `translations-before.json` and `translations-final-current.json` preserve the API snapshots. The PO export is `vba-m-sv-review.po`.

## Checks

- `msgfmt --check`: passed.
- `l10n-lint`: 0 errors, 3 warnings. Warnings are retained for review; see `l10n-lint.txt`.
- `svlang` and the project Hunspell-SV dictionary were run on reviewed text. Most flags are technical names, acronyms, or code identifiers; details are in the corresponding output files.
- Swedish TM consulted for emulator state terminology; the FOSS term bank was queried for network and plugin terminology.
