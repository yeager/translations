# QOwnNotes Crowdin Swedish — batch 039

Before translating, refreshed the Crowdin component list, Swedish progress, active source file, workflow state and source strings. `QOwnNotes_en.ts` (file 1) was active and had no workflow lock. Checked the newest upstream release: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today; did not download it again. Reviewed release source context for 21 files and checked TM suggestions and TBX terminology. TM candidates were reviewed manually; none was accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2605 / 2887 | 2655 / 2887 | +50 |
| Crowdin translation progress | 88% | 91% | +3 pp |
| Translated words | 13790 / 15562 | 14236 / 15562 | +446 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2107 / 498 | 2146 / 509 | +39 / +11 |

Uploaded **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact API readback verified all 50 after a wording correction to string 30407. No approvals were created. **232 untranslated strings remain** in this file.

## Validation

- `msgfmt --check --check-format`: passed on the delta and the complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors / 0 warnings; terminology check 0 errors / 0 warnings. Two informational boundary notes mark correctly repositioned menu accelerators. Full catalog: 388 errors and 119 warnings, all for inherited untranslated/plural/fuzzy entries and existing checks outside this delta.
- `hunspell-sv`: all delta candidates were individually reviewed. Flags are product/API names, markup tokens, required `%notePath%`, or valid Swedish compounds. Full reviewed catalog: 555 candidate occurrences / 228 unique; 7 newly observed spellcheck tokens are documented in the exceptions file.
- TBX: 14 delta checks, 0 mismatches. Full reviewed catalog: 684 checks, 33 inherited/contextual flags; no batch delta mismatch.
- Custom structural checks: 50 forms, 0 placeholder, plural, markup, URL, accelerator-count, newline, technical-token, or whitespace issues. Full reviewed file: 2633 forms, 0 structural issues.
- `svlang` individual check: 50 forms, 0 writing/naturalness failures. Whole-file heuristic flags inherited long descriptions and existing wording; no new string issue.
- Crowdin QA: pre-upload spellcheck flags were reviewed; a parentheses warning was resolved by removing unnecessary parentheses around `%1`. Post-upload QA returned 61 notices: 50 repeated-phrase notices and 11 spelling suggestions. Every notice was reviewed individually; all are valid repeated UI phrasing or correct names/compounds. **0 unresolved flags.** No colon-inflection warning occurred.
- Corrected 30407 from “Infoga Nextcloud Deck-kortlänkar” to the more natural “Infoga länkar till Nextcloud Deck-kort”; replacement and exact API readback are recorded.
- QA policy: ignore only warnings caused solely by correct Swedish inflection after `:`; no such case arose in this batch. Other warnings were reviewed and resolved or documented as false positives.

## Remaining work / blockers

The active file has **232 untranslated strings**. Crowdin currently reports 509 failed QA checks at file level; 50 are repeated-phrase notices from this batch and remaining checks are inherited. **No blocker for batch 039.**


Archive: `yeager/translations` `main`, commit `010974d164f043bed483d1cc546e0168bc535e4e`; all 162 file blobs verified exact. No branch or pull request was created.
