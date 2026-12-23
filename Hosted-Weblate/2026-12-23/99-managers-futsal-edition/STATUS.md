# 99Managers Futsal Edition — Swedish review (2026-12-23)

## Preflight
- Project and component inventory, Swedish/English statistics, component details, translation workflow state, and full source/Swedish PO files were saved before review. Translation is unlocked; review approval is not required by the project workflow.
- Latest release: `v1.0.0` on 2026-12-10T13:11:32+01:00. Latest Codeberg commit is 2026-12-23T02:02:13+01:00; the project is active.
- No review of this project was found in the prior-three-month archive search.

## Components and result
- `game`: 967/967 translated, 0 fuzzy; current server statistics report 22 failing checks. No untranslated or fuzzy strings remain.
- `glossary`: 4/4 translated, 0 fuzzy, no failing checks.
- I reviewed all 22 flagged game rows against their source locations and surrounding UI/code. Categories: 11 valid same-as-source Swedish terms, 8 valid reused Swedish translations, and 3 standard technical abbreviations CSV/ID/ZIP. No actual defect was found, and I did not dismiss Weblate checks.
- New strings: 0. Corrected strings: 0. No upload was made because the server file needed no changes; `sv-reviewed.po` byte-matches the downloaded server file.

## Validation
- `msgfmt --check`: Swedish game and glossary PO files parse successfully. The English reference exports have expected missing translator/header metadata.
- `l10n-lint --terminology` without `--gtk`: game 967 entries, 0 errors, 0 warnings; glossary 4 entries, 0 errors, 0 warnings. Informational boundary notes relate to moved placeholders; numeric notices for knockout rounds are valid Swedish bracket names.
- `svlang skrivregler`: no issues. `svlang svengelska`: only `mejlet`, documented as acceptable Swedish.
- Hunspell Swedish results and justified exceptions are archived in `spelling-exceptions.md`.
- Custom comparison: all 967 active keys match; placeholders, markup, URLs, line breaks, plural placeholders, and accelerator/literal ampersands have 0 mismatches.
- This project exposes a PO glossary, not TBX; glossary PO is validated and compared locally. No `swedish-tm` executable/local catalog is available, and shared/workspace Weblate TM is disabled.

## Blockers
None. QA flags are valid tool false positives and remain visible in Weblate.
