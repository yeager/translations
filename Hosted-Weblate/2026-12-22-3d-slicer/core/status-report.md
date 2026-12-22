# 3D Slicer — Swedish review report (2026-12-22)

## Component and release
- Component: `3D Slicer` (`3d-slicer/3d-slicer`, Swedish), Qt TS format.
- Source file: `translations/Slicer_*.ts`; full server export captured once today as `sv-before.ts`.
- Upstream source reviewed: latest translation source `Slicer_en-US.ts` from SlicerLanguageTranslations (source metadata in `source-repository.json`).
- Official download page lists stable 5.12.4 (2026-09-10) and preview 5.13.0 (2026-12-21), so the project is active.
- Workflow: no configured workflow URL. `locked=false`; `auto_lock_error=true`; repository API returned permission denied in the initial check.

## Statistics
- Before: 5849/5849 translated (100.0%), fuzzy 0, failing checks 29.
- After readback: 5849/5849 translated (100.0%), fuzzy 0, failing checks 35.
- 28 existing Swedish strings reviewed and corrected in the local review file; 0 new translations. All 28 exact target strings were already present on the server when checked, so no additional upload was made. Every readback matched the reviewed target; 28 units remain `pending` in Weblate.
- Server failing-check count rose from 29 to 35 during the observed period. Five of the 28 reviewed units currently have a failing check; this is recorded as server state, and was not cleared by changing the target.

## Main fixes in the reviewed delta
- Corrected mixed English and misleading output labels (`Output Files`, `OutputDirectory`, `Output Model`, `Output model`).
- Replaced “casta/casting” with context-appropriate “konvertera”.
- Improved DICOM Patcher terminology and instructions, including input/output directories, UID, partial anonymization and import directions.
- Repaired the Slicer Welcome paragraph while preserving its exact `https://www.slicer.org` link and HTML anchor.
- Localized ScreenCapture rotation labels `Yaw` and `Pitch` as `Girning` and `Tippning`.
- Clarified Grow from Seeds wording; kept code variables and technical identifiers intact.

## Validation
- Qt TS XML parse: passed.
- `pyside6-lrelease -fail-on-invalid`: passed; 5,849 translations generated, 0 unfinished.
- `l10n-lint --language sv` (without `--gtk`): 0 errors, 1 warning, 50 informational findings. The warning is a number-range dash false positive in a citation/bibliography block (`PAR-07-249: R01CA131718`); the text is an identifier, not a numeric range. Informational decimal-comma findings preserve the same numeric values in Swedish; other information is unchanged legacy text.
- Placeholder and markup structure comparison: passed for all 28 changes. URL, plural and accelerator checks found no substantive mismatches; URLs remain unchanged (terminal punctuation is sentence punctuation).
- `svlang` anglicism scan: 43 hits, mostly names and technical vocabulary (e.g. Insight Toolkit, Mesh, Editor, Pitch). Remaining actionable-looking hits were reviewed; product/community names and technical labels are retained where appropriate.
- `svlang` writing rules: 2 findings, both `www` in a visible URL/context; no prose issue.
- Hunspell Swedish scan: 3,118 unknown tokens, mostly program identifiers, names, clinical/medical terms, file formats, abbreviations, compounds and citation text. The complete list is in `hunspell-unknown-final.txt`; individual exceptions are not silently treated as spelling errors.
- TBX: unit snapshot has empty per-unit `tbx_terms`; no component TBX terms were supplied by this component snapshot.

## Artifacts
- `sv-before.ts`: original full server file.
- `en-source.ts`: English source reference.
- `sv-reviewed.ts` and `review.diff`: reviewed local file and exact 28-string delta.
- API unit snapshot, pre/post stats, quality check exports, l10n-lint/svlang/hunspell outputs, server readback and upload decision are kept alongside this report.

## Blockers / follow-up
- No new API write was needed because all 28 target strings already matched the reviewed file on the server. They remain pending in Weblate’s workflow.
- Component auto-lock error and repository permission denial remain unresolved.
- No other component under 3D Slicer was modified in this pass.
