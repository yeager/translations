# QOwnNotes Swedish localization — batch 034

Date: 2026-12-19

## Scope and preflight

- Checked upstream release before work: QOwnNotes v26.12.10, published 2026-12-17. Reused the complete English TS file downloaded once earlier today.
- Refreshed the Crowdin component list, Swedish progress, live source strings, workflow state, and candidate translations. QOwnNotes_en.ts (file 1) was active with no workflow. Source file: 2,890 strings; selected 50 live untranslated strings.
- Before: 2,355/2,887 translated (76%), 11,916/15,562 words; 389 approved strings / 1,266 words.
- Read QOwnNotes UI source and the pinned qtkeychain submodule source (ec71376ea09149da54cf42884d29abc6e2f30723). Reviewed all 50 source contexts, including Android Keystore, KWallet, Unix keyrings, and Windows credentials.
- TM review: 37 unique source strings checked; one exact candidate for “Unknown error” was inspected. No TM entry was accepted automatically.

## Translation and upload

- Added 50 Swedish translations / 53 forms, +368 words. After: 2,405/2,887 translated (78%), 12,284/15,562 words. Approved counts remained 389 strings / 1,266 words.
- Submitted through Crowdin API at two-second spacing. Exact server readback passed 53/53 forms.
- QA progress after upload: 1,947 passed / 458 failed, 0 in progress.
- Pre-upload QA reported 17 flags; post-upload recheck reported 70: 53 duplicate-use notices, 12 spelling flags, four optional-(s) parenthesis flags, and one capitalization flag. Every flag was reviewed. Repeated QtKeychain messages retain identical Swedish across platform backends; Nextcloud/ownCloud and KWallet spellcheck flags are valid names/compounds; the parenthesis check reflects source optional “note(s)” notation, translated with Swedish singular/plural forms. No unresolved language issue.
- User preference recorded: ignore warnings caused solely by correct Swedish colon inflection (e.g. URL:en, API:ns). No such warning occurred in this batch. This does not suppress unrelated translation or format checks.

## Review and validation

- msgfmt --check --check-format: passed for delta and updated full PO.
- l10n-lint without --gtk: delta 0 errors / 0 warnings, with three informational consistency notices because the correct Swedish singular/plural forms differ. Full catalog: 644 errors / 119 warnings (legacy untranslated/fuzzy entries).
- Custom structure comparison: 53 delta forms and 2,380 full translated forms; zero placeholder, plural, markup, accelerator, newline, or boundary-whitespace issues.
- TBX: 15 delta term checks, 0 mismatches. Full catalog: 612 checks; 39 inherited literal/context/inflection mismatches, none from this batch.
- Hunspell: the only new full-catalog candidate was KWallet-post, a valid compound containing the product name. Nextcloud/ownCloud product compounds were also reviewed.
- svlang: all 53 individual forms passed naturalness review; no writing-rule issue. The joined-catalog heuristic notices are not individual-string defects.
- Full context and source revision are recorded in source-context-source-manifest-new-batch-034.json.

## Files

- new-batch-034-delta.po contains only the 50 changed strings.
- existing-reviewed-with-corrections-new-batch-034.po has the new entries merged in place.
- Exact readback, Crowdin QA, release and component snapshots, source context, TM audit, and validation outputs are archived alongside this report.

## Archive

- Review archive pushed directly to yeager/translations main as commit 032e07a09ab3fd28ee33ca164da2524d4d7781ac; all 69 file blobs matched on exact readback.
- Final six-file status/report sync and readback verified in commit 1e7deebe6ac9f94fe6f532edcaa1b78cde58bd31; all 6 changed blobs matched. No branch or PR.
