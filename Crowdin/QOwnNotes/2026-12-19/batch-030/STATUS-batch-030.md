# QOwnNotes Swedish localization — batch 030

Date: 2026-12-19

## Scope and live preflight

- Latest upstream release checked before work: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete English TS snapshot downloaded earlier today.
- Refreshed component list, Swedish statistics, all source strings, and workflow status immediately before the batch. `QOwnNotes_en.ts` (ID 1) was active with no workflow. Source file: 2,890 strings; selected 50 live untranslated strings spanning main window selection actions, light/dark mode prompts, Harper, Markdown lists, and Markdown LSP settings. Relevant upstream UI/C++ source files were fetched for context.
- Before: 2,155/2,887 translated (68%), 10,635/15,562 words; 389 approved strings / 1,266 words.

## Translation and upload

- Added 50 Swedish translations, +260 words. After: 2,205/2,887 translated (70%), 10,895/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second intervals. Exact server readback passed 50/50. QA progress after upload: 1,804 passed / 401 failed, 0 in progress.
- Reviewed TM matches manually; no uncertain hit accepted automatically. Preserved `&` accelerator, `%1`/`%2`, `stderr`, `LSP`, `TCP`, list syntax examples, and source blank lines.

## Review and validation

- `msgfmt --check --check-format`: passed for delta and full updated PO.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full file 806 errors / 119 warnings (50 fewer errors than after batch 029; remaining issues are pre-existing untranslated/fuzzy catalog entries).
- Full structural audit: 2,224 translated forms, 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: delta 3 term checks, 0 mismatches. Full scan: 580 checks, 37 inherited contextual/inflection mismatches; none from this batch.
- Hunspell: four new unique candidates (`Harper-kommandot`, `LSP-servern.`, `kryssrutelista`, `stderr`) reviewed as product/technical terms or a valid compound.
- `svlang`: writing checks passed. The one low-severity naturalness alert is `Identifiera automatiskt`, retained as an appropriate settings label for auto-detection; source context confirms the action detects the configured binary. Combined-file long-sentence heuristic is caused by concatenating independent UI messages.
- Crowdin QA reviewed after upload: 50 duplicate-use notices, 21 spelling flags on product/protocol names and valid compounds, and one optional-suffix parentheses flag for “checkbox(es)”. All were false positives; no translation was left unchecked. The list marker QA alerts seen in the initial draft were fixed before upload.

## Files

- `new-batch-030-delta.po`: only the 50 changed strings.
- `existing-reviewed-with-corrections-new-batch-030.po`: complete reviewed catalog with entries replaced in place.
- Readback, component snapshots, release check, source context, TM audit, and validation outputs are archived alongside this report.

## Archive

- Review archive pushed directly to `yeager/translations` `main` as commit a9c8c8bda2a1c57e856bc4a21d821db01c7e8bb0; all 60 blobs matched on readback. No branch or PR.
