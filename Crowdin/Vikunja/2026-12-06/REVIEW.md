# Vikunja Swedish localization review

Date: 2026-12-06  
Crowdin project: Vikunja (`462614`)  
Target language: Swedish (`sv-SE`)  
Submission method: regular Crowdin API v2 using the user's Crowdin API token. No Crowdin Enterprise token was used.

## Files and scope

Downloaded the complete XLIFF exports for all four project files before editing:

- Frontend (`4-frontend.sv.xlf`): 1,625 strings
- API (`16-api.sv.xlf`): 113 strings
- App login/root (`22-app-root.sv.xlf`): 188 strings
- App (`29-app-nested.sv.xlf`): 2,535 strings

The original exports are preserved beside the reviewed XLIFF files. A separate submission XLIFF includes only this round's unique proposals and has all target states set to `translated`.

## Review and submission

Reviewed 364 local changes against the source, prior Swedish text, product context, the Swedish translation memory, the Swedish FOSS terminology bank, `l10n-lint`, `hunspell-sv`, and `svlang skrivregler`.

Crowdin already contained 80 exact proposed translations before upload: 79 were by `NickWick`, and one was the user's own contribution from 2026-12-04 (`stringId 10253`). Those were excluded. Three more were rejected by Crowdin as duplicate suggestions (`5465`, `5467`, `5297`) and were also excluded.

A single-string API test succeeded for `9456`. The next batch added 280 suggestions. Twelve of my first suggestions received spelling-check warnings; I removed those suggestions and replaced them with corrected text. All 12 replacements now pass Crowdin's QA checks. The final submission files contain 280 proposals; the already-submitted test string `9456` is not repeated there.

All proposals remain unapproved. No existing translation was approved on the user's behalf.

## Validation

- `l10n-lint` on the 280 final submission strings: 0 errors, 0 warnings, 4 informational notes (placeholder reordering, one longer UI label, one acceptable term choice).
- Placeholder comparison: 0 mismatches.
- `svlang skrivregler`: 0 findings.
- Hunspell-SV 2026.12.5: remaining candidates are placeholder names, technical names, or compounds such as `CalDAV` and `Kanban`; these were checked in context.
- Full-catalog `l10n-lint`: 4,461 entries, 0 errors, 761 warnings. Most warnings are source-identical untranslated strings; the remaining warnings include existing translation consistency and punctuation findings outside this submission. See `l10n-lint-reviewed-full.json`.
- Crowdin reports 48 unresolved QA issue records overall. None of the current translations by `yeagersthlm` have a QA issue after the 12 corrections.

## Current coverage and remaining work

Current API status after the sixth round: 2,481 of 4,461 unique strings have Swedish suggestions, 1,257 are approved, and 1,980 remain untranslated. All untranslated strings are in the mobile app file. A further 1,224 strings have suggestions but are not approved. Word totals from the API: 13,866/27,173 translated and 6,507 approved. This project is not complete.

## Review artifacts

- `xlf-diff.json`: every local change against the downloaded export
- `swedish-tm-exact-matches.json`: exact TM matches used
- `terminology-check.tsv`: domain terminology decisions
- `l10n-lint-submission.json`: final proposal check
- `l10n-lint-reviewed-full.json`: full catalog lint report
- `hunspell-sv-raw.txt` and `svlang-skrivregler.json`: Swedish language checks
- `api-submission.json` and `api-corrections.json`: API submission and correction records


## Second round: web frontend, 2026-12-07

Downloaded a fresh complete XLIFF export for all four project files before editing. The export showed 171 frontend strings without Swedish text. Reviewed and translated all 171 locally, preserving every placeholder and plural alternative. `l10n-lint` reported 0 errors and 0 warnings on the proposal file; `svlang skrivregler` found no writing-rule errors. All three `svlang svengelska` matches were inside literal `{task}`/`{tasks}` placeholders. The Swedish Crowdin TM was searched: 34 exact source matches were found; 31 chosen texts match a TM candidate, while three context-specific choices were retained after review. Project terminology was checked against the Swedish FOSS term bank.

