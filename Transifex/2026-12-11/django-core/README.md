# Django Core Swedish review

Line-by-line Swedish review of the Transifex project `o:django:p:django`, language `l:sv`, captured 2026-12-11.

## Coverage and result

- 13 resources, 944 source strings reviewed; all 944 have Swedish translations and none are empty.
- 58 strings are plural records.
- 66 distinct translations were changed in the final API state; each update was read back from Transifex.
- Two language names were corrected after checking Swedish language-name references: `Galisiska` → `Galiciska` and `Brasiliensk portugisiska` → `Brasiliansk portugisiska`.
- PO syntax check passed. `l10n-lint` reported 0 errors and 50 warnings; warnings were reviewed as acceptable in context (for example Swedish plural forms, compact calendar abbreviations, and terminology/code identifiers).
- `svlang` reports naturalness 10/10 and no language or writing issues.
- The API currently exposes only one string as reviewed. This account has translator rather than reviewer access, so the review flag could not be set on the other strings. The already-reviewed string was left untouched.

## Files

- `django-944.sv.po`: full current Swedish catalog, with Transifex translation IDs in `msgctxt`.
- `live-rows.json`: full API snapshot including source, target, context, ID, and review state for every string.
- `resources.json`, `stats.json`: resource list and Transifex language statistics.
- `upstream-comparison.json`: comparison against Django's upstream Swedish catalog; upstream differences were manually adjudicated rather than copied blindly.
- `*-receipt.json`: API changes and readback receipts.
- `l10n-lint-final.json`, `svlang-check-final.json`: final QA results.

## Reproduction

`fetch.py` downloads current project data using `~/.config/l10n/transifex.env`; it does not print the token. `build-po.py` rebuilds the PO snapshot.
