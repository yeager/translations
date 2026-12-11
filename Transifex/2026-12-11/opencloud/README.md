# OpenCloud Transifex review — 2026-12-11

This archive records a continuing project review; it does not mark the whole OpenCloud project complete. The snapshot covers all 48 resources.

## Completed in this pass

- Filled 302 initially empty translation records across iOS, Android, desktop, web, and other resources. Some new source strings appeared during the work; all were translated as well.
- Corrected 41 existing translation records where review found concrete Swedish, punctuation, placeholder, or formatting errors.
- Every write was preflighted against the live blank/current value and read back exactly through the Transifex API. Plural source forms were retained separately as `one` and `other`.
- Reviewer flags were not set because reviewer permission has not been established.

## Current project census

The latest complete API refresh found 5,201 records across 48 resources: 5,201 translated, 0 empty, 137 pluralized records with all forms present, and 0 marked reviewed. There were 317 records uploaded as new translations (334 target forms, including plural forms); the additional 41 writes corrected existing translations. Fifteen source rows appeared during the review and were also handled.

The full source snapshot, reviewed proposals, API preflight/readbacks and QA artifacts are included here. `opencloud-all-5201.sv.po` contains the complete reviewed Swedish snapshot. The final placeholder/format check found no mismatches, and `msgfmt --check` passes. The l10n-lint placeholder check has one known false positive on Qt positional tokens `%1`–`%8`; the tokens match between source and target. Three same-plural warnings are valid Swedish translations where the forms are naturally identical. `svlang` checks and the Hunspell output are retained for audit.

Verified translations and all correction pairs were also saved to the root of `yeager/swedish-tm` in `sv-transifex-reviewed.tmx` and resource-specific `sv-transifex-opencloud-*.tmx` files.
