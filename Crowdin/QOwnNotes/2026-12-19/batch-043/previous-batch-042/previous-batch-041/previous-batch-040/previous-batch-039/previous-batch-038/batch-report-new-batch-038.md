# QOwnNotes Crowdin Swedish — batch 038

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state, source strings and latest upstream release. `QOwnNotes_en.ts` was active and unlocked. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; it was not downloaded again. Read the relevant UI and source-code context, audited matching Swedish TM results and the QOwnNotes TBX terms; no TM suggestion was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2555 / 2887 | 2605 / 2887 | +50 |
| Crowdin translation progress | 86% | 88% | +2 pp |
| Translated words | 13400 / 15562 | 13790 / 15562 | +390 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2064 / 491 | 2107 / 498 | +43 / +7 |

Submitted **50 new strings (51 Swedish forms)** through the Crowdin API at two-second intervals. Exact server readback verified all 51 forms. No approvals were created. **282 untranslated strings remain** in the active file.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on the delta. The one informational boundary note is Crowdin's English `(s)` plural shorthand, correctly omitted in Swedish. Terminology lint also reports 0 delta errors/warnings. Full catalog: 438 errors (382 missing translations, 56 empty plural forms) and 119 warnings (115 existing fuzzy entries plus punctuation warnings). These are unfinished or inherited catalog entries, outside this new-string delta.
- `hunspell-sv`: all delta candidates were checked. `GDI`, `DirectWrite`, `QOwnNotes`, and `F3` are technical/product names or shortcut parts; `Markdown-text`, `taggpanelen`, and `anteckningsfil` are correct Swedish compounds/terms. No genuine spelling error remains. Whole reviewed file: 517 candidates across 2583 forms; the three new unique candidates (`DirectWrite`, `F3`, `GDI`) are valid names.
- TBX: 37 terms parsed; 23 term checks in the delta, 0 mismatches. Whole reviewed file: 670 checks; 33 inherited contextual/inflectional flags, none from this batch. The delta uses `bilaga`, `anteckningsfil`, and the approved plural `undermappar för anteckningar`.
- Custom structural checks: 51 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed file: 2583 translated forms, 0 structural issues.
- `svlang` individual check: all 51 forms passed with no anglicism, writing-rule, or naturalness finding. Whole-file heuristic still flags legacy long help strings and seven inherited `tagga` forms; it reports no writing issues.
- Crowdin post-upload QA: 59 flags (51 duplicate phrase suggestions, 5 spelling flags, 3 parentheses flags). All were individually reviewed; 0 unresolved. The repeated phrases are valid context-appropriate labels or help text. The parenthesis flags are English `(s)` shorthand; Swedish `kort` has the same singular and plural form, while both plural categories, `%n`, and the accelerator are preserved. No colon-inflection warning occurred.
- TM: three exact suggestions (`Move`, `New note`, `Username:`) were reviewed and checked in context; no automatic acceptance.

## Remaining work / blockers

The active file has 282 untranslated strings and existing fuzzy/QA-failed entries still to review. Crowdin shows 498 failed QA checks at file level, including inherited checks and this batch's duplicate notices. **No blocker for batch 038.**

Archive: `yeager/translations` `main`, commit `3e9b6c3ee2ffabfc55ce512fb30b763ed8d3a65c`; exact readback verified all 74 files. No branch or pull request was created.