Submitted 171 suggestions via the regular Crowdin API v2, including one single-string endpoint check. A new complete project export confirms all 171 texts match exactly. No translations were approved. The current API progress reports 2,078/4,461 unique strings with suggestions, 1,257 approved, and 2,383 untranslated, all in the mobile app file. Full-catalog lint now reports 0 errors and 666 warnings; most are the existing source-identical English mobile strings and earlier findings outside this round. See `frontend-review-notes-2026-12-07.md` for quality decisions and detailed artifact names.


## Third round: mobile app batch 1, 2026-12-07

Reviewed 103 previously untranslated mobile strings locally. Crowdin's first QA run flagged nine of my suggestions (10 issue records); the issues were limited to a source example domain, parentheses, spellcheck terms, and punctuation around Swedish API inflection. I removed only my own nine flagged suggestions by their translation IDs, rewrote the affected strings, validated the corrected texts with Crowdin's QA API before upload, and re-submitted. A fresh API check shows all 255 translated strings in the mobile component pass QA (0 failed); none of the 103 batch strings has a remaining issue. No approval was added.

`l10n-lint` reports 0 errors and 0 warnings on all 103 proposals. `svlang skrivregler` and `svlang svengelska` report no findings. A fresh full export confirms all 103 texts exactly; there are now 2,280 untranslated strings, all in the mobile file. The unchanged product name and sample host in two strings were intentionally not sent as translations. Full-catalog lint: 4,461 entries, 0 errors, 638 warnings, mainly existing source-identical mobile strings and items outside this batch. Detailed decisions are in `mobile-batch1-review-notes-2026-12-07.md`.


## Rounds 4–6: mobile app batches 2–4, 2026-12-07

Reviewed and submitted three more batches of 100 strings each. The batches cover project moves, task dates and recurrence, reminders, account and session states, saved filters, favorites, themes, background sync, deletion and server-sync errors. Each batch passed `l10n-lint` with 0 errors and 0 warnings, `svlang skrivregler` with no findings, and Crowdin QA prevalidation with no issues. After each upload, a fresh full project export verified 100/100 exact strings; current QA issue list shows no issues for these 300 proposals. No approval was added. The mobile app now has 555 translated strings, all 555 with passed Crowdin QA; 1,980 remain untranslated. Full-catalog lint: 4,461 entries, 0 errors, 563 warnings. See `mobile-batch2-4-review-notes-2026-12-07.md`.

## Round 7: mobile app batch 5, 2026-12-07

Reviewed the next 100 mobile strings locally against a new full Crowdin export. The batch covers synchronization failures, offline task creation and editing, deletion confirmation, task dates, project selection, quick-add parsing, labels, assignees and reminders. Current source text was unchanged. One entry containing only `{date} · {relative}` was left as a formatting string; the other 99 proposals were sent through the regular Crowdin API as suggestions. The Swedish color name `Orange` is identical to English and was still submitted as a valid translation. No suggestions were approved.

The full export after upload confirms all 99 submitted texts exactly. The API progress increased from 555 to 654 translated mobile phrases (2,580/4,461 project-wide); 1,881 phrases remain untranslated, all in the mobile component. Crowdin's current QA issue list contains no records for this batch. The full catalog lint reports 0 errors and 547 warnings; the batch itself has 0 errors and 0 warnings. `svlang skrivregler` and `svlang svengelska` report no findings. Hunspell candidates were reviewed as variable names, ICU categories, technical labels or words retained in product terminology. See `mobile-batch5-live-verification-2026-12-07.json`, `api-mobile-submission-batch5-2026-12-07.json` and the corresponding QA/lint files.

## Round 8: mobile app batch 6, 2026-12-07

Reviewed 100 further untranslated strings from a newly downloaded full project export. This batch covers Quick Add help, task and label editing, assignee search, reminder controls, inbox notifications, and Android notification setup. The Crowdin glossary and the Swedish FOSS term bank support `uppgift`, `projekt`, `etikett`, `förfallodatum`, `påminnelse`, `prioritet`, `identifierare`, `kommentar` and `avisering`; `team` is retained in Vikunja's own product wording. The local Swedish Crowdin TM had no exact source matches in this batch.

