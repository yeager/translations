# QOwnNotes Swedish localization — batch 029

Date: 2026-12-19

## Scope and live preflight

- Checked the latest upstream release before work: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete English TS snapshot downloaded earlier today; did not download the full source again.
- Refreshed the Crowdin component list, Swedish progress, full source string list, and workflow status immediately before this batch. `QOwnNotes_en.ts` (file ID 1) was active with no workflow. Source file contained 2,890 strings; selected 50 live untranslated strings (52 plural forms) in Harper settings and connection messages.
- Before: 2,105/2,887 translated (67%), 10,494/15,562 words; 389 approved strings / 1,266 words.

## Translation and upload

- Added 50 Swedish translations (52 singular/plural forms), +141 words. After: 2,155/2,887 translated (68%), 10,635/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second intervals. Server readback exactly matched all 52 forms. Post-upload QA progress: 1,776 passed / 379 failed, 0 in progress.
- Reviewed TM matches manually; no unreviewed TM match was accepted. Swedish desktop UI usage guided the Harper setting labels. Kept technical names and values (`Harper`, `harper-ls`, `TCP`, `PATH`, `%1`, `%n`) intact.

## Review and validation

- `msgfmt --check --check-format`: passed for delta and full updated PO.
- `l10n-lint` without `--gtk`: delta 0 errors / 0 warnings; full file 856 errors / 119 warnings (four fewer errors than after batch 028). Existing fuzzy/legacy issues remain outside this batch.
- Full structural audit: 2,174 translated forms, 0 placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: no batch matches requiring terminology correction. Full strict scan findings are inherited contextual/inflection cases documented in prior batches.
- Hunspell: flagged Harper/proper-name compounds and `ordningstalsändelse`; these are intentional technical/product terminology. No unresolved spelling defect.
- `svlang`: writing checks passed. Per-form naturalness had one low-severity “identifiera” warning for `Identifiera automatiskt`; reviewed as a valid conventional Swedish settings label. The combined-file long-sentence heuristic is an artifact of concatenating independent short UI strings.
- Crowdin QA was reviewed after upload: 12 spellcheck flags on the Harper name/technical compounds, 51 duplicate-translation notices for reused UI wording, and four parentheses flags on the English optional “(s)” plural notation. The Swedish one/other forms express the plural grammatically; punctuation warnings are false positives. No translation was left unchecked.

## Files

- `new-batch-029-delta.po`: only the 50 changed strings.
- `existing-reviewed-with-corrections-new-batch-029.po`: complete reviewed catalog with entries replaced in place.
- `readback-new-batch-029.json`, component snapshots, QA, release check, source context, TM audit, and tool outputs are retained with this report.

## Archive

- Review archive pushed directly to `yeager/translations` `main` as commit 5769636c75787e18f04d07abf71dcd43f3fc5c96. All 53 blobs matched the local files on readback. No branch or PR.
