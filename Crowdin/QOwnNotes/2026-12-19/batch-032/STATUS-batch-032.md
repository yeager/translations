# QOwnNotes Swedish localization — batch 032

Date: 2026-12-19

## Scope and live preflight

- Latest upstream release checked before work: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete English TS snapshot downloaded earlier today.
- Refreshed Crowdin component list, Swedish progress, full source list, and workflow status immediately before the batch. `QOwnNotes_en.ts` (ID 1) was active with no workflow. Source file: 2,890 strings; selected 50 live untranslated strings across note bookmarks, Markdown table editing, and Nextcloud/ownCloud connection statuses.
- Reviewed the upstream dialogs and implementation. Status labels are lowercase values in a connection-test table; kept their Swedish forms lowercase to match the UI.
- Before: 2,255/2,887 translated (71%), 11,146/15,562 words; 389 approved strings / 1,266 words.

## Translation and upload

- Added 50 Swedish translations, +217 words. After: 2,305/2,887 translated (73%), 11,363/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second intervals. Exact server readback passed 50/50. QA progress after upload: 1,886 passed / 419 failed, 0 in progress.
- TM hits were reviewed manually; no uncertain match was accepted automatically. Preserved `%1`, `<strong>`, and `<br />` exactly.

## Review and validation

- `msgfmt --check --check-format`: passed for delta and full updated PO.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full file 750 errors / 119 warnings (50 fewer errors than after batch 031; remaining issues are pre-existing untranslated/fuzzy entries).
- Full structural audit: 2,277 translated forms, 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: delta 4 checks, 0 mismatches. Full scan: 583 checks and 37 inherited contextual/inflection mismatches; none from this batch.
- Hunspell: new candidates are Nextcloud/ownCloud and CalDAV product compounds; `br` is the preserved HTML tag name. These are valid technical names/markup, not spelling defects.
- `svlang`: all 50 individual forms passed naturalness review; no batch writing issue.
- Crowdin QA after upload: 50 duplicate-use notices, six spelling flags on product/technical compounds, and one parentheses flag for the source’s optional “column(s)” wording. These were reviewed and are false positives; the Swedish wording is natural for one or multiple selected columns.

## Files

- `new-batch-032-delta.po`: only the 50 changed strings.
- `existing-reviewed-with-corrections-new-batch-032.po`: full reviewed catalog, with entries replaced in place.
- Source context, exact readback, QA results, component snapshots, latest release check, TM audit, and validation outputs are archived alongside this report.

## Archive

- Review archive pushed directly to `yeager/translations` `main` as commit 6554b1556dc04ee1e059d676ce3539cbe67d9d5c; all 62 blobs matched on readback. No branch or PR.
