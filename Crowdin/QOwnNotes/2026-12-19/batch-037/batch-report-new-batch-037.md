# QOwnNotes Crowdin Swedish — batch 037

Checked the component list, Swedish statistics, active source file, workflow state, source code context, terminology, TM candidates and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. `QOwnNotes_en.ts` remained active and unlocked.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2505 / 2887 | 2555 / 2887 | +50 |
| Crowdin translation progress | 84% | 86% | +2 pp |
| Translated words | 13079 / 15562 | 13400 / 15562 | +321 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2017 / 488 | 2064 / 491 | +47 / +3 |

Submitted **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact server readback verified all 50 translations. One string (`%1: fungerar`) was corrected after upload: the earlier unapproved translation was confirmed to be ours, removed, and replaced; exact API readback verified the corrected text. No approvals were created. There are **332 untranslated strings** left in this file.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors / 0 warnings; terminology check 0 errors / 0 warnings. Full file: 490 errors (432 untranslated entries and 58 empty plural forms) and 119 warnings (115 existing fuzzy entries plus punctuation warnings). Those are unfinished/historic entries outside this new-string delta; no batch delta issue.
- `hunspell-sv`: all candidates reviewed. Crowdin's three spelling flags were false positives for `Markdown-LSP`, `molnanslutning`, and `Serverappens`; details in the exception report.
- TBX: 8 term checks in delta, 0 mismatches. Full reviewed catalog: 648 checks, 40 inherited mismatches; no new mismatch in this batch.
- Custom structural checks: 50 forms, 0 placeholder, plural, markup, accelerator, line-break, or boundary-whitespace issues. Full reviewed catalog: 2,532 forms, 0 structural issues.
- `svlang` individual check: 50 forms, no anglicisms or writing-rule issues. Two length heuristics flagged long explanatory UI descriptions; both were reviewed in context and are intentionally complete, source-matched help text. The whole-file heuristic has inherited false positives on long help text and the established UI verb `tagga`; all 50 current strings passed individually.
- Crowdin post-upload QA: 53 flags (50 duplicate-suggestion notices and 3 spelling flags). Each was reviewed; all are false positives, with 0 unresolved. No colon-inflection warning occurred. Correct Swedish inflections attached to names/abbreviations with `:` are accepted under the standing QA policy; unrelated warnings remain subject to review.
- TM suggestions were checked contextually; none was accepted automatically.

## Remaining work / blockers

There are 332 live untranslated strings and existing fuzzy/QA-failed translations still to review. Crowdin currently reports 491 failed QA checks at file level, including inherited checks and this batch's repeated-phrase notices. **No blocker for batch 037.**

Archive: `yeager/translations` `main`, commit `e9d5105a3036045af3641ace32965ea5023e888a`; exact readback verified all 77 files. No branch or pull request was created.
