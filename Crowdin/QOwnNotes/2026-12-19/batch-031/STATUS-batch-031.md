# QOwnNotes Swedish localization — batch 031

Date: 2026-12-19

## Scope and live preflight

- Latest upstream release checked before work: QOwnNotes v26.12.10, published 2026-12-17. Reused today's complete English TS snapshot.
- Refreshed component list, Swedish progress, full source string list, and workflow status immediately before the batch. `QOwnNotes_en.ts` (ID 1) was active with no workflow. Source file: 2,890 strings; selected 50 live untranslated strings (53 plural forms) for Markdown LSP, note bookmarks, and Nextcloud Deck.
- Upstream dialog and implementation source was reviewed. The bookmark `slot` is a numbered storage location (1–9), so Swedish uses `plats`; it is not the unrelated UI term “automation/automater.”
- Before: 2,205/2,887 translated (70%), 10,895/15,562 words; 389 approved strings / 1,266 words.

## Translation and upload

- Added 50 Swedish translations, +251 words. After: 2,255/2,887 translated (71%), 11,146/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second intervals. Exact server readback passed 53/53 forms. QA progress after upload: 1,843 passed / 412 failed, 0 in progress.
- TM hits were reviewed individually; no uncertain hit was accepted automatically. Preserved `&` accelerator, `%1`/`%2`/`%n`, `PATH`, list-form plural categories, leading spaces and pipe separators in status fragments.

## Review and validation

- `msgfmt --check --check-format`: passed for delta and full updated PO.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full file 800 errors / 119 warnings (50 fewer errors than after batch 030; remaining are older untranslated/fuzzy entries).
- Full structural audit: 2,227 translated forms, 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: delta 4 checks, 0 mismatches. Full scan: 581 checks and 37 inherited contextual/inflection mismatches; none from this batch.
- Hunspell: new candidates include `LSP-server`, `LSP-regel(s)`, `Deck-kort(et)`, `marksman`, and `rumdl`; reviewed as protocol/product names or valid compounds.
- `svlang`: all 53 individual forms passed naturalness review; writing check showed no issue in the batch.
- Crowdin QA reviewed after upload: 53 duplicate-use notices, 11 spelling flags on names/technical terms, and seven optional “(s)” parentheses flags. The Swedish plural forms express singular/plural normally; these warnings are false positives. No translation was left unchecked.

## Files

- `new-batch-031-delta.po`: only the 50 changed strings.
- `existing-reviewed-with-corrections-new-batch-031.po`: complete reviewed catalog with entries replaced in place.
- Source context, exact readback, QA results, component snapshots, release check, TM audit, and validation outputs are archived alongside this report.

## Archive

- Review archive pushed directly to `yeager/translations` `main` as commit d53b681b93227422cca4321149199717be12a255; all 60 blobs matched on readback. No branch or PR.
