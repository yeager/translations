# QOwnNotes Crowdin Swedish — batch 042

Before work, refreshed the Crowdin component list, Swedish statistics, active source file, source strings and workflow state via API. `QOwnNotes_en.ts` (file 1) remained active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; did not download it again. Retrieved release-matched context for 13 relevant source files, including the QtKeychain and QPlainTextEdit submodules at their pinned revisions. Reviewed all TM candidates manually; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2755 / 2887 | 2805 / 2887 | +50 |
| Crowdin translation progress | 95% | 97% | +2 pp |
| Translated words | 14816 / 15562 | 15105 / 15562 | +289 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2228 / 527 | 2271 / 534 | +43 / +7 |

Uploaded **50 new strings (55 Swedish forms)** using Crowdin API with two-second spacing. Final independent API readback matched all 55 forms exactly. No approvals were created. **82 untranslated strings remain** in the active file; earlier preflight saw 132 candidates, and fuzzy strings still need row review.

## Validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes cover valid Swedish plural inflections and source `(s)` notation. Full PO: 206 inherited errors (untranslated/empty plural forms) and 119 inherited warnings; terminology mode has 120 inherited warnings.
- `hunspell-sv`: the two delta candidates were reviewed: QOwnNotes is the product name and `0x` is an error-code prefix. `lösenfrasen` is valid Swedish and accepted by hunspell despite Crowdin's spelling suggestion. Full reviewed PO: 2,799 forms, 562 candidate occurrences / 230 unique tokens; only new unique candidate is the technical prefix `0x`. See the exception file.
- TBX: 7 term checks in delta, 0 mismatches. Full reviewed PO: 723 checks, 33 inherited contextual/inflectional flags; none from this batch.
- Custom structural checks: 55 forms, 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2,799 forms, 0 structural issues.
- `svlang` individual check: 55 forms, 0 writing/naturalness failures. Whole-catalog heuristic warnings are inherited.
- Crowdin pre-upload QA: 12 flags (10 English `(s)/(es)` plural-parenthesis notices and 2 spelling suggestions). Post-upload QA: 67 notices (55 duplicate-translation notices, 10 plural-parenthesis notices and 2 spelling suggestions). Every notice was reviewed; all are expected duplicates, correct Swedish pluralization, a correct inflection or the product name. **0 unresolved flags.** No colon-inflection warning occurred.
- `gitleaks` scanned the full archive package. It reported one documented false positive: the public 40-character QtKeychain source revision in the context-fetch script matches the generic API-key pattern; it is a commit hash, not a credential. The report is archived.
- Applied the user QA rule: only warnings caused solely by correct Swedish inflection after `:` may be ignored; none occurred in this batch.

## Remaining work / blockers

There are **82 untranslated strings** plus fuzzy translations still needing line review. Crowdin reports 534 failed QA checks at file level; 67 notices from this batch were individually reviewed. **No blocker for batch 042.**


Archive: `yeager/translations` `main`, commit `9e59080e5643d02c23df2921114c9b95aa7d325e`; all 400 file blobs verified exact. No branch or pull request was created.
