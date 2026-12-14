# Nextcloud `memories` — Swedish review

**Date:** 2026-12-14  
**Status:** Complete; all 674 live rows reviewed (17 batches).

Each row has an individual decision, source context and occurrences, placeholder audit and QA evidence. The cumulative ledger is `memories-reviewed.json`. Final fresh API reconciliation confirms all 674 IDs, source forms and final target forms match; there are no empty targets or unexpected IDs. Reviewed/proofread flags remain untouched.

## Progress

| Batch | Rows | Decisions | Changes sent/read back | QA |
|---|---:|---:|---:|---|
| 1 | 1–40 | 40 | 2 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 2 | 41–80 | 40 | 3 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 3 | 81–120 | 40 | 8 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 4 | 121–160 | 40 | 9 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 5 | 161–200 | 40 | 8 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 6 | 201–240 | 40 | 7 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 7–17 | 241–674 | 434 | 28 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |

Files named `memories-batch-NNNN-reviewed.json` contain the per-row evidence; corresponding `.sv.po`, tool logs, lint reports and Hunspell findings are saved beside them. `memories-final-reconciliation.json` records the final fresh API audit. The 674 reviewed rows have been added to the shared Nextcloud TMX.

Batch 5 exposed a Hunspell false positive for the established Swedish technical noun `omindexering`. Both dictionaries now accept it and its regular forms. Evidence and the source citation are saved in `memories-batch-0005-tool-evidence.json`; the tool source was pushed to `yeager/hunspell-sv` main without creating a release.
