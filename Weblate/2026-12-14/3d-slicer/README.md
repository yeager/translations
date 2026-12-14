# 3D Slicer Swedish review — 2026-12-14

This folder records the incremental Hosted Weblate review. The 3D Slicer core Swedish component is already complete and was left untouched. Previously archived work for SlicerRadiomics was also not repeated.

## Current scope

A live API refresh found 374 fuzzy units in four components:

| Component | Fuzzy units at refresh | Reviewed and saved in this pass |
|---|---:|---:|
| MONAILabel | 180 | 180 |
| STC-SEG-103 | 44 | 44 |
| STC-VIS-101 | 68 | 67 reviewed from fresh fuzzy snapshot |
| SlicerElastix | 82 | 82 |

All 180 baseline fuzzy MONAILabel units have been reviewed in nine 20-row batches, including corrections to source placeholder errors and medical segmentation terminology. Each was checked against source, context and location, existing 3D Slicer translation memory, Swedish writing rules, anglicism and naturalness checks, and Hunspell (using both the primary and supplementary Swedish dictionaries). API updates were followed by live readback: all 40 have the reviewed target and state 20 (translated, not fuzzy).

Because these components do not have suggestion voting enabled, reviewed changes were written directly to their translations via the Hosted Weblate API. The API snapshots and per-batch review, QA, action, and readback records are retained here. The Hunspell unknown-word lists contain technical/product terms and are diagnostic rather than instructions to add those terms to the dictionary.

## Batch records

- `monailabel-reviewed-batch-001.json` through `monailabel-reviewed-batch-009.json`: source, prior target, reviewed target, context, review rationale, placeholders, and TM matches.
- Corresponding `.sv.ts` / `.targets.txt`: QA inputs.
- Corresponding `.qa.json`, `.svlang-natural-per-row.json`, `.hunspell-unknown.txt`: review checks.
- Corresponding `-api-actions.json` and `-live-readback.json`: Weblate write and verified results.
- `*.sv.units-live.json`, `*.sv.fuzzy-live.json`, and `api-status-current.json`: API baseline.

## Remaining at the initial refresh

MONAILabel has been completed and verified. STC-SEG-103 and STC-VIS-101 have been completed and verified. The fresh STC-VIS-101 snapshot contained 67 fuzzy rows (one of the earlier 68 had already changed upstream); all 67 were reviewed. The remaining baseline scope is 82 SlicerElastix fuzzy units. Continue against a fresh API read before each batch; skip anything already reviewed or changed upstream.

## Progress note

The count above is the initial-refresh baseline. The final API snapshot confirms MONAILabel is fully translated with no fuzzy units remaining. Always refresh current component state before proceeding.

The STC-SEG-103 review is recorded in `stc-seg-103-reviewed-batch-001.json` through `stc-seg-103-reviewed-batch-003.json`, each with QA and API readback artifacts. Final API statistics are in `stc-seg-103-final-stats.json`.

The STC-VIS-101 review is recorded in `stc-vis-101-reviewed-batch-001.json` through `stc-vis-101-reviewed-batch-004.json`, each with QA and API readback artifacts. Final API statistics are in `stc-vis-101-final-stats.json`.

The SlicerElastix review is recorded in `slicerelastix-reviewed-all.json`, with API actions, live readback, and final statistics in the matching files.
