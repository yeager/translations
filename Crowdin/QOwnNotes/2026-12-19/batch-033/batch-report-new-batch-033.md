# QOwnNotes Swedish localization — batch 033

Date: 2026-12-19

## Scope and live preflight

- Latest upstream release checked before work: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete English TS snapshot downloaded earlier today.
- Refreshed Crowdin component list, Swedish progress, full source list, and workflow status immediately before the batch. `QOwnNotes_en.ts` (ID 1) was active with no workflow. Source file: 2,890 strings; selected 50 live untranslated strings for CalDAV messages and Nextcloud/ownCloud cloud settings.
- Before: 2,305/2,887 translated (73%), 11,363/15,562 words; 389 approved strings / 1,266 words.

## Translation and upload

- Added 50 Swedish translations, +553 words. After: 2,355/2,887 translated (76%), 11,916/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second intervals. Exact server readback passed 50/50. QA progress after upload: 1,906 passed / 449 failed, 0 in progress.
- Manually reviewed TM candidates. Preserved all HTML, placeholders, line breaks, URL, and product/protocol names. Kept the example host `https://cloud.yourserver.com` unchanged because the URL-preservation tool flagged any replacement.

## Review and validation

- `msgfmt --check --check-format`: passed for delta and full updated PO.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full file 700 errors / 119 warnings (50 fewer errors than after batch 032; remaining issues are pre-existing untranslated/fuzzy entries).
- Full structural audit: 2,327 translated forms, 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: 14 checks; 12 passed and two false positives from tokenizing “server App Password page” as `server app` → `serverapp`. The context means the app-password page on a server; Swedish `applösenord` is correct. The full catalog scan had 597 checks and 39 mismatches: 37 inherited contextual/inflection cases plus these two.
- Hunspell candidates were reviewed as Nextcloud/ownCloud/CalDAV product terms, valid compounds, or technical values (`v2`).
- `svlang`: all 50 individual forms passed naturalness review and the batch has no writing-rule issue. The full-catalog check flags joined legacy strings; these do not occur in the batch.
- Crowdin QA after upload: 50 duplicate-use notices and 30 spelling flags on product names, markup, identifiers, and valid compounds. All were reviewed; no unresolved language issue.
- QA handling preference recorded for subsequent batches: accept warnings caused solely by correct Swedish colon inflection (for example `URL:en` or `API:ns`); leave genuine translation or formatting defects subject to normal review.

## Files

- `new-batch-033-delta.po`: only the 50 changed strings.
- `existing-reviewed-with-corrections-new-batch-033.po`: full reviewed catalog, with entries replaced in place.
- Source context, exact readback, QA results, component snapshots, latest release check, TM audit, and validation outputs are archived alongside this report.

## Archive

- Review archive pushed directly to `yeager/translations` `main` as commit f98b6765fd53d4ba5578ca2a867564f32fb1a9d7; all 64 file blobs matched on exact readback.
- Archive readback and six-file status/report finalization verified in commit f2525226b0d72fca45e4b714d19883d16b001d39; all 6 changed blobs matched. No branch or PR.
