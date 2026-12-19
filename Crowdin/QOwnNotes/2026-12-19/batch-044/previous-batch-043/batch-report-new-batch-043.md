# QOwnNotes Crowdin Swedish — batch 043

Before work, refreshed the component list, Swedish statistics, source strings and workflow state using Crowdin API. `QOwnNotes_en.ts` (file 1) was active and unlocked. Latest release check: **v26.12.10**, published 2026-12-17. Reused the complete English TS downloaded earlier today. Retrieved release-matched context for 10 source files. Reviewed TM matches in context; no suggestions were accepted automatically.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2805 / 2887 | 2855 / 2887 | +50 |
| Crowdin translation progress | 97% | 98% | +1 pp |
| Translated words | 15105 / 15562 | 15346 / 15562 | +241 |
| Approved strings | 389 | 389 | 0 |
| Approved words | 1266 | 1266 | 0 |
| QA passed / failed | 2271 / 534 | 2310 / 545 | +39 / +11 |

Uploaded **50 new strings (60 Swedish forms)** using Crowdin API with two-second spacing. Independent API readback verified all 60 forms exactly. No approvals were created. **32 untranslated strings remain**; fuzzy rows still require a separate review.

## Validation

- `msgfmt --check --check-format`: passed on delta and full reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors / 0 warnings, including terminology mode. Informational notes are valid Swedish plural inflections and English `(s)` source notation. Full PO: 136 inherited errors (remaining untranslated/empty plural entries), 119 inherited warnings; terminology mode reports 120 inherited warnings.
- `hunspell-sv`: `Taggnamn` is a valid Swedish compound (`tagg` + `namn`); no spelling error remains. Full reviewed PO: 2,859 forms, 563 candidate occurrences / 230 unique words; `Taggnamn` is the only new candidate.
- TBX: 34 term checks in delta, 0 mismatches. Full reviewed PO: 757 checks and 33 inherited contextual/inflection flags; none from this batch.
- Custom structural checks: 60 forms; 0 placeholder, plural, markup, URL, accelerator, newline, technical-token, or whitespace issues. Whole reviewed PO: 2,859 forms, 0 structural issues.
- `svlang` individual check: 60 forms, 0 writing/naturalness failures. Whole-catalog heuristics are inherited.
- Crowdin pre-upload QA: 21 flags (20 English `(s)` plural-parenthesis notices and the `Taggnamn` spellcheck suggestion). Post-upload QA: 81 notices (60 duplicate-translation notices, 20 plural-parenthesis notices and one spellcheck suggestion). All 81 were reviewed: valid repeated text, Swedish plural inflection, and the valid compound `Taggnamn`. **0 unresolved flags.** No colon-inflection warning occurred.
- `gitleaks` scanned the full archive package and reported two documented false positives: public 40-character QtKeychain source revision hashes in the batch 042 and 043 context-fetch scripts. They are commit identifiers, not credentials. The redacted report is archived.
- The user QA rule permits ignoring only warnings caused solely by correct Swedish inflection after `:`; none occurred in this batch.

## Remaining work / blockers

There are **32 untranslated strings** plus fuzzy translations still requiring row review. Crowdin reports 545 failed QA checks at file level; 81 notices from this batch were individually reviewed. **No blocker for batch 043.**


Archive: `yeager/translations` `main`, commit `17296f8d4def1201fd9088c4c39f1f9d05c0b7c0`; all 474 file blobs verified exact. No branch or pull request was created.
