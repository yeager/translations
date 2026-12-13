# Hosted Weblate Swedish review — 2026-12-13

Scope: 3D Slicer, Afinity, Actual Budget, ADS-B Station, Battery Tracker, AIOStreams, Barcode Buddy, ApkUp, ADB Explorer and Baresip. Counts below are live API counts where available; “translated” may include pending translations and should not be read as approved status.

## Changes in this pass

- **Actual Budget:** 147 missing/fuzzy rows reviewed and submitted as suggestions (101 new submissions, 46 identical suggestions already existed); six fuzzy rows reconciled against existing suggestions. Actual requires voting. A live audit checked 89 related units: all 89 have our suggestion at one vote; zero had reached two votes. The remaining 64 calls were rate-limited (503). Nothing was directly forced into the translation.
- **ApkUp Android App:** 23 previously empty strings reviewed and saved through the API. Readback confirmed all 23. This component's export includes them as translated, but review acceptance is pending. Local QA: l10n-lint 0 errors/0 warnings; svlang writing rules 0, anglicisms 0. TM exact matches: 2; exact FOSS terminology matches: 8. Hunspell flagged technical compounds/placeholders for manual review.
- **ApkUp Website:** three units have blank English source and blank Swedish target. They cannot be translated safely without source text; recorded in `source-defects.json` for project maintainers. Current live translation 839/842.
- **ADB Explorer Resources:** two new rows and one fuzzy row reviewed, corrected/saved, API readback confirmed. Pending review. Local QA: l10n-lint 0 errors/0 warnings; svlang writing rules 0, anglicisms 0. Exact FOSS term match: 1.
- **Barcode Buddy:** 32 fuzzy rows have prior reviewed suggestions from the existing local backup. Weblate component and glossary are locked (`manage_units=false`), so no direct updates were possible; existing suggestions were not duplicated or overwritten. Current live translation 5/37.
- **Afinity:** delta compared against earlier reviewed snapshot; newly added/changed strings reviewed and translated. Live 3943/3943.
- **ADS-B Station:** Card completed; Integration and Answers were already complete. Live counts 327/327, 57/57, 91/91.
- **Battery Tracker:** App complete, 52/52.
- **AIOStreams:** web app delta reviewed, including 48 new/changed strings; corrected four ICU plural placeholders and verified through API. Web 1559/1559; Android 16/16.
- **Baresip:** already complete from prior review: app 414/414, store metadata 449/449, glossary 1/1.
- **3D Slicer:** 40 SlicerRadiomics strings completed and several corrections made in this pass; four other components still have 374 fuzzy rows requiring review. Live snapshots are in `3d-slicer/api-status-current.json`.

## Live component status

See `live-status.json` for API counts and failing-check totals. Failing checks remain on several older catalogs and need their own row-level audit; 100% translated is not equivalent to every check passing.

## Review evidence

Each project folder contains API snapshots, row-level change/readback logs, PO/TMX or tool QA outputs as applicable. API tokens are not stored in this report. Source-code clones used for context have been removed from the dated artifact tree.
