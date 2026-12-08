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


## Round 8: mobile app batch 6, 2026-12-08

Reviewed 120 previously untranslated strings covering account settings, security, date/time/language preferences, notifications, sessions and privacy. Before submission, all 120 IDs were confirmed untranslated through the regular Crowdin API v2. Submitted all 120 as suggestions and read back each exact translation from Crowdin (120/120). No suggestions were approved. Crowdin QA prevalidation returned one spelling signal for the product name `Todoist`, which was retained as a proper name; all other 119 suggestions passed QA. `l10n-lint` on 118 unique source strings reports 0 errors and 0 warnings; the two duplicate source pairs are distinct Crowdin IDs. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO review extract successfully. Hunspell flags were reviewed as placeholders, date-format tokens, proper names or technical terms. The batch was checked against the reviewed Swedish TM (12 exact-source hits; context-specific forms reviewed) and the Swedish FOSS term bank. See `mobile-batch6-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch6-2026-12-08.json`, `mobile-batch6-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.



## Round 9: mobile app batch 7, 2026-12-08

Reviewed 120 previously untranslated strings covering saved filters, device search, description editing, rich-text formatting, sync conflicts, accessibility text and avatar controls. All 120 string IDs were confirmed untranslated immediately before upload. Crowdin QA prevalidation returned no issues; suggestions were submitted without approval and read back exactly (120/120). A fresh live translation export shows all 120 in this batch have passed QA. `l10n-lint` on 116 unique source strings reports 0 errors and 0 warnings; duplicate source phrases are stored as distinct IDs in the Crowdin payload. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell flags were reviewed as variable names, ICU categories, or technical terms. The batch was checked against the reviewed Swedish TM (14 exact-source matches; 12 exact target matches) and the Swedish FOSS term bank. Current mobile coverage is 1494/2535 suggestions; 1041 remain untranslated. See `mobile-batch7-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch7-2026-12-08.json`, `mobile-batch7-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.



## Round 10: mobile app batch 8, 2026-12-08

Reviewed 120 previously untranslated strings covering avatar selection, account deletion, sessions, API tokens and CalDAV. All 120 IDs were confirmed untranslated before submission. The first submissions produced 11 Crowdin spellcheck signals, mainly for proper names and technical compounds. I rewrote those 11, removed only my own unapproved suggestions, revalidated the corrected text, and resubmitted. Crowdin prevalidation then returned 0 issues for the corrections; the live API readback confirms all 120 exact texts and all 120 passed QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings across all 120 entries. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were inspected as variables, product/protocol names and technical terms. The batch was checked against the reviewed Swedish TM (7 exact source matches; 6 exact target matches) and the Swedish FOSS terminology bank. Current mobile coverage is 1,614/2,535 strings with suggestions; 921 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 1,605 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch8-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch8-2026-12-08.json`, `mobile-batch8-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 11: mobile app batch 9, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering CalDAV token deletion, data export, the overview, task status, comments, reactions and sharing. All 120 IDs were confirmed untranslated immediately before upload. Crowdin's first QA run flagged six items (technical terms and comma punctuation); those were rewritten and prevalidated with 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on the 119 unique source messages; the source `Link copied` occurs twice under separate Crowdin IDs and is represented once in the gettext extract. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders, ICU names and the CalDAV protocol name. The batch was checked against the reviewed Swedish TM (9 exact source matches; 7 exact target matches) and the Swedish FOSS terminology bank. Current mobile coverage is 1,734/2,535 strings with suggestions; 801 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 1,725 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch9-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch9-2026-12-08.json`, `mobile-batch9-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 12: mobile app batch 10, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering project link sharing, labels and teams. All 120 IDs were confirmed untranslated immediately before upload. Crowdin QA initially flagged the hexadecimal color example; I adjusted the helper text to keep the format guidance while avoiding the false positive. Prevalidation then returned 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on the 111 unique source messages; duplicate source phrases occur under distinct Crowdin IDs and are represented once in the gettext extract. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders, ICU names and the example value. The batch was checked against the reviewed Swedish TM and the Swedish FOSS terminology bank. Current mobile coverage is 1,854/2,535 strings with suggestions; 681 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 1,845 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch10-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch10-2026-12-08.json`, `mobile-batch10-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 13: mobile app batch 11, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering team management, trash recovery and deletion, sharing permissions, timeline controls and table columns. All 120 IDs were confirmed untranslated immediately before upload. Crowdin QA initially flagged the compound `tabellvyer`; it was rewritten as `vyer i tabellformat`, after which prevalidation returned 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on the 119 unique source messages; duplicate source phrases occur under separate Crowdin IDs and are represented once in the gettext extract. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders, ICU categories, established compounds and terminology. The batch was checked against the reviewed Swedish TM and the Swedish FOSS terminology bank. Current mobile coverage is 1,974/2,535 strings with suggestions; 561 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 1,965 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch11-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch11-2026-12-08.json`, `mobile-batch11-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 14: mobile app batch 12, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering project views, sign-in invitations, shared-link guest access and home-screen widgets. All 120 IDs were confirmed untranslated immediately before upload. Crowdin QA initially flagged a colon and comma as spellcheck signals; the text was adjusted and prevalidation then returned 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on all 120 entries. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders, ICU names and URL fragments. The batch was checked against the reviewed Swedish TM and the Swedish FOSS terminology bank. Current mobile coverage is 2,094/2,535 strings with suggestions; 441 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 2,085 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch12-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch12-2026-12-08.json`, `mobile-batch12-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 15: mobile app batch 13, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering widget setup, privacy, the app lock, crash reporting and server/client certificate settings. All 120 IDs were confirmed untranslated immediately before upload. Crowdin's first QA run flagged app-lock compounds, proxy terminology and certificate file extensions; I rephrased these and prevalidation then returned 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on the 117 unique source messages; duplicate source phrases occur under separate Crowdin IDs and are represented once in the gettext extract. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders, ICU names and the product name Sentry. The batch was checked against the reviewed Swedish TM and the Swedish FOSS terminology bank. Current mobile coverage is 2,214/2,535 strings with suggestions; 321 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 2,205 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch13-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch13-2026-12-08.json`, `mobile-batch13-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 16: mobile app batch 14, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering unencrypted connections, certificate trust and review, client certificates, access fields, sign-in warnings and app information. All 120 IDs were confirmed untranslated immediately before upload. Crowdin QA initially flagged technical compound spellings and acronym capitalization; I reworded those strings and prevalidation then returned 0 issues. A fresh API readback confirms all 120 exact texts and all 120 pass QA. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on all 120 entries. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as standard technical identifiers and placeholders. The batch was checked against the reviewed Swedish TM and the Swedish FOSS terminology bank. Current mobile coverage is 2,334/2,535 strings with suggestions; 201 remain untranslated and none are approved in this component. Crowdin's component-wide QA currently shows 2,325 passed and 9 failed; all 120 entries in this round are passed. See `mobile-batch14-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch14-2026-12-08.json`, `mobile-batch14-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 17: mobile app batch 15, 2026-12-08

