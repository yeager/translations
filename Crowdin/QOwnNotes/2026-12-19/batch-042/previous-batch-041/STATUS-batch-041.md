# QOwnNotes Crowdin Swedish — batch 041

Before translating, refreshed the component list, Swedish statistics, active source file, workflow state, and source strings from Crowdin API. `QOwnNotes_en.ts` (file 1) was active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today. Downloaded release-matched code context for 11 source files and checked TM suggestions and the TBX. Exact TM matches (`Edit card`, `Header`, `Reload`, `Title:`) were each reviewed in context; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2705 / 2887 | 2755 / 2887 | +50 |
| Crowdin translation progress | 93% | 95% | +2 pp |
| Translated words | 14534 / 15562 | 14816 / 15562 | +282 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2188 / 517 | 2228 / 527 | +40 / +10 |

Uploaded **50 new strings (55 Swedish forms)** using Crowdin API at two-second intervals. Exact API readback verified all 55 forms. No approvals were created. **132 untranslated strings remain**; fuzzy translations still need row review.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes reflect correct plural variants and moved placeholders at sentence boundaries. Full PO: 266 errors (232 missing translations and 34 empty plural forms), plus 119 inherited warnings (fuzzy and punctuation).
- `hunspell-sv`: all delta flags were checked; `QOwnNotes`, `Nextcloud`, and `Deck` are product names. Full reviewed PO: 2744 forms and 560 candidate occurrences; there were no newly observed unique spellcheck candidates. See the spelling exception report.
- TBX: 16 delta checks, 0 mismatches. Full reviewed PO: 716 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 55 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2744 forms, 0 structural issues.
- `svlang` individual check: 55 forms, 0 writing/naturalness failures. Whole-catalog heuristic warnings are inherited; no delta string was flagged.
- Crowdin pre-upload QA: 15 flags (10 plural-parenthesis notices and 5 spellcheck notices). Post-upload QA: 70 notices (55 duplicate phrase, 10 plural-parenthesis, 5 spellcheck). Every notice was individually reviewed. The parentheses flags come from English `(s)` plural shorthand and the targets use correct Swedish singular/plural forms; spelling suggestions were product names or correct compounds; repeated wording is valid in context. **0 unresolved flags.** No colon-inflection warning occurred.
- User direction applied: ignore only warnings caused solely by correct inflection after `:`; none occurred in this batch. Other QA flags were reviewed rather than dismissed. The numbered bookmark `slot` is rendered as “plats”.

## Remaining work / blockers

There are **132 untranslated strings** plus existing fuzzy translations for row review. Crowdin reports 527 failed QA checks at file level; 70 notices from this batch were individually reviewed. **No blocker for batch 041.**


Archive: `yeager/translations` `main`, commit `86187644350ca0ff8bd7d268423c111c3f954692`; all 318 file blobs verified exact. No branch or pull request was created.
