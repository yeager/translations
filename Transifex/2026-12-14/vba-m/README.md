# VBA-M Swedish localization review — 2026-12-14

Project: VisualBoyAdvance-M, Transifex resource `o:bgk:p:vba-m:r:wxvbam`.
Release eligibility: official v2.2.3, dated 2025-10-25; see `release-evidence.json`.

## Review

- Resource size: 1,253 source strings and 1,253 Swedish translation rows.
- Manually reviewed in source order: all 1,253 rows.
- 12 previously empty translations completed; 121 existing translations corrected.
- Every changed translation was submitted to Transifex and read back for verification.
- Transifex reports zero untranslated strings. The account cannot mark entries reviewed/proofread; the API still reports those workflow flags as false.
- `row-review-001-1253.tsv` records each source string, previous translation, final Swedish text, decision and correction note.

## Checks

- `msgfmt --check`: passed; details in `msgfmt-check.txt`.
- `l10n-lint`: 0 errors, 0 warnings; see `l10n-lint.txt`. Informational accelerator/source-equals-target notices remain.
- `svlang` and Hunspell-SV were run on reviewed text. Most flags are technical names, acronyms or code identifiers.
- Swedish TM and Swedish FOSS terminology resources were consulted; lookup notes are in `terminology-lookups.txt`.

`translations-before.json`, `translations-final-current.json`, API receipts and `final-53-readback.json` preserve review and readback evidence. `vba-m-sv-review.po` is the final PO export.
