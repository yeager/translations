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

At the last API check: 1,907 of 4,461 strings translated, 1,257 approved. This is 35% translation progress by words and 23% approval progress. The count rose by 184 uniquely translated strings in this round; other accepted proposals offer alternatives for strings that already had translations.

There are still 2,738 strings with no Swedish translation and 466 translated but unapproved strings. Of the untranslated strings, 2,535 are in the mobile app file. This project is not complete. Vikunja's publishing guidance says a language is distributed with the frontend after at least 50% of strings are both translated and approved.

## Review artifacts

- `xlf-diff.json`: every local change against the downloaded export
- `swedish-tm-exact-matches.json`: exact TM matches used
- `terminology-check.tsv`: domain terminology decisions
- `l10n-lint-submission.json`: final proposal check
- `l10n-lint-reviewed-full.json`: full catalog lint report
- `hunspell-sv-raw.txt` and `svlang-skrivregler.json`: Swedish language checks
- `api-submission.json` and `api-corrections.json`: API submission and correction records
