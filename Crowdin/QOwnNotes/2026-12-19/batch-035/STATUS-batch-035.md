# QOwnNotes Crowdin Swedish — batch 035

Checked the component list, Swedish progress, workflow status, active source strings, source code context, terminology, TM suggestions, and latest upstream release before translating. Latest release checked: **v26.12.10**, published 2026-12-17. Reused the complete English source TS downloaded earlier today; no second full download.

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Translated strings | 2405 / 2887 | 2455 / 2887 | +50 |
| Crowdin translation progress | 78% | 81% | +3 pp |
| Translated words | 12284 / 15562 | 12743 / 15562 | +459 |
| Approved strings | 389 | 389 | 0 |
| QA passed / failed | 1947 / 458 | 1982 / 473 | +35 / +15 |

Submitted **50 new strings (52 Swedish forms)** through the Crowdin API at two-second intervals. Exact server readback verified all 52 forms. No existing translation was overwritten and no approval state changed.

## Validation

- `msgfmt --check --check-format`: passed on the delta and complete reviewed PO.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on the delta; two informational consistency notes reflect appropriate Swedish singular/plural forms.
- `hunspell-sv`: all new candidates reviewed; product/protocol names, markup, technical identifier, and valid compounds documented.
- TBX: 16 delta term checks; no unresolved mismatch. The only raw checker flag is `note` inside the exact CLI option `--decrypt-note`, documented as a technical-identifier exemption. Full reviewed catalog: 628 checks; 40 inherited mismatches, with no new unresolved mismatch in this batch.
- Custom structural checks: 52 forms; 0 placeholder, plural, markup, ampersand/accelerator, newline, or whitespace issues. Full reviewed catalog: 2,432 forms; 0 structural issues.
- `svlang` individual review: 52 forms, no naturalness, anglicism, or writing-rule findings.
- Crowdin QA: 17 warnings (12 spelling, 4 plural-shorthand, 1 capitalization), all individually reviewed false positives; zero unresolved and zero colon-inflection warnings.
- TM: three matching suggestions manually reviewed; none accepted automatically.

## Remaining work / blockers

The active file has **432 untranslated strings** remaining. Crowdin reports **473 failed QA checks** across the component, including inherited existing translations requiring review. **1,266 words / 389 strings are approved**; this batch did not change approvals. No source/workflow blocker for this batch.