All 100 suggestions were submitted through the regular Crowdin API and verified exactly in a fresh full export. One spelling warning on `upprepningsord` was corrected: my original suggestion was deleted by its translation ID and replaced with `Datum och upprepningar anges alltid med engelska ord, precis som i webbversionen.` One QA warning remains for the literal `at` in the Quick Add help. The app requires this English command; it is not a Swedish spelling error. No translations were approved.

The batch passes `l10n-lint` with 0 errors and 0 warnings. `svlang skrivregler` reports no findings. Its eight `task` anglicism matches are all variable placeholders (`{task}`); the English `at` command is intentionally shown. Hunspell found no unknown words after placeholders were excluded. The complete catalog lint reports 0 errors and 532 warnings. Current API coverage is 2,680/4,461 translated phrases, 1,257 approved, with 1,781 untranslated, all in the mobile component. See the batch 6 submission, QA correction, live verification, language-tool, TM, and terminology artifacts.

## Round 9: mobile app batch 7, 2026-12-07

Reviewed and submitted 100 further strings from a fresh full project export. This batch covers notification settings and channels, task activity alerts, session-expiration notices, reminder actions, subtasks, task relations, duplication, and following projects/tasks. Translation memory had no exact source matches. Product terms such as `uppgift`, `projekt`, `etikett`, `förfallodatum`, `påminnelse`, `avisering` and `deluppgift` were checked against the Swedish FOSS term bank; Vikunja's product term `team` is retained.

All 100 proposals are present exactly in the fresh full export. Crowdin QA reports no issue for the batch; no suggestions were approved. `l10n-lint`, `svlang skrivregler`, and `svlang svengelska` report no errors, warnings, or findings. Hunspell only flagged the ICU plural categories `count`, `one`, and `other`, which are syntax rather than user-facing words. The full catalog lint currently reports 0 errors. Updated project progress and the complete export are saved in this archive.

## Round 10: mobile app batch 8, 2026-12-07

Reviewed and submitted 100 further untranslated strings from a full Crowdin export. This batch covers following projects, upcoming-task date ranges, saved-filter states, task sorting, and board/list views. Local translation-memory search found no exact source matches; the relevant Swedish FOSS terminology was checked for tasks, projects, dates, filters, sorting, subtasks, assignees and view names. Swedish alphabetical sort labels use A–Ö/Ö–A; established product view names Gantt and Kanban remain unchanged.

The full export after upload confirms all 100 suggestions exactly. Crowdin QA found no issues and no translations were approved. `l10n-lint` reports 0 errors and 0 warnings; `svlang skrivregler` and `svlang svengelska` report no findings. Hunspell's remaining candidates are ICU plural categories and the product view names Gantt/Kanban. Current project progress and the full export are preserved with this batch.

## Round 11: mobile app batch 9, 2026-12-07

Reviewed and submitted 100 further strings from a fresh full project export. This batch covers board-column configuration, link warnings, rich-text images, connection-required task details, and file attachments. Location metadata warnings were translated to make clear that image/video location information may remain visible to everyone who can view the task. The Swedish Crowdin TM had no exact source matches; relevant terms were checked against the FOSS term bank.

The full export after upload confirms all 100 proposals exactly. Crowdin QA found no issues and no translations were approved. The batch passes `l10n-lint` with 0 errors and 0 warnings; `svlang skrivregler` and `svlang svengelska` report no findings. Hunspell's candidates are ICU plural categories only. Updated progress and the full export are preserved with this batch.

## Round 12: mobile app batch 10, 2026-12-07

Reviewed and submitted 100 further strings from a full local export. This batch covers attachment downloads, safe handling of web/XML/SVG files, Android sharing, sync errors, comments and reactions, deep links, and project creation/editing. Crowdin's spelling checker flagged `SVG-format` and `PROJ-12`; both are intentional technical tokens in a file-safety warning and the source's project-identifier example. Earlier flagged compounds were replaced with plain Swedish; no translation was approved.

The full export confirms all 100 proposals exactly. The batch passes `l10n-lint` with 0 errors and 0 warnings; `svlang skrivregler` and `svlang svengelska` report no findings. The two Crowdin QA entries and Hunspell candidates are documented in the batch artifacts. Updated project progress and the full export are preserved.
