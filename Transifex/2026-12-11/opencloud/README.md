# OpenCloud Transifex review — 2026-12-11

This archive records a continuing project review; it does not mark the whole OpenCloud project complete.

## Completed in this pass

- iOS: 14 strings
- `opencloud-userlog`: 4 strings
- `web-extensions-excalidraw`: 1 string
- `web-preview`: 2 strings
- `web-runtime`: 4 strings
- `web-admin-settings`: 16 strings, including all singular and plural forms
- `web-pkg`: 15 strings, including both plural forms
- `web-contacts`: 40 strings
- Total: 96 translation records, all freshly preflighted as blank and exactly read back through the API. Plural source forms were retained as separate `one` and `other` values.
- Reviewer flags were not set because reviewer permission has not been established.

## Current project census

A complete API refresh after upload found 5,186 records in 48 resources: 204 untranslated, 4,982 translated, and 0 marked reviewed. There are 9 untranslated pluralized records still requiring both forms. The current unresolved rows are in `live-missing.json`; `archive-verification.json` gives the resource-level counts.

All completed subsets passed placeholder checks and `msgfmt --check`. `l10n-lint` reported 0 errors and 0 warnings for each completed subset. `svlang` writing-rule and anglicism checks had no findings. The only Hunspell signal in the checked subsets was `.p12`, a certificate file extension; review outputs are retained next to their PO files.

The full source snapshot, reviewed proposals, API preflight/readbacks and QA artifacts are included here. Verified translations are also in the root of `yeager/swedish-tm` in `sv-transifex-reviewed.tmx` and the resource-specific `sv-transifex-opencloud-*.tmx` files.