Reviewed and submitted 120 previously untranslated strings covering legal and app information, task details, error recovery, accessibility, support details, selection and bulk task actions. All 120 string IDs were confirmed untranslated before submission; all 120 suggestions were read back exactly and now pass Crowdin QA. Early validator signals for the MIT license name and the server-address example were avoided by rephrasing without losing the source meaning or formatting tags. No suggestions were approved.

`l10n-lint` reports 0 errors and 0 warnings on the 119 unique source messages. `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as ICU placeholders, product/technical terms and English placeholder names. The batch was checked against the reviewed Swedish TM (6 exact-source matches; 5 exact-target matches) and 29 exact-source terminology-bank entries; all differences were reviewed as appropriate contextual forms. At this point mobile coverage was 2,454/2,535 strings with suggestions. See `mobile-batch15-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch15-2026-12-08.json`, `mobile-batch15-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.


## Round 18: mobile app batch 16, 2026-12-08

Reviewed and submitted the final 78 untranslated strings covering background sync, privacy, task checklists, date labels, notifications, avatars, team access, recurring tasks, comments and the trash. All 78 IDs were read back exactly and remain unapproved suggestions. Four QA signals were removed by revising the demo wording, translating the Quick Add feature description, retaining the count placeholder in both trash plural branches, and adjusting punctuation/format examples. One Crowdin spelling signal remains on the literal `at` in the hint explaining the English Quick Add syntax; translating that token would make the instructions unusable. The exact feature syntax and placeholders are preserved.

`l10n-lint` reports 0 errors and 0 warnings on 78 entries (one informational boundary-character notice for the literal `https://` remains). `svlang skrivregler` and `svlang svengelska` report no findings. GNU gettext compiled the PO extract successfully. Hunspell candidates were reviewed as placeholders and literal syntax examples. The batch was checked against the reviewed Swedish TM (3 exact-source matches; 2 exact-target matches) and 19 exact-source terminology-bank entries; contextual variants were reviewed and no terminology issues remain.

Fresh Crowdin API state at 2026-12-08 03:04 UTC: 2,532/2,535 mobile strings have suggestions (99%); the three untranslated entries are the Vikunja product name, an example server address and a date-format string consisting only of placeholders. None of the 2,532 suggestions are approved. Component QA reports 2,522 passed and 10 failed; 77 of the 78 suggestions in this batch pass, with the remaining failure limited to the required literal `at` syntax example. See `mobile-batch16-live-verification-2026-12-08.json`, `crowdin-qa-mobile-batch16-2026-12-08.json`, `mobile-batch16-reviewed-2026-12-08.tmx`, and the QA/lint/TM/terminology artifacts.
