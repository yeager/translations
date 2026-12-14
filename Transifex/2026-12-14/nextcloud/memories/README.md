# Nextcloud `memories` — Swedish review

**Date:** 2026-12-14  
**Status:** In progress; 240 of 674 live rows reviewed (batches 1–6).

Each completed batch has a row-level decision, source context and occurrences, placeholder audit, API readback for every changed target, and tool output. The current cumulative ledger is `memories-reviewed.json`. A fresh live fetch verified all 160 reviewed IDs, sources and targets with zero differences; reviewer/proofread flags were left unchanged. There are 514 rows left, beginning at position 161.

## Progress

| Batch | Rows | Decisions | Changes sent/read back | QA |
|---|---:|---:|---:|---|
| 1 | 1–40 | 40 | 2 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 2 | 41–80 | 40 | 3 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 3 | 81–120 | 40 | 8 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 4 | 121–160 | 40 | 9 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 5 | 161–200 | 40 | 8 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |
| 6 | 201–240 | 40 | 7 | `msgfmt`, `l10n-lint`, `svlang`, Hunspell; 0 placeholder mismatch |

Files named `memories-batch-NNNN-reviewed.json` contain the per-row evidence; corresponding `.sv.po`, tool logs, lint reports and Hunspell findings are saved beside them. `memories-reconciliation-through-240.json` records the fresh API reconciliation. The shared Nextcloud TMX will be updated when this resource is complete.

Batch 5 exposed a Hunspell false positive for the established Swedish technical noun `omindexering`. Both dictionaries now accept it and its regular forms. Evidence and the source citation are saved in `memories-batch-0005-tool-evidence.json`; the tool source was pushed to `yeager/hunspell-sv` main without creating a release.
