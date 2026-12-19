# QOwnNotes Crowdin Swedish — batch 040

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state, and source strings. `QOwnNotes_en.ts` (file 1) was active and unlocked. Checked the latest upstream release: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. Downloaded current-release context for 15 relevant source files and audited TM/TBX. The single exact TM result (`The file is empty` → `Filen är tom`) was checked in context; no TM result was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2655 / 2887 | 2705 / 2887 | +50 |
| Crowdin translation progress | 91% | 93% | +2 pp |
| Translated words | 14236 / 15562 | 14534 / 15562 | +298 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2146 / 509 | 2188 / 517 | +42 / +8 |

Uploaded **50 new strings (56 Swedish forms)** using the Crowdin API with two-second spacing. Exact API readback verified all 56 forms. Approval counts did not change. **182 strings remain untranslated** in the active file; fuzzy entries also remain for a later line review.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings; terminology check 0 errors / 0 warnings. The informational flags concern Swedish plural variants, correct accelerator positions, and placeholders moved naturally in the sentence. Full PO: 326 errors (282 missing translations and 44 empty plural forms) and 119 existing warnings, mostly fuzzy rows/punctuation. These remain outside the reviewed delta.
- `hunspell-sv`: both delta candidates were checked; `QOwnNotes` is a product name and `Joplin-filer` is a correct Swedish compound. Full reviewed PO: 2689 forms, 557 flagged occurrences / 229 unique tokens; the only new candidate is `Joplin-filer`.
- TBX: 16 delta checks, 0 mismatches. Full reviewed PO: 700 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 56 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2689 forms, 0 structural issues.
- `svlang` per-form check: 56 forms, 0 writing/naturalness failures. Whole-file heuristic reports inherited legacy flags; no new delta finding.
- Crowdin pre-upload QA returned 14 flags (12 source `(s)/(ies)` plural-parenthesis notices and 2 spelling suggestions). After upload there were 70 notices: 56 duplicate-phrase notices, 12 parentheses notices, and 2 spelling suggestions. Each was individually reviewed. The plural warnings are false positives because Swedish uses grammatical one/other forms, preserving `%n` and markup; the spelling flags are correct product/compound names; repeated UI text is appropriate in context. **0 unresolved flags.** No colon-inflection warning occurred.
- User QA direction applied: ignore only warnings caused solely by correct Swedish inflection after `:`; there were none in this batch. Other flags were reviewed rather than dismissed.

## Remaining work / blockers

There are **182 untranslated strings** plus existing fuzzy translations still needing line review. Crowdin reports 517 failed QA checks at file level; 70 notices from this batch were individually reviewed as false positives or valid duplicates. **No blocker for batch 040.**


Archive: `yeager/translations` `main`, commit `a0fa6b72ed9e8a17c0767d60b9a4bae201d55d34`; all 242 file blobs verified exact. No branch or pull request was created.
