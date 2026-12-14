# 3D Slicer Swedish review — 2026-12-14

This folder records the incremental Hosted Weblate review. The 3D Slicer core Swedish component is already complete and was left untouched. Previously archived work for SlicerRadiomics was also not repeated.

## Current scope

A live API refresh found 374 fuzzy units in four components:

| Component | Fuzzy units at refresh | Reviewed and saved in this pass |
|---|---:|---:|
| MONAILabel | 180 | 160 |
| STC-SEG-103 | 44 | 0 |
| STC-VIS-101 | 68 | 0 |
| SlicerElastix | 82 | 0 |

The 160 MONAILabel units are eight 20-row batches, including corrections to source placeholder errors and medical segmentation terminology. Each was checked against source, context and location, existing 3D Slicer translation memory, Swedish writing rules, anglicism and naturalness checks, and Hunspell (using both the primary and supplementary Swedish dictionaries). API updates were followed by live readback: all 40 have the reviewed target and state 20 (translated, not fuzzy).

Because these components do not have suggestion voting enabled, reviewed changes were written directly to their translations via the Hosted Weblate API. The API snapshots and per-batch review, QA, action, and readback records are retained here. The Hunspell unknown-word lists contain technical/product terms and are diagnostic rather than instructions to add those terms to the dictionary.

## Batch records

- `monailabel-reviewed-batch-001.json` through `monailabel-reviewed-batch-005.json`: source, prior target, reviewed target, context, review rationale, placeholders, and TM matches.
- Corresponding `.sv.ts` / `.targets.txt`: QA inputs.
- Corresponding `.qa.json`, `.svlang-natural-per-row.json`, `.hunspell-unknown.txt`: review checks.
- Corresponding `-api-actions.json` and `-live-readback.json`: Weblate write and verified results.
- `*.sv.units-live.json`, `*.sv.fuzzy-live.json`, and `api-status-current.json`: API baseline.

## Remaining at the initial refresh

140 MONAILabel + 44 STC-SEG-103 + 68 STC-VIS-101 + 82 SlicerElastix = 334 fuzzy units. Continue against a fresh API read before each batch; skip anything already reviewed or changed upstream.

## Progress note

The count above is the initial-refresh baseline. After the first 160 MONAILabel rows were saved and read back, **214** of those baseline fuzzy rows remained. Always refresh current component state before proceeding.
