# Shotcut Swedish line review — 2026-12-15

Transifex project `ddennedy/shotcut`, resource `translations/shotcut_en.ts (master)`, locale `sv`.

## Coverage

- Compared all 4,315 current API translation rows by resource string ID.
- Reconciled 4,220 current source/target occurrences to the saved full reviewed Qt TS catalog and 75 to the separately saved 2026-10-31 audio-mixing review.
- Line-reviewed the remaining 20 distinct rows, including all singular/plural forms.
- Rechecked and corrected 25 rows; every update was read back from Transifex.
- All 4,315 IDs are represented exactly once in `reviewed-rows.json`.

## Review tools and findings

- `svlang`: no anglicisms or Swedish writing-rule findings in the newly checked rows.
- Hunspell-sv: unknown-token results are recorded in `hunspell-unknown.txt`; these are technical compounds/product terms and are not proposed as dictionary additions.
- `swedish-foss-terminology`: exact source matches and decisions are in `termbank-exact-hits.json`.
- `l10n-lint`: flags malformed source markup in Shotcut's Video Mode warning string (`</p<br>`); the Swedish target uses valid paragraph markup. The plural consistency notices correspond to Swedish singular/plural forms.
- Placeholder forms were checked on every API correction.

The account's Transifex role for Shotcut is `translator`; API `reviewed` flags therefore remain false and were not claimed as submitted reviews. Translation text changes were submitted and verified.

`source-strings.json` and `swedish-translations.json` are the API snapshots used for the audit.
