# QOwnNotes Swedish localization — batch 027

Date: 2026-12-19 (UTC). Component `QOwnNotes_en.ts` (file ID 1), active with no workflow. Latest release checked via GitHub API: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. Reused the complete source TS snapshot downloaded once today and fetched only relevant UI/C++ files.

## Crowdin status

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Swedish strings | 2,005 / 2,887 (63%) | 2,055 / 2,887 (64%) | +50 |
| Swedish words | 9,807 / 15,562 | 10,111 / 15,562 | +304 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| QA passed / failed | 1,690 / 315 | 1,720 / 335 | +30 / +20 |

## Submitted and verified

Translated 50 new strings across scripting, Todo/CalDAV, and web application settings. Preflight confirmed active component, no workflow, stable source revision, and no existing Swedish translations. The upload was briefly paused after 10 entries to incorporate user guidance that URL is valid Swedish and colon inflection warnings should be ignored. The remaining 40 were then submitted; exact API readback passed all 50/50 strings.

## Validation

- Release source and UI/C++ context reviewed. TM audit found exact candidates for `Password:` and `Username:`; both were checked against the CalDAV form context and retained as “Lösenord:” and “Användarnamn:”. No TM candidate was accepted automatically.
- `msgfmt --check --check-format` passed on delta and full updated PO. Full structural check: 2,122 forms and 0 placeholder/plural/markup/accelerator/newline/boundary-whitespace issues.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors/0 warnings; full catalog 910 errors/119 warnings, 50 fewer errors than prior. Remaining findings are outside this batch.
- TBX structure passed. Delta terminology: 4 checks/0 mismatches; full literal scan retains 37 older contextual/inflection flags, none for batch 027.
- Hunspell flags are QML/CalDAV/ownCloud/QOwnNotes terms, `href`, and HTML markup. Swedish writing rules passed; all 50 per-string `svlang natural` checks passed.
- Crowdin QA raised 20 flags, individually reviewed: valid QML/CalDAV/QOwnNotes terminology, Swedish compounds, uppercase URL, and colon inflection. No placeholder, markup, or source issues. User explicitly accepts URL and colon inflection.

No blockers.
