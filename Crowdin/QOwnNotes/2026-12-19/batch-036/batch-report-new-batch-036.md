# QOwnNotes Crowdin Swedish — batch 036

Checked the current component list, Swedish progress, workflow state, active source strings, source code context, terminology, TM suggestions, and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English source TS downloaded earlier today; it was not downloaded again.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2455 / 2887 | 2505 / 2887 | +50 |
| Crowdin translation progress | 81% | 84% | +3 pp |
| Translated words | 12743 / 15562 | 13079 / 15562 | +336 |
| Approved strings | 389 | 389 | 0 |
| QA passed / failed | 1982 / 473 | 2017 / 488 | +35 / +15 |

Submitted **50 new strings (50 forms)** through the Crowdin API with two-second spacing. Exact server readback verified all 50 forms. No existing translation was overwritten and no approval state changed.

## Validation

- `msgfmt --check --check-format`: passed on delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 delta errors and 0 warnings, including terminology check. Full PO: 540 errors (482 missing translations and 58 empty plural forms) and 119 warnings (115 fuzzy entries plus inherited punctuation warnings); these are existing unfinished entries outside this delta and some counts overlap Crowdin status.
- `hunspell-sv`: all new candidates reviewed; valid QOwnNotes/Markdown/crypto names and Swedish compounds documented.
- TBX: 12 delta term checks, 0 mismatches. Full reviewed catalog: 640 checks, 40 inherited mismatches; no new mismatch in this batch.
- Custom structural checks: 50 forms, 0 placeholder, markup, plural, accelerator, newline, or whitespace issues. Full reviewed catalog: 2,482 forms, 0 structural issues.
- `svlang` individual check: 50 forms, no naturalness, anglicism, or writing-rule findings after changing the keychain-timeout sentence to active Swedish.
- Crowdin QA: 15 pre-upload spelling warnings, all reviewed false positives for correct compounds/technical names. After upload Crowdin also returned 50 duplicate-suggestion notices for repeated valid phrases used by other source strings. All documented; zero unresolved and zero colon-inflection warnings.
- TM: four exact suggestions reviewed; three confirmed in context. `Collapse all` was translated as `Fäll ihop alla`, not the misleading TM alternative `Dölj alla`. No suggestion was accepted automatically.

## Remaining work / blockers

The active file has **382 untranslated strings** remaining. Crowdin reports **488 failed QA checks** across the component, including inherited checks and these 50 duplicate-suggestion notices. **1,266 words / 389 strings are approved**; this batch did not change approvals. No source or workflow blocker for this batch.

Archive: `yeager/translations` main, initial commit `2115b029e5263b79e4c81bb35232da9b37191764`; exact readback verified 73 files.
