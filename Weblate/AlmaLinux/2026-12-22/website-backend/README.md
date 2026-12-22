# AlmaLinux website backend — Swedish additions (2026-12-22)

## Project and workflow

- Project: AlmaLinux, active. Official AlmaLinux OS 10.3 and 9.9 were released on 2026-11-16: https://almalinux.org/blog/2026-11-16-almalinux_103_and_99_stable/
- Current Git source: `AlmaLinux/almalinux.org`, branch `master`, commit recorded in `source-context/commit.txt`.
- Component inventory and Swedish statistics were captured before this work. The component was unlocked, `translation_review` is disabled, and the API returned 15 empty units, all added to the source file on 2026-12-21. The full Swedish file was downloaded once today. No previously reviewed target was edited.

## Changes and server verification

- Before: 1,313/1,328 translated, 15 empty, 0 fuzzy, 0 failing checks.
- After: 1,328/1,328 translated, 0 empty, 0 fuzzy, 0 failing checks.
- Added: 15 new translations. Corrected existing translations: 0.
- Uploaded with 15 API unit PATCH requests as translated state. Each unit was read back immediately and matched the reviewed target. Postflight statistics show all strings translated; no second full-file download was made.

## Review and validation

- Translated the TuxCare sponsor cards and support descriptions in `layouts/support/single.html` and the homepage description in `layouts/index.html`. Source context is saved in `source-context/`.
- Current English source file has 1,328 keys, matching the reviewed full Swedish file after adding the 15 previously empty entries. All other downloaded Swedish entries remain byte-for-byte unchanged at the value level.
- JSON parsing passed for delta and full catalog.
- `l10n-lint --language sv` without `--gtk`: 0 errors and 0 warnings on both delta and full catalog.
- `svlang` Swedish writing rules: no issues. Delta anglicism scan flags only `Benchmark`, retained as part of the official standard name `CIS Benchmark`.
- Hunspell (`sv_SE`): delta flags only proper names and standard identifiers (`CIS`, `FedRAMP`, `PCI DSS`, `FIPS`, `ESU`, `KernelCare`, `TuxCare`, `AlmaLinux`) and the compound `AlmaLinux-användare`; no ordinary spelling issue. Full-file findings were compared with the 2026-12-03 baseline; newly seen terms include those identifiers, `Community` as a product/community proper name, and the existing compound `cyberresiliensförordningen`.
- Project TBX was checked. Its entries are product/project terms and do not conflict with the new translations. Existing AlmaLinux wording uses `systemhärdning`; that term is retained. The generic TBX uses `Security updates` → `Säkerhetsuppdateringar`.
- `swedish-tm` memories were checked for exact source matches; none were found. No TM candidate was applied automatically.
- Custom comparison passed for source keys, placeholders, line breaks, markup and accelerator counts. All technical names and standards remain intact.

## Files

The folder retains the one-time Weblate Swedish export, current English source JSON, project/component/workflow/statistics snapshots, reviewed full JSON, 15-entry delta, source context, validation results, API readbacks and this report. No API credentials are stored.
