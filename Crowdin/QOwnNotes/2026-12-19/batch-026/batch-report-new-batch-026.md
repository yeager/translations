# QOwnNotes Swedish localization — batch 026

Date: 2026-12-19 (UTC). Component `QOwnNotes_en.ts` (file ID 1); active, no workflow. Latest release checked through GitHub API: [v26.12.10](https://github.com/pbek/QOwnNotes/releases/tag/v26.12.10), published 2026-12-17. Reused the complete source TS downloaded earlier today; fetched only six relevant UI/C++ context files.

## Crowdin status

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Swedish strings | 1,955 / 2,887 (61%) | 2,005 / 2,887 (63%) | +50 |
| Swedish words | 9,609 / 15,562 | 9,807 / 15,562 | +198 |
| Approved strings / words | 389 / 1,266 | 389 / 1,266 | 0 |
| QA passed / failed | 1,644 / 311 | 1,690 / 315 | +46 / +4 |

## Submitted and verified

Translated 50 new strings across panel, preview/font, and scripting settings. Fresh API preflight verified unchanged source revision, active component, no workflow, and no existing Swedish translations for these IDs. Submitted via API at two-second intervals; exact readback passed 50/50.

## Validation

- Context and source code reviewed. TM produced 12 exact candidates; every candidate reviewed contextually; no automatic acceptance.
- `msgfmt --check --check-format` passed on delta and full updated PO. Full structural validation: 2,072 forms, 0 placeholder/plural/markup/accelerator/newline/boundary-whitespace issues.
- `l10n-lint --language sv` without `--gtk`: delta 0 errors/0 warnings; full catalog 960 errors/119 warnings, 50 fewer errors than before this batch. Remaining findings are elsewhere in the catalog.
- TBX structure passed. Delta terminology: 14 checks/0 mismatches. Full literal scan has 37 inherited contextual/inflection flags, none from this batch.
- Hunspell flag `kodteckensnittet` reviewed as a valid compound. Swedish writing rules passed; 50 per-string `svlang natural` checks passed.
- Crowdin QA raised four flags for valid compound/technical terms and a Swedish plural-neutral author label; all reviewed as false positives.

No blockers.
